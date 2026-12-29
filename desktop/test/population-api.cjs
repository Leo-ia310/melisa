// Authenticated, read-only checks; never log cookies or credentials.
const fs=require('node:fs');
const assert=require('node:assert/strict');
(async()=>{
 const base='http://127.0.0.1:8001';
 const host={Host:'melissa-sqlite.localhost'};
 const login=await fetch(base+'/api/method/login',{method:'POST',headers:{...host,'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({usr:'Administrator',pwd:fs.readFileSync('.local/admin-password.txt','utf8').trim()}),signal:AbortSignal.timeout(60000)});
 assert.equal(login.status,200);
 const cookie=login.headers.getSetCookie().map(c=>c.split(';')[0]).join('; ');
 const checks=[];
 async function api(method,args){
  const r=await fetch(base+'/api/method/'+method+'?'+new URLSearchParams(args),{headers:{...host,Cookie:cookie},signal:AbortSignal.timeout(60000)});
  assert.equal(r.status,200,'API '+method);
  return (await r.json()).message;
 }
 const employees=await api('frappe.client.get_list',{doctype:'Employee',fields:JSON.stringify(['name','employee_name']),filters:JSON.stringify({company:'MELISA Desarrollo'}),limit_page_length:'100'});
 assert.equal(employees.length,41);assert(employees.every(e=>!/(DEMO|PRUEBA)/i.test(e.employee_name)));
 checks.push({test:'Empleados con nombres naturales',passed:true,count:employees.length});
 for(const view of ['facturas','clientes','proveedores','productos']){
  const data=await api('erpnext.accounts.melisa.get_view',{view,company:'MELISA Desarrollo'});
  assert(data.rows.length>0);
  assert(data.rows.every(row=>!/(DEMO|PRUEBA-MELISA)/i.test([row.name,row.customer_name,row.supplier_name,row.item_name].filter(Boolean).join(' '))));
  checks.push({test:'Vista '+view,passed:true,count:data.count});
 }
 const itemGroup=await api('erpnext.selling.page.point_of_sale.point_of_sale.get_parent_item_group',{pos_profile:'Caja principal'});
 const pos=await api('erpnext.selling.page.point_of_sale.point_of_sale.get_items',{start:'0',page_length:'40',price_list:'Venta al público NIO',item_group:itemGroup,pos_profile:'Caja principal'});
 assert(pos.items.length>0);assert(pos.items.every(row=>!/(DEMO|PRUEBA)/i.test(row.item_name)));
 checks.push({test:'Productos del punto de venta',passed:true,count:pos.items.length});
 const result={at:new Date().toISOString(),passed:true,checks};
 fs.writeFileSync('desktop/evidencias/population-api.json',JSON.stringify(result,null,2));
 console.log(JSON.stringify(result,null,2));
})().catch(e=>{console.error(e.message);process.exitCode=1;});
