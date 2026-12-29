// Prueba local de desarrollo; excluida del paquete distribuido.
const { app } = require('electron');
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { ready } = require('../src/main.cjs');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
ready.then(async state => {
  assert(state, 'Otra instancia de MELISA Desktop está abierta');
  const { win, root, backend } = state;
  const evidenceDir = path.join(root, 'desktop', 'evidencias');
  fs.mkdirSync(evidenceDir, { recursive: true });
  const checks = [];
  const check = (name, details) => checks.push({ test: name, passed: true, details });
  const prefs = win.webContents.getLastWebPreferences();
  assert(prefs.sandbox && prefs.contextIsolation && !prefs.nodeIntegration);
  assert.equal(await win.webContents.executeJavaScript('typeof require'), 'undefined');
  check('Renderer aislado', { sandbox: prefs.sandbox, contextIsolation: prefs.contextIsolation, nodeIntegration: prefs.nodeIntegration });
  const password = fs.readFileSync(path.join(root, '.local', 'admin-password.txt'), 'utf8').trim();
  // Se autentica contra el sitio local; no imprimir ni persistir contraseña o cookies.
  const loginStatus = await win.webContents.executeJavaScript(`(async () => {
    const response = await fetch('/api/method/login', {method:'POST',
      headers:{'Content-Type':'application/x-www-form-urlencoded'},
      body:new URLSearchParams({usr:'Administrator',pwd:${JSON.stringify(password)}})});
    return response.status;
  })()`);
  assert.equal(loginStatus, 200);
  const loggedUser = await win.webContents.executeJavaScript("fetch('/api/method/frappe.auth.get_logged_user').then(r=>r.json()).then(d=>d.message)");
  assert.equal(loggedUser, 'Administrator');
  check('Login Administrator dentro de Electron', 'Autenticación local correcta');
  await win.loadURL('http://melissa-sqlite.localhost:8001/desk/inicio');
  let boot;
  for (let attempt = 0; attempt < 60; attempt++) {
    boot = await win.webContents.executeJavaScript("Boolean(document.getElementById('melisa-barra') && document.querySelector('.melisa-card') && document.body.innerText.includes('Facturación'))");
    if (boot) break;
    await delay(1000);
  }
  assert(boot, 'La interfaz Desk no terminó de iniciar');
  check('Interfaz ERPNext original', { url: win.webContents.getURL(), loaded: boot });
  const pdf = await win.webContents.executeJavaScript(`(async () => {
    const response=await fetch('/api/method/frappe.utils.print_format.download_pdf?doctype=Sales%20Invoice&name=ACC-SINV-2026-00001&no_letterhead=1');
    const bytes=new Uint8Array(await response.arrayBuffer());
    return {status:response.status,bytes:bytes.length,header:String.fromCharCode(...bytes.slice(0,4))};
  })()`);
  assert.equal(pdf.status, 200);
  assert.equal(pdf.header, '%PDF');
  assert(pdf.bytes > 500);
  check('PDF de factura solicitado desde Electron', pdf);
  const externalBlocked = await win.webContents.executeJavaScript("fetch('https://example.com',{signal:AbortSignal.timeout(5000)}).then(()=>false).catch(()=>true)");
  assert(externalBlocked);
  check('Conexiones externas bloqueadas en Electron', externalBlocked);
  const realtime = await win.webContents.executeJavaScript("fetch('http://melissa-sqlite.localhost:9001/socket.io/?EIO=4&transport=polling').then(async r=>({status:r.status,handshake:(await r.text()).startsWith('0{')}))");
  assert.equal(realtime.status,200);
  assert(realtime.handshake);
  check('Realtime a través de la pasarela local',realtime);
  const offline=JSON.parse(await backend.compose(['exec','-T','-w','/workspace/development/frappe-bench',
    'dev','env/bin/python','/opt/lab/offline_check.py']));
  assert(offline.passed && offline.egress_probes.every(probe=>!probe.reachable));
  check('Backend sin ruta a internet y API local disponible',offline);
  const networks={};
  for(const service of ['dev','web','worker','scheduler','socketio','redis-cache','redis-queue']){
    const id=(await backend.compose(['ps','-q',service])).trim();
    networks[service]=Object.keys(JSON.parse(await backend.run(['inspect','--format','{{json .NetworkSettings.Networks}}',id])));
    assert.equal(networks[service].length,1);
    assert(networks[service][0].endsWith('_backend'));
  }
  check('Servicios de datos conectados solo a la red privada',networks);
  await delay(1500);
  win.show();
  await delay(1000);
  fs.writeFileSync(path.join(evidenceDir, 'desktop.png'), (await win.webContents.capturePage()).toPNG());
  const siteApps = JSON.parse(await backend.compose(['exec','-T','-w','/workspace/development/frappe-bench','dev','env/bin/python','-c',
    "import frappe,json; frappe.init(site='melissa-sqlite.localhost',sites_path='sites'); frappe.connect(); print(json.dumps({'db_type':frappe.conf.db_type,'apps':frappe.get_installed_apps()})); frappe.destroy()"]));
  assert.equal(siteApps.db_type, 'sqlite');
  assert(siteApps.apps.includes('hrms') && siteApps.apps.includes('erpnext'));
  check('Backend SQLite real', siteApps);
  const result = { at: new Date().toISOString(), versions: process.versions, checks };
  fs.writeFileSync(path.join(evidenceDir, 'electron-smoke.json'), JSON.stringify(result, null, 2));
  console.log(JSON.stringify({ passed: true, checks }, null, 2));
  app.quit();
}).catch(error => {
  console.error('La prueba de escritorio falló:', error.message);
  process.exitCode = 1;
  app.exit(1);
});
