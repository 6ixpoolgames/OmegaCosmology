// Synthetic comparison at fixed endpoints. Run with node validation.mjs.
import assert from 'node:assert/strict';
import {writeFileSync} from 'node:fs';
import {coverage, logFloor} from './audit.mjs';
import {bets, harmTest, interval, version} from './migration.mjs';

const K = 4, alpha = 0.025, tolerance = 0.02, repetitions = 256;
const seed = 70981231;
const cutoff = -Math.log(alpha);
const panels = [
  {name: 'Same outcomes', fixed: true, loss: 0},
  {name: 'Equal rates', p: 0.500, loss: 0, extended: true},
  {name: 'Hidden 60/40', p: 0.600, hidden: true, loss: 0},
  {name: 'Visible 60/40', p: 0.600, loss: 0.100},
  {name: 'Visible 51.9/48.1', p: 0.519, loss: 0.019},
  {name: 'Visible 52/48', p: 0.520, loss: 0.020},
  {name: 'Visible 52.1/47.9', p: 0.521, loss: 0.021},
];

// A class chooses k before calls. The fifth action k=0 has score zero.
// Enumerate all policies on the population, independently of the simulation.
function truth({p, fixed, hidden}) {
  if (fixed) return 0;
  const d = k => p ** k - (1 - p) ** k;
  let best = 0;
  for (let left = 0; left <= K; left++)
    for (let right = 0; right <= K; right++)
      if (!hidden || left === right) best = Math.max(best, (d(left) - d(right)) / 2);
  return best;
}

// Mulberry32. Restart each repetition on the same stream in every population,
// so revealing versus hiding the 60/40 class changes only the available label.
function generator(rep) {
  let state = (seed + Math.imul(rep, 0x9e3779b9)) >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = Math.imul(state ^ (state >>> 15), state | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Cache only the score calculation. Each simulated task gets fresh draws.
const bank = Array.from({length: K + 1}, (_, hits) =>
  Array.from({length: K}, (_, j) => coverage([{trials: K, hits}], [j + 1])));
const table = ['all', 'left', 'right'].map(z => bank.map(a => bank.map(b =>
  ({z, diff: a.map((v, j) => v - b[j])}))));

function addTask(rows, totals, squares, rand, world) {
  const left = rand() < 0.5;
  const p = left ? world.p : 1 - world.p;
  let oldHits = 0, newHits = 0;
  if (world.fixed) {
    oldHits = newHits = left ? K : 0;
  } else {
    for (let j = 0; j < K; j++) {
      oldHits += Number(rand() < p);
      newHits += Number(rand() < 1 - p);
    }
  }
  const group = world.hidden ? 0 : left ? 1 : 2;
  const row = table[group][oldHits][newHits];
  rows.push(row);
  for (let j = 0; j < K; j++) {
    const v = row.diff[j];
    totals[group][j + 1] += v;
    squares[group][j + 1] += v * v;
  }
}

// For a fixed policy, D is in [-1,1]. Hoeffding gives exp(-N*r^2/2)
// for either one-sided mean error. Use a union bound over the declared
// family on each side. The number of groups is fixed before observing data.
const radius = (n, groups) =>
  Math.sqrt(2 * Math.log((K + 1) ** groups / alpha) / n);

// Theorem 4 and Corollary 5, https://arxiv.org/pdf/0907.3740#page=2.
// Apply separately to (1+D)/2 and (1-D)/2, then rescale to [-1,1].
// The variance term rescales with D. The range term gains a factor two.
// Each task belongs to one group, so raw moments of a policy add across
// groups. The sample variance must be taken AFTER pooling, even for k=0.
function bernstein(n, hidden, totals, squares) {
  const policies = (K + 1) ** (hidden ? 1 : 2);
  const c = Math.log(2 * policies / alpha);
  let lower = 0, upper = 0, tight = 0; // The all-zero policy has known loss zero.
  const fixed = Math.log(2 / alpha);
  for (let i = 0; i < policies; i++) {
    const left = i % (K + 1), right = Math.floor(i / (K + 1));
    const sum = hidden ? totals[0][left] : totals[1][left] + totals[2][right];
    const sumSq = hidden ? squares[0][left] : squares[1][left] + squares[2][right];
    const variance = Math.max(0, sumSq - sum * sum / n) / (n - 1);
    const margin = i === 0 ? 0 : Math.sqrt(2 * variance * c / n) + 14 * c / (3 * (n - 1));
    lower = Math.max(lower, sum / n - margin);
    upper = Math.max(upper, sum / n + margin);
    const single = i === 0 ? 0 : Math.sqrt(2 * variance * fixed / n) + 14 * fixed / (3 * (n - 1));
    tight = Math.max(tight, sum / n + single);
  }
  return {lower, upper: Math.min(1, upper), tight: Math.min(1, tight)};
}

// A two-group policy has scores 1,0,...,0 on the left and zero on the
// right, so its pooled unbiased variance is exactly 1/n. All other policy
// scores in this fixture are zero or copies of this vector.
{
  const stats = [[0,0,0,0,0], [0,1,0,0,0], [0,0,0,0,0]];
  for (const hidden of [false, true]) {
    const n = 512, c = Math.log((hidden ? 10 : 50) / alpha);
    const data = hidden ? [stats[1]] : stats;
    const expected = (1 + Math.sqrt(2 * c)) / n + 14 * c / (3 * (n - 1));
    const {lower, upper} = bernstein(n, hidden, data, data);
    assert.equal(lower, 0);
    assert.ok(Math.abs(upper - expected) < 1e-12);
  }
}

function emptyCounts() {
  return {clear: 0, harm: 0, open: 0, both: 0, low: 0, high: 0, either: 0};
}

function record(out, clear, harm, low, high) {
  out[clear && harm ? 'both' : clear ? 'clear' : harm ? 'harm' : 'open']++;
  out.low += Number(low);
  out.high += Number(high);
  out.either += Number(low || high);
}

function evaluate(world) {
  assert.ok(Math.abs(truth(world) - world.loss) < 1e-12);
  const sizes = world.extended ? [512, 8192, 65536] : [512, 8192];
  const results = sizes.map(n => ({
    n, r: radius(n, world.hidden ? 1 : 2), bet: emptyCounts(), hoeff: emptyCounts(),
    eb: emptyCounts(), ebPlus: emptyCounts(),
  }));
  for (let rep = 0; rep < repetitions; rep++) {
    const rows = [], rand = generator(rep);
    const totals = table.map(() => Array(K + 1).fill(0));
    const squares = table.map(() => Array(K + 1).fill(0));
    for (const {n, r, bet, hoeff, eb, ebPlus} of results) {
      while (rows.length < n) addTask(rows, totals, squares, rand, world);
      const empirical = totals.reduce((s, t) => s + Math.max(0, ...t), 0) / n;
      const lo = empirical - r, hi = empirical + r;
      record(hoeff, hi < tolerance, lo > tolerance, hi < world.loss, lo > world.loss);
      const {lower, upper, tight} = bernstein(n, world.hidden, totals, squares);
      assert.ok(tight <= upper && tight >= empirical - 1e-12);
      record(ebPlus, tight < tolerance, lower > tolerance, tight < world.loss, lower > world.loss);
      assert.ok(lower <= empirical + 1e-12 && empirical <= upper + 1e-12);
      record(eb, upper < tolerance, lower > tolerance, upper < world.loss, lower > world.loss);
      const floor = logFloor(rows, bets), harmScore = harmTest(rows, 'policy');
      const clear = floor(tolerance) > cutoff, harm = harmScore(tolerance) > cutoff;
      // At the true loss both one-sided nulls hold. Count either rejection,
      // even if both tests reject and the operational verdict is withheld.
      const lowMiss = floor(world.loss) > cutoff, highMiss = harmScore(world.loss) > cutoff;
      // A conflict at any threshold must miss truth on at least one side.
      // Check flagged rows and the first replicate against full inversion.
      if (lowMiss || highMiss || rep === 0) {
        const box = interval(rows, 'policy');
        if (box.low > box.high) {
          record(bet, true, true, lowMiss, highMiss);
          continue;
        }
        assert.equal(clear, box.high < tolerance);
        assert.equal(harm, box.low > tolerance);
        if (rep === 0) {
          const reversed = interval(rows.toReversed(), 'policy');
          assert.ok(Math.abs(box.high - reversed.high) < 1e-10);
          assert.ok(Math.abs(box.low - reversed.low) < 1e-10);
        }
      }
      record(bet, clear, harm, lowMiss, highMiss);
    }
  }
  return results;
}

const text = [
  `Access Lab ${version} | Policy scope | Matched synthetic validation`,
  '',
  'No model calls. All entries below are simulated counts.',
  `Decision tolerance 2 percentage points. Each row uses ${repetitions} panels of N independent tasks.`,
  'All methods see identical paired tasks, four attempts per model, and the same',
  'pre-query groups. Each policy chooses one budget k=0..4 per group. The score',
  'is old minus new verified coverage, averaged over k-subsets of the four attempts.',
  'The zero action has no loss. Truth is the largest population mean over policies.',
  '',
  'The two task classes are equally likely. With visible classes the model hit',
  'probabilities are p and 1-p on the first class and swapped on the second.',
  'All attempts are independent given class. For p>=0.5, k=1 and 2 tie for',
  'the largest loss on the first class. Choosing k=0 on the other gives p-0.5.',
  'Hiding the class forces one k for everyone, making the 60/40 loss zero.',
  'Equal rates uses independent 50/50 draws. Same outcomes is a deterministic',
  'control where both models always solve the first class and never the second.',
  '',
  'All methods spend 0.025 per direction at each stated endpoint.',
  'Bet uses the product clearance test and order-invariant harm test with',
  'a threshold of 40 per direction. The latter averages over policies that use',
  'one common budget and policies that choose a budget separately by group.',
  'Hoeff uses the empirical maximum plus or minus sqrt(2 ln(5^G / 0.025) / N),',
  'simultaneous over the 5^G policies with G=1 hidden or G=2 visible groups.',
  'EB is a fixed-sample empirical Bernstein comparison over those same policies.',
  'For each policy, take its sample mean plus or minus the following margin,',
  'using its pooled unbiased sample variance V and c = ln(2 * 5^G / 0.025).',
  '  sqrt(2 V c / N) + 14 c / (3 (N-1))',
  'Maximize each endpoint separately. The all-zero action is included in the',
  'policy count and has known loss zero. The score range is [-1,1].',
  'EB+ keeps the simultaneous lower bound and uses c = ln(2 / 0.025) for',
  'upper bounds. The maximum covers the fixed true maximizer whenever its',
  'own bound covers it. This gives EB+ the same multiplicity advantage on clearance.',
  'Reference for EB, Theorem 4 and Corollary 5, https://arxiv.org/pdf/0907.3740#page=2',
  '',
  'Clear and Harm mean evidence below or above tolerance. Open means neither.',
  'Both means the interval bounds crossed. Open and Both withhold a decision.',
  'Low counts upper bounds that exclude the true loss by being too low.',
  'High counts lower bounds that exclude the true loss by being too high.',
  'Cover counts panels in which neither side excluded truth. This diagnostic',
  'checks the confidence procedure separately from the decision at 2 points.',
  '',
  'Population          Truth       N  Method   Clear  Harm  Open  Both   Low  High  Cover',
];
const pad = (n, width = 6) => String(n).padStart(width);
for (const world of panels) {
  for (const {n, bet, hoeff, eb, ebPlus} of evaluate(world)) {
    for (const [name, counts] of [['Bet', bet], ['Hoeff', hoeff], ['EB', eb], ['EB+',ebPlus]]) {
      const {clear, harm, open, both, low, high, either} = counts;
      assert.equal(clear + harm + open + both, repetitions);
      assert.ok(either <= low + high);
      text.push(world.name.padEnd(19) + pad((world.loss * 100).toFixed(1) + '%') +
        pad(n, 8) + '  ' + name.padEnd(6) + pad(clear, 7) + pad(harm) + pad(open) +
        pad(both) + pad(low) + pad(high) + pad(repetitions - either, 7));
    }
  }
  text.push('');
}
text.push(
  'The same simulated task stream supplies nested endpoints. Each endpoint is',
  'reported separately. Do not select a favorable stopping time for Hoeff or EB or',
  'combine the rows into independent replications. The larger equal-rates run',
  'shows whether the conservative baseline can eventually resolve a zero loss.',
  `At 8,192 tasks the Hoeffding margin is ${(100 * radius(8192, 2)).toFixed(2)} points for two groups and`,
  `${(100 * radius(8192, 1)).toFixed(2)} for one. Both exceed the tolerance even when the estimated loss is zero.`,
  `Simulation seed ${seed}. The largest Monte Carlo standard error for a single`,
  `estimated proportion is ${(50 / Math.sqrt(repetitions)).toFixed(2)} percentage points. Zero observed errors do not`,
  'establish zero risk. These populations do not measure performance on real tasks.',
  ''
);
const output = text.join('\n');
writeFileSync(new URL('./validation.txt', import.meta.url), output);
process.stdout.write(output);
