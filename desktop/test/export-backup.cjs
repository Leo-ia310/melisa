const fs=require('node:fs/promises');
const path=require('node:path');
const assert=require('node:assert/strict');
const {Backend}=require('../src/backend.cjs');
const {exportBackup}=require('../src/maintenance.cjs');
(async()=>{
  const root=path.resolve(__dirname,'../..');
  const folder=path.join(root,'.local','backups');
  await fs.mkdir(folder,{recursive:true});
  const destination=path.join(folder,`PRUEBA-MELISA-${Date.now()}.tar.gz`);
  const result=await exportBackup(new Backend(root),root,destination);
  assert(result.protected && result.bytes>500);
  const report={...result,passed:true,destination,source:'native desktop backup/export code',at:new Date().toISOString()};
  await fs.writeFile(path.join(root,'desktop/evidencias/backup-export.json'),JSON.stringify(report,null,2));
  console.log(JSON.stringify(report,null,2));
})().catch(error=>{console.error(error.message);process.exitCode=1;});
