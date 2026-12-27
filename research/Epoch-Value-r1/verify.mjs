// node verify.mjs results.jsonl    (or "-" for standard input)
// All decisions score R vs G on the paired final test losses. F is a control.
import { readFileSync } from 'node:fs';

const families = [0, 1, 2], streams = ['A', 'B'], epochs = [1, 2, 4, 8];
const fields = ['parent', 'R', 'G', 'F', 'probeR', 'probeG'];
const metrics = ['mix', 'domain', 'general'];
const counts = () => ({ R: 0, G: 0, tie: 0 });
const winner = delta => delta > 0 ? 'R' : delta < 0 ? 'G' : 'tie';
const average = (rows, f) => rows.reduce((s, r) => s + f(r), 0) / rows.length;

function readRows(text) {
  const seen = new Map();
  for (const [index, raw] of text.split(/\r?\n/).entries()) {
    const line = raw.trim();
    if (!line) continue;
    const fail = reason => { throw new Error('Line ' + (index + 1) + ' ' + reason); };
    let record;
    try { record = JSON.parse(line); } catch { fail('is not valid JSON'); }
    const { family, stream, epoch } = record ?? {};
    if (!families.includes(family) || !streams.includes(stream) || !epochs.includes(epoch)) {
      fail('has an invalid family, stream or epoch');
    }
    const key = [family, stream, epoch].join('/');
    if (seen.has(key)) fail('duplicates ' + key);
    const row = { family, stream, epoch };
    for (const name of fields) {
      const { domain, general } = record[name] ?? {};
      if (!Number.isFinite(domain) || !Number.isFinite(general)) {
        fail('needs finite numeric domain and general losses for ' + name);
      }
      row[name] = { domain, general, mix: domain / 2 + general / 2 };
    }
    seen.set(key, row);
  }
  // Canonical order also makes all training and tie breaks input-order invariant.
  const rows = [], missing = [];
  for (const f of families) for (const s of streams) for (const e of epochs) {
    const key = [f, s, e].join('/');
    if (seen.has(key)) rows.push(seen.get(key));
    else missing.push(key);
  }
  if (missing.length) throw new Error('Missing family/stream/epoch ' + missing.join(', '));
  return rows;
}

function compare(rows, metric) {
  const full = counts(), probe = counts(), fullByProbe = { R: counts(), G: counts(), tie: counts() };
  const regret = { R: 0, G: 0, probe: 0 };
  for (const r of rows) {
    const delta = r.G[metric] - r.R[metric];
    const truth = winner(delta), forecast = winner(r.probeG[metric] - r.probeR[metric]);
    full[truth]++;
    probe[forecast]++;
    fullByProbe[truth][forecast]++;
    regret.R += Math.max(0, -delta);
    regret.G += Math.max(0, delta);
    regret.probe += forecast === 'R' ? Math.max(0, -delta) : Math.max(0, delta);
  }
  for (const key of Object.keys(regret)) regret[key] /= rows.length;
  const headroom = Math.min(regret.R, regret.G);
  return {
    meanLoss: Object.fromEntries(fields.map(name => [name, average(rows, r => r[name][metric])])),
    meanDeltaGMinusR: average(rows, r => r.G[metric] - r.R[metric]),
    oracleLoss: average(rows, r => Math.min(r.R[metric], r.G[metric])),
    full, probe, fullByProbe,
    bestConstant: winner(regret.G - regret.R),
    oracleHeadroomVsBestConstant: headroom,
    meanRegret: regret,
    probeGainVsBestConstant: headroom - regret.probe,
  };
}

const threshold = cutoff => r => r.epoch <= cutoff ? 'R' : 'G';
const probeChoice = r => r.probeR.mix < r.probeG.mix ? 'R' : 'G';
const regret = (r, action) => r[action].mix - Math.min(r.R.mix, r.G.mix);
const score = (rows, choose) => average(rows, r => regret(r, choose(r)));

function train(rows) {
  let cutoff, best = Infinity;
  for (const candidate of [0, ...epochs]) {
    const cost = score(rows, threshold(candidate));
    if (cost < best) {
      cutoff = candidate;
      best = cost;
    }
  }
  const byEpoch = {};
  for (const e of epochs) {
    const group = rows.filter(r => r.epoch === e);
    byEpoch[e] = score(group, () => 'R') < score(group, () => 'G') ? 'R' : 'G';
  }
  return { cutoff, byEpoch };
}

function summarize(rows) {
  const global = train(rows);
  const folds = families.map(f => train(rows.filter(r => r.family !== f)));
  const policies = {
    probe: probeChoice,
    thresholdInSample: threshold(global.cutoff),
    thresholdHeldOut: r => threshold(folds[r.family].cutoff)(r),
    perEpochHeldOut: r => folds[r.family].byEpoch[r.epoch],
  };

  function group(subset) {
    const local = train(subset);
    return {
      n: subset.length,
      ...Object.fromEntries(metrics.map(metric => [metric, compare(subset, metric)])),
      bestThresholdWithinSubset: {
        cutoff: local.cutoff, meanRegret: score(subset, threshold(local.cutoff)),
      },
      mixMeanRegret: Object.fromEntries(Object.entries(policies).map(([key, choose]) =>
        [key, score(subset, choose)])),
    };
  }

  return {
    completed: true,
    units: 'Mean bits per token per decision, lower loss wins. Every family has eight decisions.',
    definitions: {
      mix: 'Equal domain and general weights. Each component also reports its own separate decision.',
      fullByProbe: 'Rows are final winners. Columns are probe winners. Exact ties are counted separately.',
      regret: 'Final loss of chosen action minus min(R,G). F and parent never compete.',
      threshold: 'Choose R through cutoff inclusive, then G. Zero means always G. Tied fits use the smallest cutoff.',
      heldOut: 'Fit on the other two families. Per-epoch fits allow arbitrary switches. Probe and per-epoch ties choose G.',
      thresholdInSample: 'A single fit on all 24 decisions. Within-subset optima are separate diagnostics.',
    },
    overall: group(rows),
    byFamily: families.map(family => ({
      family, heldOutFit: folds[family], ...group(rows.filter(r => r.family === family)),
    })),
    decisions: rows.map(r => ({
      family: r.family, stream: r.stream, epoch: r.epoch,
      full: winner(r.G.mix - r.R.mix), probe: probeChoice(r),
      delta: r.G.mix - r.R.mix, probeDelta: r.probeG.mix - r.probeR.mix,
      probeRegret: regret(r, probeChoice(r)),
    })),
  };
}

try {
  const path = process.argv[2];
  if (!path) throw new Error('Usage: node verify.mjs results.jsonl');
  const rows = readRows(readFileSync(path === '-' ? 0 : path, 'utf8'));
  const json = JSON.stringify(summarize(rows), (_, value) => {
    if (typeof value === 'number' && !Number.isFinite(value)) throw new Error('Numeric overflow');
    return value;
  }, 2);
  console.log(json);
} catch (error) {
  console.error(error.code ? 'Cannot read input (' + error.code + ')' : error.message);
  process.exitCode = 1;
}
