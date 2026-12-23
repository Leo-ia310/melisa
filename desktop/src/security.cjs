const SITE = 'http://melissa-sqlite.localhost:8001';
const SOCKET = 'http://melissa-sqlite.localhost:9001';
function allowedURL(value) {
  try {
    const url = new URL(value);
    return !url.username && !url.password &&
      [SITE, SOCKET, SOCKET.replace('http:', 'ws:')].includes(url.origin);
  } catch { return false; }
}
function allowedRequest(value) {
  return allowedURL(value) || /^(data:|blob:http:\/\/melissa-sqlite\.localhost:8001\/)/.test(value);
}
const webPreferences = Object.freeze({
  nodeIntegration: false, contextIsolation: true, sandbox: true,
  webSecurity: true, allowRunningInsecureContent: false,
  webviewTag: false, spellcheck: false, partition: 'persist:melisa-desktop',
});
module.exports = { SITE, allowedURL, allowedRequest, webPreferences };
