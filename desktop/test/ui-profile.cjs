// Diagnóstico local de lectura: no registra contraseñas, cookies ni cuerpos HTTP.
const {app, BrowserWindow}=require('electron');
const fs=require('node:fs');
const path=require('node:path');
const {allowedRequest}=require('../src/security.cjs');
const root=path.resolve(__dirname,'../..');
const label=process.argv[2]||'before';
const initialRoute=process.argv[3]||'setup/home';
const log=message=>fs.appendFileSync(path.join(root,'desktop/evidencias',`ui-profile-${label}.log`),message+'\n');
setTimeout(()=>{log('Tiempo máximo de diagnóstico agotado');app.exit(2);},180000).unref();
app.setPath('userData',path.join(root,'.local','ui-profile'));
app.commandLine.appendSwitch('host-resolver-rules','MAP melissa-sqlite.localhost 127.0.0.1');
const wait=ms=>new Promise(r=>setTimeout(r,ms));
app.whenReady().then(async()=>{
 const win=new BrowserWindow({show:false,width:1360,height:900,webPreferences:{sandbox:true,contextIsolation:true,nodeIntegration:false,backgroundThrottling:false}});
 await win.webContents.session.clearCache();
 const requests=[];const pending=new Map();const errors=[];
 win.webContents.session.webRequest.onBeforeRequest((d,cb)=>{pending.set(d.id,{url:new URL(d.url).pathname,start:performance.now()});cb({cancel:!allowedRequest(d.url)&&!d.url.startsWith('devtools:')});});
 win.webContents.session.webRequest.onCompleted(d=>{const p=pending.get(d.id);if(p)requests.push({path:p.url,status:d.statusCode,ms:Math.round(performance.now()-p.start)});pending.delete(d.id);});
 win.webContents.on('console-message',(_e,...args)=>{const d=args[0];const msg=typeof d==='object'?d.message:args[1];if(String(msg).includes('fiscal_year') || String(msg).includes('Uncaught')){errors.push(String(msg).slice(0,400));log('Error JS: '+String(msg).slice(0,250));}});
 const start=performance.now();log('Cargando login');await win.loadURL('http://melissa-sqlite.localhost:8001/login');log('Login cargado');
 const pwd=fs.readFileSync(path.join(root,'.local/admin-password.txt'),'utf8').trim();
 const status=await win.webContents.executeJavaScript(`fetch('/api/method/login',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({usr:'Administrator',pwd:${JSON.stringify(pwd)}})}).then(r=>r.status)`);
 if(status!==200)throw Error('Login de diagnóstico falló');
 log('Autenticación correcta');await win.loadURL('http://melissa-sqlite.localhost:8001/desk/'+initialRoute);log('Desk cargado');
 await win.webContents.capturePage().then(img=>fs.writeFileSync(path.join(root,'desktop/evidencias',`ui-profile-${label}-boot.png`),img.toPNG()));
 for(let i=0;i<90;i++){if(await win.webContents.executeJavaScript('Boolean(window.frappe?.boot && frappe.router)'))break;await wait(1000);}
 await wait(3000);
 const bootMs=Math.round(performance.now()-start);
 const fiscalFilters=await win.webContents.executeJavaScript(`frappe.dashboard_utils.get_all_filters({dynamic_filters_json:JSON.stringify({from_fiscal_year:'erpnext.utils.get_fiscal_year()',to_fiscal_year:'erpnext.utils.get_fiscal_year()'})})`);
 log('Boot listo: '+bootMs);
 const routes=[];
 for(const route of ['inicio','facturacion','contabilidad','point-of-sale']){
  log('Ruta: '+route);
  const t=performance.now();await win.webContents.executeJavaScript(`frappe.set_route(${JSON.stringify(route)});void 0`);
  let ready=false;
  const selector=route==='inicio'?'.melisa-card':route==='point-of-sale'?'.items-container .item-wrapper':'.melisa-grid tbody tr';
  for(let i=0;i<200;i++){
   ready=await win.webContents.executeJavaScript(`frappe.get_route()[0]===${JSON.stringify(route)} && $('.page-container:visible').find(${JSON.stringify(selector)}).length>0`);
   if(ready)break;await wait(100);
  }
  const routeReadyMs=Math.round(performance.now()-t);
  await wait(1000);
  routes.push(await win.webContents.executeJavaScript(`({route:${JSON.stringify(route)},ready:${ready},routeReadyMs:${routeReadyMs},text:document.body.innerText.slice(-4500),modal:$('.modal:visible').text().slice(0,1000),cards:document.querySelectorAll('.melisa-card').length,language:frappe.boot.lang})`));
  await win.webContents.capturePage().then(img=>fs.writeFileSync(path.join(root,'desktop/evidencias',`ui-profile-${label}-${route}.png`),img.toPNG()));
 }
 const result={at:new Date().toISOString(),label,initialRoute,bootMs,fiscalFilters,errors,routes,requests};
 fs.writeFileSync(path.join(root,'desktop/evidencias',`ui-profile-${label}.json`),JSON.stringify(result,null,2));
 console.log(JSON.stringify({label,bootMs,errors,routes,slowest:requests.sort((a,b)=>b.ms-a.ms).slice(0,18)},null,2));
 await win.webContents.capturePage().then(img=>fs.writeFileSync(path.join(root,'desktop/evidencias',`ui-profile-${label}.png`),img.toPNG()));
 app.exit();
}).catch(e=>{log(e.message);app.exit(1);});
