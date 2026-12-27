// Run with node verify.js. Synthetic probability tables only. No sampling of model outputs.
"use strict";
const assert = require("node:assert/strict");
const eps = 1e-10;
let seed = 714239;
function uniform() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296;
}
const sum = a => a.reduce((v, x) => v + x, 0);
function upperRoot(a, g) {
  if (g >= a) return 1;
  const b = 1 - a;
  let lo = b ** (1 / a), hi = 1;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (mid - b * mid ** b > g) hi = mid;
    else lo = mid;
  }
  return lo;
}
let lists = 0, inequalities = 0, attaining = 0;
// For every number of replaced slots, enumerate all multisets of challengers.
// Each row is a task's failure probabilities, incumbent first.
function check(rows, weights, K) {
  const best = Array(K + 1).fill(-Infinity);
  function recurse(used, start, misses) {
    const coverage = 1 - sum(rows.map((row, t) =>
      weights[t] * row[0] ** (K - used) * misses[t]));
    best[used] = Math.max(best[used], coverage);
    lists++;
    if (used === K) return;
    for (let j = start; j < rows[0].length; ++j)
      recurse(used + 1, j, misses.map((m, t) => m * rows[t][j]));
  }
  recurse(0, 1, weights.map(() => 1));
  const A = best[0], B = Math.max(...best), d = B - A;
  for (let r = 1; r < K; r++) {
    const g = Math.max(...best.slice(0, r + 1)) - A, a = r / K;
    const F = sum(rows.map((row, t) => weights[t] * row[0] ** (K-r)));
    assert(d <= (g + (1 - a) * (F - (1-A))) / a + eps);
    assert(d <= upperRoot(a, g) + eps);
    if (B > eps) assert(d <= B * upperRoot(a, g / B) + eps);
    inequalities++;
  }
  return best;
}
for (let K = 2; K <= 8; ++K) {
  for (let i = 0; i < 200; ++i) {
    const weights = Array.from({length: 10}, uniform), total = sum(weights);
    const rows = weights.map(() => Array.from({length: 6}, () =>
      uniform() < 0.25 ? Math.round(uniform()) : uniform()));
    check(rows, weights.map(w => w / total), K);
  }
  function specialists(B, x) {
    const rows = Array.from({length: K}, (_, t) => [x,
      ...Array.from({length: K}, (_, j) => +(t !== j))]);
    return check([...rows, Array(K + 1).fill(1)],
      [...Array(K).fill(B / K), 1 - B], K);
  }
  for (let r = 1; r < K; r++) {
    for (const B of [0.2, 0.75, 1]) for (const z of [0, 0.001, 0.05, 0.7, 1]) {
      const u = upperRoot(r / K, z), best = specialists(B, u ** (1 / K));
      assert(Math.abs(Math.max(...best) - B) < eps);
      assert(Math.abs(B - best[0] - B * u) < eps);
      assert(Math.abs(Math.max(...best.slice(0, r+1)) - best[0] - B * Math.min(z,r/K)) < eps);
      attaining++;
    }
  }
  if (K === 4) {
    for (const x of [0.7, 1 / Math.sqrt(2)]) {
      console.log("K=4, incumbent failure", x, "best coverage by replacements 0..4",
        specialists(1, x).map(n => +n.toFixed(8)));
    }
  }
}
console.log({lists, budget_radius_cases: inequalities, sharpness_examples: attaining});
