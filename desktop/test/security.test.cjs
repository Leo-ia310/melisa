const { test } = require('node:test');
const assert = require('node:assert/strict');
const { allowedURL, allowedRequest, webPreferences } = require('../src/security.cjs');
test('Solo el ERP y realtime locales; rechaza suplantación de host y esquemas privilegiados', () => {
  for (const url of ['http://melissa-sqlite.localhost:8001/app', 'ws://melissa-sqlite.localhost:9001/socket.io/'])
    assert.equal(allowedURL(url), true, url);
  for (const url of ['https://example.com','http://melissa-sqlite.localhost:8001.attacker.test',
    'http://melissa-sqlite.localhost.attacker.test:8001','http://user:pass@melissa-sqlite.localhost:8001',
    'file:///C:/Windows/win.ini','javascript:alert(1)','http://127.0.0.1:8000','http://melissa-sqlite.localhost:8000'])
    assert.equal(allowedURL(url), false, url);
  assert.equal(allowedRequest('blob:http://melissa-sqlite.localhost:8001/abc'), true);
  assert.equal(allowedRequest('blob:https://example.com/abc'), false);
});
test('El renderer no tiene Node, webview ni una excepción de sandbox', () => {
  assert.equal(webPreferences.nodeIntegration, false);
  assert.equal(webPreferences.contextIsolation, true);
  assert.equal(webPreferences.sandbox, true);
  assert.equal(webPreferences.webSecurity, true);
  assert.equal(webPreferences.webviewTag, false);
});
