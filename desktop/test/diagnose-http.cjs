const fs=require('node:fs');
(async()=>{
 const base='http://127.0.0.1:8001';const headers={Host:'melissa-sqlite.localhost'};
 const login=await fetch(base+'/api/method/login',{method:'POST',headers:{...headers,'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({usr:'Administrator',pwd:fs.readFileSync('.local/admin-password.txt','utf8').trim()})});
 const cookie=login.headers.getSetCookie().map(c=>c.split(';')[0]).join('; ');
 for(const route of ['/desk/inicio','/desk/setup/home']){
  const r=await fetch(base+route,{headers:{...headers,Cookie:cookie}});const body=await r.text();
  const pre=r.status>=400?body.match(/<pre[^>]*>([\s\S]*?)<\/pre>/):null;
  console.log(JSON.stringify({route,status:r.status,error:pre?.[1].replace(/&quot;/g,'"').replace(/&#x27;/g,"'").replace(/&gt;/g,'>').replace(/&lt;/g,'<').slice(-6500)}));
 }
})().catch(e=>{console.error(e.message);process.exitCode=1;});
