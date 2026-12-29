// Exercises the actual generated search script with the complete exported text.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const file = path.resolve(__dirname, '../../output/pdf/MELISA-Catalogo-completo.html');
const html = fs.readFileSync(file, 'utf8');
const entries = [...html.matchAll(/<details class="entry">([\s\S]*?)<\/details>/g)].map(match => {
  const entry = { textContent: match[1].replace(/<[^>]*>/g, ' '), hidden: false };
  entry.classList = { toggle: (name, hidden) => { assert.equal(name, 'hidden'); entry.hidden = hidden; } };
  return entry;
});
assert.equal(entries.length, 1315);
const callbacks = {};
const input = { value: '', addEventListener: (name, fn) => { callbacks[name] = fn; } };
const count = { textContent: '' };
const document = { getElementById: id => id === 'search' ? input : count, querySelectorAll: () => entries };
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(script, { document });
assert.equal(entries.filter(e => !e.hidden).length, 1315);
const checked = [];
for (const query of ['Sales Invoice', 'nomina', 'nómina', 'Salary Slip employee', 'Account   Currency']) {
  input.value = query;
  callbacks.input();
  const visible = entries.filter(e => !e.hidden);
  assert(visible.length > 0, `No results for ${query}`);
  checked.push({ query, matches: visible.length });
}
input.value = 'FUNCION_QUE_NO_EXISTE_987654321';
callbacks.input();
assert.equal(entries.filter(e => !e.hidden).length, 0);
input.value = '';
callbacks.input();
assert.equal(entries.filter(e => !e.hidden).length, 1315);
console.log(JSON.stringify({ passed: true, entries: entries.length, checked }));
