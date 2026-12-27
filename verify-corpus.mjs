// Run with Node.js 24. No packages, network access or output files.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read = file => readFileSync(new URL('./research/' + file, import.meta.url));
const {files, documentCount} = JSON.parse(read('index.json'));
const seen = new Set();
let bytes = 0;
for (const record of files) {
  const file = record.path;
  assert.match(file, /^[a-zA-Z0-9][a-zA-Z0-9_./-]+$/);
  assert.ok(!file.includes('..') && !seen.has(file), file);
  seen.add(file);
  const data = read(file);
  assert.equal(data.length, record.bytes, file);
  assert.equal(createHash('sha256').update(data).digest('hex'), record.sha256, file);
  bytes += data.length;
}
assert.equal(documentCount, files.filter(r => r.path.endsWith('.md')).length);
console.log('Verified ' + files.length + ' files including ' + documentCount + ' documents (' + bytes + ' bytes).');
