const { test } = require('node:test');
const assert = require('node:assert/strict');
const http = require('node:http');
const { once } = require('node:events');
const { createGateway } = require('../../runtime/gateway.cjs');

test('El puerto web envía Socket.IO al servicio realtime y conserva la API web', async t => {
  const web=http.createServer((_req,res)=>res.end('web'));
  const realtime=http.createServer((_req,res)=>res.end('realtime'));
  web.listen(0,'127.0.0.1');realtime.listen(0,'127.0.0.1');
  await Promise.all([once(web,'listening'),once(realtime,'listening')]);
  const gateway=createGateway('127.0.0.1',web.address().port,false,{host:'127.0.0.1',port:realtime.address().port});
  gateway.listen(0,'127.0.0.1');await once(gateway,'listening');
  t.after(()=>{for(const server of [gateway,web,realtime]){server.closeAllConnections();server.close();}});
  const url=`http://127.0.0.1:${gateway.address().port}`;
  assert.equal(await fetch(url+'/socket.io/?EIO=4').then(r=>r.text()),'realtime');
  assert.equal(await fetch(url+'/api/method/ping').then(r=>r.text()),'web');
  assert.equal(await fetch(url+'/socket.io-fake/').then(r=>r.text()),'web');
});
test('La pasarela conserva cuerpo y cookies; destino fijo y sin proxy CONNECT', async t => {
  const upstream = http.createServer((request,response) => {
    let body='';
    request.on('data',chunk=>{body+=chunk;});
    request.on('end',()=>{response.setHeader('Content-Type','application/json');
      response.end(JSON.stringify({path:request.url,body,host:request.headers.host,
        cookie:request.headers.cookie,proxyAuth:request.headers['proxy-authorization']}));});
  });
  upstream.listen(0,'127.0.0.1'); await once(upstream,'listening');
  const gateway=createGateway('127.0.0.1',upstream.address().port);
  gateway.listen(0,'127.0.0.1'); await once(gateway,'listening');
  t.after(()=>{gateway.closeAllConnections();gateway.close();upstream.closeAllConnections();upstream.close();});
  const url=`http://127.0.0.1:${gateway.address().port}`;
  const response=await fetch(url+'/api/check',{method:'POST',body:'example=123',headers:{Cookie:'dummy=test','Proxy-Authorization':'dummy-secret'}});
  const data=await response.json();
  assert.deepEqual(data,{path:'/api/check',body:'example=123',host:'melissa-sqlite.localhost:8001',cookie:'dummy=test'});
  await new Promise((resolve,reject)=>{
    const request=http.request({host:'127.0.0.1',port:gateway.address().port,path:'https://example.com/',method:'GET'},reply=>{
      assert.equal(reply.statusCode,400);reply.resume();reply.on('end',resolve);
    });request.on('error',reject);request.end();
  });
});
test('Upgrade de realtime conserva la conexión bidireccional al destino fijo', async t=>{
  const upstream=http.createServer();
  const sockets=new Set();
  const track=socket=>{sockets.add(socket);socket.on('close',()=>sockets.delete(socket));};
  upstream.on('connection',track);
  upstream.on('upgrade',(_req,socket,head)=>{
    socket.on('error',()=>{});
    socket.write('HTTP/1.1 101 Switching Protocols\r\nConnection: Upgrade\r\nUpgrade: websocket\r\n\r\n');
    if(head.length)socket.write(head);
    socket.on('data',data=>socket.write(data));
  });
  upstream.listen(0,'127.0.0.1');await once(upstream,'listening');
  const gateway=createGateway('127.0.0.1',upstream.address().port,true);
  gateway.on('connection',track);
  gateway.listen(0,'127.0.0.1');await once(gateway,'listening');
  t.after(()=>{for(const socket of sockets)socket.destroy();gateway.closeAllConnections();gateway.close();upstream.closeAllConnections();upstream.close();});
  await new Promise((resolve,reject)=>{
    const request=http.request({host:'127.0.0.1',port:gateway.address().port,path:'/socket.io/?test=1',headers:{Connection:'Upgrade',Upgrade:'websocket'}});
    request.on('error',reject);
    request.on('upgrade',(_response,socket)=>{
      socket.setTimeout(3000,()=>{socket.destroy();reject(new Error('Upgrade timed out'));});
      socket.once('data',data=>{assert.equal(data.toString(),'ping-test');socket.destroy();resolve();});
      socket.write('ping-test');
    });
    request.end();
  });
});
