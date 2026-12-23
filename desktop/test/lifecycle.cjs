// Prueba del ejecutable empaquetado y de su ciclo de vida; no escribe documentos.
const { spawn } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { Backend, ping } = require('../src/backend.cjs');
const root = path.resolve(__dirname, '../..');
const exe = path.join(root, 'desktop/dist/MELISA Desktop-win32-x64/MELISA Desktop.exe');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
const env = { ...process.env };
delete env.ELECTRON_RUN_AS_NODE;
function launch(args = []) {
  return spawn(exe, args, { cwd: root, env, stdio: 'ignore', windowsHide: false });
}
function exited(child, timeout) {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('El ejecutable no terminó en el tiempo previsto')), timeout);
    child.once('error', error => { clearTimeout(timer); reject(error); });
    child.once('exit', code => { clearTimeout(timer); resolve(code); });
  });
}
(async () => {
  const backend = new Backend(root);
  await backend.stop(true);
  assert.equal(await ping(), false, 'El laboratorio debe comenzar detenido');
  const startedAt = Date.now();
  const child = launch();
  const childExit = exited(child, 300000);
  // Evitar un rechazo no observado mientras se espera el healthcheck.
  childExit.catch(() => {});
  for (let attempt = 0; attempt < 120; attempt++) {
    if (await ping()) break;
    assert.equal(child.exitCode, null, 'La aplicación terminó antes de arrancar');
    await delay(2000);
  }
  assert(await ping(), 'El ejecutable no inició el backend');
  const startupMs = Date.now() - startedAt;
  await delay(5000);
  const secondCode = await exited(launch(), 20000);
  assert.equal(secondCode, 0);
  assert.equal(child.exitCode, null, 'La segunda instancia cerró la primera');
  assert.equal(await exited(launch(['--quit-and-stop']), 20000), 0);
  assert.equal(await childExit, 0);
  assert.equal(await ping(), false, 'Los servicios quedaron activos tras parada explícita');
  const running = (await backend.compose(['ps','--status','running','--services'])).trim();
  assert.equal(running, '');
  await backend.run(['volume','inspect','melissa-desktop-lab_lab-data','--format','{{.Name}}']);
  const result = { passed: true, executable: exe, startupMs, secondInstance: 'reused',
    explicitQuit: 'all lab services stopped', persistentVolume: 'preserved',
    scope: 'Existing Windows machine, Docker engine already running; not a clean/offline installation',
    at: new Date().toISOString() };
  fs.writeFileSync(path.join(root,'desktop/evidencias/lifecycle.json'), JSON.stringify(result,null,2));
  console.log(JSON.stringify(result,null,2));
})().catch(error => { console.error(error.message); process.exitCode = 1; });
