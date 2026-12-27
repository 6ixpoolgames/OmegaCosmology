// Synthetic arithmetic checks for Proposal.md. Run with node checks.mjs.
import assert from 'node:assert/strict';

const sum = xs => xs.reduce((a, b) => a + b, 0);
const mean = xs => sum(xs) / xs.length;
const weighted = (xs, w) => sum(xs.map((v, i) => v * w[i]));
function close(a, b) {
  assert.ok(Math.abs(a - b) < 1e-10, a + ' vs ' + b);
}

for (const sign of [1, -1]) {
  const gradient = -0.5 * sign;
  const theta = -2 * Math.log(2) * gradient;
  const validationPPL = 1 + Math.exp(-theta);
  close(validationPPL, sign === 1 ? 1.5 : 3);
  console.log('Logistic update', sign, 'validation PPL', validationPPL);
}

function verifyLoss(start, trial, end, a) {
  const L0 = weighted(start, a);
  const w = start.map((v, i) => v * a[i] / L0);
  const x = start.map((v, i) => 1 - trial[i] / v);
  const y = trial.map((v, i) => 1 - end[i] / v);
  const mx = weighted(x, w), my = weighted(y, w);
  const cov = weighted(x.map((v, i) => (v - mx) * (y[i] - my)), w);
  close(weighted(end, a) / L0, (1 - mx) * (1 - my) + cov);
  return cov;
}

function verifyHill(x) {
  const p = x.map(v => v / sum(x));
  const D2 = 1 / sum(p.map(v => v ** 2));
  const mx = mean(x);
  close(mean(x.map(v => (v - mx) ** 2)), mx ** 2 * (x.length / D2 - 1));
  return D2;
}

for (const [trial, y, expected, d] of [
  [[0.8, 0.8], [0.2, 0.2], 0.64, 2],
  [[0.6, 1.0], [0.4, 0.0], 0.68, 1],
  [[0.6, 1.0], [0.0, 0.4], 0.60, 1],
]) {
  const end = trial.map((v, i) => v * (1 - y[i]));
  const cov = verifyLoss([1, 1], trial, end, [0.5, 0.5]);
  const D2 = verifyHill(trial.map(v => 1 - v));
  close(mean(trial), 0.8);
  close(mean(end), expected);
  close(D2, d);
  console.log('Trial loss 0.80, D2', d, 'covariance', cov.toFixed(2), 'final loss', mean(end).toFixed(2));
}

let state = 4070;
const uniform = () => ((state = (Math.imul(1664525, state) + 1013904223) >>> 0) / 2 ** 32);
const draw = () => Array.from({ length: 16 }, () => 0.05 + uniform());
for (let n = 0; n < 1000; n++) {
  const start = draw(), trial = draw(), end = draw(), raw = draw();
  const a = raw.map(v => v / sum(raw));
  verifyLoss(start, trial, end, a); // Includes negative gains and unequal initial shares.
  verifyHill(draw());
  const R = draw(), G = draw();
  const delta = G.map((v, i) => v - R[i]);
  const oracle = mean(R.map((v, i) => Math.min(v, G[i])));
  close(Math.min(mean(R), mean(G)) - oracle, (mean(delta.map(Math.abs)) - Math.abs(mean(delta))) / 2);
}
console.log('Passed 1000 synthetic checks each for loss, D2 and oracle headroom.');
const exposures = [1, 2, 4, 8];
const blocks = 8 + 2 * (Math.max(...exposures) + 1) + 2 * exposures.length * 2;
const tokens = 3 * blocks * 256 * 8192;
assert.equal(tokens, 264241152);
console.log('Pilot training tokens', tokens, 'discarded trial steps per choice', 100 * 8 / 256 + '%');
console.log('PPL reduction at 0.01 bits/token', (100 * (1 - 2 ** -0.01)).toFixed(3) + '%');

