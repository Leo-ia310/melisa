const fs=require('node:fs/promises');
const path=require('node:path');
const crypto=require('node:crypto');
const {execFile}=require('node:child_process');
async function protectFile(projectRoot,file) {
  const powershell=path.join(process.env.SystemRoot || 'C:\\Windows','System32','WindowsPowerShell','v1.0','powershell.exe');
  const env={...process.env};
  // Windows keys are case-insensitive; Node passes only the first duplicate.
  for(const key of Object.keys(env))if(key.toUpperCase()==='PSMODULEPATH')delete env[key];
  env.PSModulePath=path.join(process.env.SystemRoot || 'C:\\Windows','System32','WindowsPowerShell','v1.0','Modules');
  await new Promise((resolve,reject)=>execFile(powershell,['-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',
    path.join(projectRoot,'runtime/maintenance/Protect-Backup.ps1'),'-TargetPath',file],
    {windowsHide:true,timeout:60000,env},
    error=>error ? reject(new Error(`No se pudieron restringir los permisos del respaldo (código ${error.code || 'sin respuesta'}, interrumpido ${Boolean(error.killed)}).`)) : resolve()));
}
async function exportBackup(backend,projectRoot,destination) {
  const folder=path.join(projectRoot,'.local','backup-export');
  await fs.mkdir(folder,{recursive:true});
  const temporary=path.join(folder,crypto.randomUUID()+'.tar.gz');
  let created=false;
  try {
    const receipt=await backend.createBackup();
    if(!/^\/workspace\/development\/lab-backups\/melisa-full-[\d-]+\.tar\.gz$/.test(receipt.archive))
      throw new Error('La ubicación del respaldo no es válida.');
    await backend.compose(['cp',`dev:${receipt.archive}`,temporary],120000);
    const handle=await fs.open(destination,'wx',0o600);
    await handle.close(); created=true;
    await protectFile(projectRoot,destination);
    await fs.copyFile(temporary,destination);
    await protectFile(projectRoot,destination);
    const hasher=crypto.createHash('sha256');
    for await(const chunk of require('node:fs').createReadStream(destination))hasher.update(chunk);
    const hash=hasher.digest('hex');
    if(hash!==receipt.sha256)throw new Error('La copia exportada no coincide con el respaldo.');
    return {bytes:receipt.bytes,sha256:hash,protected:true};
  }catch(error){
    // Only remove the new file created exclusively by this operation.
    if(created)await fs.rm(destination,{force:true}).catch(()=>{});
    throw error;
  }finally{
    await fs.rm(temporary,{force:true}).catch(()=>{});
  }
}
module.exports={exportBackup,protectFile};
