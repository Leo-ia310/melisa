const http=require('node:http');
const fs=require('node:fs');
const path=require('node:path');
const os=require('node:os');
function request(route){return new Promise((resolve,reject)=>{
  const start=performance.now();let first;let bytes=0;let body='';
  const req=http.get({host:'127.0.0.1',port:8001,path:route,headers:{Host:'melissa-sqlite.localhost'},timeout:60000},res=>{
    first=performance.now();res.on('data',chunk=>{bytes+=chunk.length;if(route==='/login')body+=chunk;});
    res.on('end',()=>resolve({route,status:res.statusCode,ttfbMs:Math.round(first-start),totalMs:Math.round(performance.now()-start),bytes,body}));});
  req.on('timeout',()=>req.destroy(new Error('timeout')));req.on('error',reject);
});}
(async()=>{
  const label=process.argv[2]||'baseline';const results=[];
  for(let i=0;i<3;i++)results.push(await request('/api/method/ping'));
  const login=await request('/login');results.push(login);
  const assets=[...login.body.matchAll(/(?:src|href)=["'](\/assets\/[^"']+\.(?:js|css))["']/g)].map(m=>m[1]).slice(0,4);
  const concurrent=performance.now();const assetResults=await Promise.all(assets.map(request));
  const assetBatchMs=Math.round(performance.now()-concurrent);
  const report={label,at:new Date().toISOString(),freeMemoryMB:Math.round(os.freemem()/1048576),assetBatchMs,
    results:[...results,...assetResults].map(({body,...rest})=>rest)};
  const file=path.resolve(__dirname,'../evidencias',`performance-${label}.json`);
  fs.writeFileSync(file,JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));
})().catch(e=>{console.error(e.message);process.exitCode=1;});
