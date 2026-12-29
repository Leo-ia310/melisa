// Actualiza solo el código ASAR del prototipo instalado; conserva el anterior.
// Ejecutar con la ventana de MELISA Desktop cerrada.
const fs=require('node:fs');
const path=require('node:path');
(async()=>{
 const {createPackage}=await import('@electron/asar');
 const root=path.resolve(__dirname,'../..');
 const stamp=new Date().toISOString().replace(/[:.]/g,'-');
 const stage=path.join(root,'.local',`desktop-code-${stamp}`);
 fs.mkdirSync(stage,{recursive:true});
 fs.cpSync(path.join(root,'desktop/src'),path.join(stage,'src'),{recursive:true});
 for(const file of ['package.json','THIRD-PARTY-NOTICES.md'])fs.copyFileSync(path.join(root,'desktop',file),path.join(stage,file));
 const resource=path.join(root,'desktop/dist/MELISA Desktop-win32-x64/resources');
 const current=path.join(resource,'app.asar');
 const backup=path.join(resource,`app-before-${stamp}.asar`);
 const next=path.join(resource,`app-next-${stamp}.asar`);
 await createPackage(stage,next);
 fs.renameSync(current,backup);
 try{fs.renameSync(next,current);}catch(error){fs.renameSync(backup,current);throw error;}
 console.log(JSON.stringify({updated:true,backup:path.basename(backup),bytes:fs.statSync(current).size}));
})().catch(e=>{console.error(e.message);process.exitCode=1;});
