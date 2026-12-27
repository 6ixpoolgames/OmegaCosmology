// Use only the index that ships with this edition. No network or dependencies.
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve, sep} from 'node:path';
import {createHash} from 'node:crypto';

const root = fileURLToPath(new URL('../', import.meta.url));
const index = JSON.parse(readFileSync(resolve(root, 'library.json'), 'utf8'));
const [action, ...args] = process.argv.slice(2);

function read(file) {
  const full = resolve(root, file);
  if (!full.startsWith(root) || file.includes('\\') || file.split('/').includes('..') ||
      full !== root + file.split('/').join(sep)) {
    throw new Error('Invalid path in index');
  }
  return readFileSync(full);
}

if (action === 'verify') {
  const seen = new Set();
  let failed = 0;
  for (const {path, bytes, sha256} of index.files) {
    try {
      if (seen.has(path)) throw new Error('duplicate entry');
      seen.add(path);
      const data = read(path);
      if (data.length !== bytes || createHash('sha256').update(data).digest('hex') !== sha256) {
        throw new Error('content differs');
      }
    } catch (e) {
      console.error(path + ' — ' + (e.code || e.message));
      failed++;
    }
  }
  if (!seen.size || failed) {
    console.error('Verification failed. Check the index and the reported files.');
    process.exitCode = 1;
  } else {
    console.log('Verified ' + seen.size + ' files against library.json.');
  }
} else if (action === 'find' && args.length) {
  const query = args.join(' ').trim().toLowerCase();
  if (!query) throw new Error('Enter a search phrase');
  const matches = [];
  for (const item of index.files) {
    if (!item.path.endsWith('.md')) continue;
    const lines = read(item.path).toString('utf8').split(/\r?\n/);
    const n = lines.findIndex(l => l.toLowerCase().includes(query));
    if (n < 0) continue;
    const line = lines[n].replace(/[\u0000-\u001f\u007f-\u009f]/g, ' ');
    const start = Math.max(0, line.toLowerCase().indexOf(query) - 55);
    const snippet = (start ? '…' : '') + line.slice(start, start + 170).trim() +
      (line.length > start + 170 ? '…' : '');
    matches.push({inTitle: item.title?.toLowerCase().includes(query) || false,
      text: item.path + ':' + (n + 1) + '\n  ' + snippet});
  }
  matches.sort((a, b) => Number(b.inTitle) - Number(a.inTitle));
  for (const match of matches) console.log(match.text);
  console.log(matches.length + ' matching documents.');
} else {
  console.log('node tools/library.mjs find "search phrase"\nnode tools/library.mjs verify');
  if (action) process.exitCode = 2;
}
