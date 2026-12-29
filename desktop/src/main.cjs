const { app, BrowserWindow, Menu, dialog } = require('electron');
const path = require('node:path');
const fs = require('node:fs');
const { Backend, findProjectRoot } = require('./backend.cjs');
const { SITE, allowedURL, allowedRequest, webPreferences } = require('./security.cjs');
const { exportBackup } = require('./maintenance.cjs');

app.setName('MELISA Desktop');
app.setAppUserModelId('ni.melisa.desktop.prototype');
app.setPath('userData', path.join(app.getPath('appData'), 'MELISA Desktop'));
app.commandLine.appendSwitch('host-resolver-rules', 'MAP melissa-sqlite.localhost 127.0.0.1');
app.commandLine.appendSwitch('lang', 'es');
const locked = app.requestSingleInstanceLock();
let win, backend, stopAll = false, quitting = false, backupJob = null;
if (!locked) app.quit();
app.on('second-instance', (_event, commandLine) => {
  if (commandLine.includes('--quit-and-stop')) { stopAll = true; app.quit(); return; }
  if (win) { if (win.isMinimized()) win.restore(); win.show(); win.focus(); }
});

const ready = locked ? app.whenReady().then(async () => {
  const root = findProjectRoot([app.getAppPath(), path.dirname(process.execPath)]);
  backend = new Backend(root);
  if (process.argv.includes('--quit-and-stop')) {
    await backend.stop(true);
    app.quit();
    return null;
  }
  win = new BrowserWindow({ width: 1360, height: 900, minWidth: 900, minHeight: 640,
    title: 'MELISA Desktop', backgroundColor: '#f6f8fb', webPreferences });
  const session = win.webContents.session;
  // Invalidate HTTP 404s cached while the ERPNext dist overlay was missing.
  // Keep cookies, login, user preferences and the normal cache on later starts.
  const cacheMarker = path.join(app.getPath('userData'), 'melisa-assets-version.txt');
  const assetsVersion = 'linux-assets-20261229-1';
  if (!fs.existsSync(cacheMarker) || fs.readFileSync(cacheMarker, 'utf8') !== assetsVersion) {
    await session.clearCache();
    fs.writeFileSync(cacheMarker, assetsVersion);
  }
  session.setPermissionRequestHandler((_contents, _permission, callback) => callback(false));
  session.setPermissionCheckHandler(() => false);
  session.webRequest.onBeforeRequest({ urls: ['http://*/*','https://*/*','ws://*/*','wss://*/*','ftp://*/*'] },
    (details, callback) => callback({ cancel: !allowedRequest(details.url) }));
  win.webContents.on('will-navigate', (event, url) => { if (!allowedURL(url)) event.preventDefault(); });
  win.webContents.on('will-redirect', (event, url) => { if (!allowedURL(url)) event.preventDefault(); });
  win.webContents.setWindowOpenHandler(({ url }) => {
    // El contenido del ERP permanece en la misma ventana y sesión aislada.
    if (allowedURL(url)) setImmediate(() => { if (!win.isDestroyed()) win.loadURL(url).catch(() => {}); });
    return { action: 'deny' };
  });
  session.on('will-download', (_event, item) => {
    if (!allowedURL(item.getURL())) item.cancel();
    // Electron presenta su diálogo de destino; no abrir ejecutables descargados.
  });
  win.on('page-title-updated', event => {
    event.preventDefault();
    win.setTitle('MELISA Desktop — SQLite · Prototipo');
  });
  Menu.setApplicationMenu(Menu.buildFromTemplate([
    { label: 'Archivo', submenu: [
      { label: 'Inicio', click: () => win.loadURL(`${SITE}/desk/inicio`).catch(showError) },
      { label: 'Imprimir…', accelerator: 'CmdOrCtrl+P', click: () => win.webContents.print({ silent: false }) },
      { id:'backup', label:'Crear copia de seguridad…', click:async()=>{
        if(backupJob)return;
        const destination=await dialog.showSaveDialog(win,{title:'Guardar copia de MELISA',
          defaultPath:path.join(root,'.local',`MELISA-${new Date().toISOString().replace(/[:.]/g,'-')}.tar.gz`),
          filters:[{name:'Copia completa de MELISA',extensions:['tar.gz']}]});
        if(destination.canceled || !destination.filePath)return;
        Menu.getApplicationMenu().getMenuItemById('backup').enabled=false;
        backupJob=exportBackup(backend,root,destination.filePath);
        try {
          await backupJob;
          if(!quitting)await dialog.showMessageBox(win,{type:'info',title:'Copia de seguridad',
            message:'La copia se guardó y verificó correctamente.',
            detail:'Incluye la base de datos, configuración y adjuntos. El archivo está restringido a tu usuario de Windows y SYSTEM.'});
        }catch(error){if(!quitting)dialog.showErrorBox('Copia de seguridad',error.message);}
        finally{backupJob=null;Menu.getApplicationMenu()?.getMenuItemById('backup') && (Menu.getApplicationMenu().getMenuItemById('backup').enabled=true);}
      } },
      { type: 'separator' },
      { label: 'Detener servicios de escritorio y salir', click: () => { stopAll = true; app.quit(); } },
      { label: 'Salir', accelerator: 'Alt+F4', click: () => app.quit() },
    ] },
    { label: 'Editar', submenu: [{ role: 'undo', label: 'Deshacer' }, { role: 'redo', label: 'Rehacer' },
      { type: 'separator' }, { role: 'cut', label: 'Cortar' }, { role: 'copy', label: 'Copiar' },
      { role: 'paste', label: 'Pegar' }, { role: 'selectAll', label: 'Seleccionar todo' }] },
    { label: 'Ver', submenu: [{ role: 'reload', label: 'Recargar' }, { role: 'resetZoom', label: 'Tamaño original' },
      { role: 'zoomIn', label: 'Acercar' }, { role: 'zoomOut', label: 'Alejar' },
      { role: 'togglefullscreen', label: 'Pantalla completa' }] },
    { label: 'Ayuda', submenu: [{ label: 'Acerca de MELISA Desktop', click: () => dialog.showMessageBox(win, {
      type: 'info', title: 'MELISA Desktop 0.2.0',
      message: 'Escritorio local con SQLite',
      detail: 'ERPNext, Frappe y Frappe HR conservan sus licencias e interfaz.\nBackend aislado de internet; requiere Docker/WSL.\nCobros y pagos: prueba funcional corregida.\nAdministrator: contraseña en .local/admin-password.txt del proyecto.',
    }) }] },
  ]));
  await win.loadFile(path.join(__dirname, 'splash.html'));
  await backend.start(message => {
    if (!win.isDestroyed()) win.webContents.executeJavaScript(
      `document.getElementById('status').textContent=${JSON.stringify(message)}`).catch(() => {});
  });
  if (!win.isDestroyed()) await win.loadURL(`${SITE}/desk/inicio`);
  return { win, backend, root };
}) : Promise.resolve(null);

function showError(error) {
  // El mensaje no incluye salida de comandos, configuración ni credenciales.
  if (!quitting) dialog.showErrorBox('No se pudo abrir MELISA Desktop', error.message);
}
ready.catch(error => { showError(error); app.quit(); });
app.on('window-all-closed', () => app.quit());
app.on('before-quit', event => {
  if (quitting) return;
  event.preventDefault();
  quitting = true;
  ready.catch(() => {}).then(async () => {
    if(backupJob)await backupJob.catch(()=>{});
    try { if (backend) await backend.stop(stopAll); }
    catch { dialog.showErrorBox('Servicios locales', 'No se pudieron detener los servicios. Use Detener-Melissa-Desktop.bat. Sus datos se conservan.'); }
    app.exit();
  });
});
module.exports = { ready };
