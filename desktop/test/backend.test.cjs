const { test } = require('node:test');
const assert = require('node:assert/strict');
const { Backend, SERVICES } = require('../src/backend.cjs');
test('Al cerrar, conserva servicios que ya estaban activos y detiene solo los iniciados por Electron', async () => {
  const backend = new Backend(process.cwd());
  let argumentsUsed;
  backend.owned = ['web', 'worker'];
  backend.compose = async args => { argumentsUsed = args; };
  await backend.stop();
  assert.deepEqual(argumentsUsed, ['stop','--timeout','15','web','worker']);
  assert.deepEqual(backend.owned, []);
});
test('Parada explícita limitada a servicios del laboratorio; nunca elimina volúmenes', async () => {
  const backend = new Backend(process.cwd());
  let argumentsUsed;
  backend.compose = async args => { argumentsUsed = args; };
  await backend.stop(true);
  assert.deepEqual(argumentsUsed, ['stop','--timeout','15',...SERVICES]);
  assert.equal(argumentsUsed.includes('down'), false);
});
test('Si falla el respaldo, restablece los servicios suspendidos',async()=>{
  const backend=new Backend(process.cwd());
  const calls=[];
  backend.compose=async args=>{calls.push(args);if(args[0]==='exec')throw new Error('fixture-backup-error');return '';};
  await assert.rejects(backend.createBackup(),/fixture-backup-error/);
  assert.equal(calls[0][0],'stop');
  assert.equal(calls.at(-1)[0],'up');
});
