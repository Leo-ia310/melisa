// Fixed-destination loopback gateway: no forward proxy, CONNECT or shell access.
const http = require('node:http');
const net = require('node:net');
const SITE = 'melissa-sqlite.localhost';
function createGateway(targetHost, targetPort, socketIO = false, realtimeTarget = null) {
  const validPath = value => typeof value === 'string' && value.startsWith('/') && !value.startsWith('//');
  const destination = request => realtimeTarget && request.url.startsWith('/socket.io/')
    ? realtimeTarget : { host: targetHost, port: targetPort };
  const headersFor = request => {
    const headers = { ...request.headers, host: `${SITE}:${socketIO ? 9001 : 8001}`,
      'x-forwarded-host': `${SITE}:8001`, 'x-forwarded-proto': 'http' };
    delete headers['proxy-authorization'];
    delete headers['proxy-connection'];
    delete headers['x-frappe-site-name'];
    return headers;
  };
  const server = http.createServer((request, response) => {
    if (!validPath(request.url)) { response.writeHead(400); response.end(); return; }
    const headers = headersFor(request);
    delete headers.connection;
    delete headers.upgrade;
    const target = destination(request);
    const upstream = http.request({ hostname: target.host, port: target.port,
      method: request.method, path: request.url, headers, timeout: 120000 }, reply => {
      response.writeHead(reply.statusCode, reply.headers);
      reply.pipe(response);
      reply.on('error', () => response.destroy());
    });
    upstream.on('timeout', () => upstream.destroy());
    upstream.on('error', () => {
      if (!response.headersSent) response.writeHead(502, { 'Content-Type': 'text/plain; charset=utf-8' });
      response.end('El servicio local aún no está disponible.');
    });
    request.on('aborted', () => upstream.destroy());
    response.on('close', () => { if (!response.writableEnded) upstream.destroy(); });
    request.pipe(upstream);
  });
  server.on('connect', (_request, socket) => socket.end('HTTP/1.1 405 Method Not Allowed\r\n\r\n'));
  server.on('upgrade', (request, socket, head) => {
    if ((!socketIO && !realtimeTarget) || !validPath(request.url) || !request.url.startsWith('/socket.io/')) {
      socket.end('HTTP/1.1 403 Forbidden\r\n\r\n'); return;
    }
    const target = destination(request);
    const upstream = net.connect(target.port, target.host, () => {
      const headers = headersFor(request);
      let opening = `${request.method} ${request.url} HTTP/${request.httpVersion}\r\n`;
      for (const [key,value] of Object.entries(headers)) {
        if (value != null) opening += `${key}: ${Array.isArray(value) ? value.join(', ') : value}\r\n`;
      }
      upstream.write(opening + '\r\n');
      if (head.length) upstream.write(head);
      socket.pipe(upstream).pipe(socket);
    });
    upstream.on('error', () => socket.destroy());
    upstream.on('close', () => socket.destroy());
    socket.on('error', () => upstream.destroy());
    socket.on('close', () => upstream.destroy());
  });
  return server;
}
if (require.main === module) {
  const servers = [createGateway('web',8001,false,{host:'socketio',port:9001}),createGateway('socketio',9001,true)];
  servers[0].listen(8001,'0.0.0.0');
  servers[1].listen(9001,'0.0.0.0');
  process.on('SIGTERM', () => {
    for (const server of servers) { server.close(); server.closeAllConnections(); }
    setTimeout(() => process.exit(0),4000).unref();
  });
}
module.exports = { createGateway };
