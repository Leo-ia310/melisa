const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { execFile } = require('node:child_process');
const SERVICES = ['gateway','dev','redis-cache','redis-queue','web','worker','scheduler','socketio'];
function findProjectRoot(startPaths) {
  for (const start of startPaths) {
    let dir = path.resolve(start);
    for (let depth = 0; depth < 9; depth++) {
      if (fs.existsSync(path.join(dir, 'compose.sqlite.yml')) &&
          fs.existsSync(path.join(dir, 'laboratorio', 'README.md'))) return dir;
      const parent = path.dirname(dir);
      if (parent === dir) break;
      dir = parent;
    }
  }
  throw new Error('No se encontró Melissa Desktop. Mantenga el ejecutable dentro de la carpeta del proyecto.');
}
function ping() {
  return new Promise(resolve => {
    const req = http.get({ hostname: '127.0.0.1', port: 8001, path: '/api/method/ping',
      headers: { Host: 'melissa-sqlite.localhost' }, timeout: 3000 }, response => {
      let body = '';
      response.on('data', chunk => { if (body.length < 8192) body += chunk; });
      response.on('end', () => {
        try { resolve(response.statusCode === 200 && JSON.parse(body).message === 'pong'); }
        catch { resolve(false); }
      });
    });
    req.on('timeout', () => req.destroy());
    req.on('error', () => resolve(false));
  });
}
class Backend {
  constructor(root) {
    this.root = root;
    this.owned = [];
    const officialPath = path.join(process.env.ProgramFiles || 'C:\\Program Files',
      'Docker', 'Docker', 'resources', 'bin', 'docker.exe');
    this.docker = fs.existsSync(officialPath) ? officialPath : 'docker';
  }
  run(args, timeout = 180000) {
    return new Promise((resolve, reject) => {
      execFile(this.docker, args, { cwd: this.root, windowsHide: true, timeout,
        maxBuffer: 4 * 1024 * 1024, encoding: 'utf8' }, (error, stdout) => {
        // Nunca incluir stdout/stderr de Docker en errores ni registros.
        if (error) reject(new Error(`Docker no completó ${args[0]} (código ${error.code || 'sin respuesta'}).`));
        else resolve(stdout);
      });
    });
  }
  compose(args, timeout) { return this.run(['compose','-f','compose.sqlite.yml','--profile','app',...args], timeout); }
  async start(progress = () => {}) {
    progress('Comprobando servicios locales…');
    try { await this.run(['info','--format','{{.ServerVersion}}'], 15000); }
    catch {
      progress('Iniciando Docker Desktop…');
      await this.run(['desktop','start','--timeout','180'], 200000);
    }
    const running = new Set((await this.compose(['ps','--status','running','--services']))
      .trim().split(/\r?\n/).filter(Boolean));
    this.owned = SERVICES.filter(service => !running.has(service));
    progress('Comprobando código y recursos locales…');
    await this.compose(['run','--rm','--no-deps','stage'], 210000);
    progress('Preparando ERPNext, SQLite y tareas de fondo…');
    await this.compose(['up','-d','--wait','--wait-timeout','180'], 210000);
    if (!await ping()) throw new Error('El ERP local no respondió. Revise Estado-Melissa-Desktop.bat.');
    progress('Abriendo MELISA Desktop…');
  }
  async stop(all = false) {
    const selected = all ? SERVICES : this.owned;
    if (selected.length) await this.compose(['stop','--timeout','15',...selected], 90000);
    this.owned = [];
  }
  async createBackup() {
    // Quiesce writers so the database snapshot and attachments share one state.
    const writers=['web','worker','scheduler'];
    await this.compose(['stop','--timeout','15',...writers],90000);
    try {
      return JSON.parse(await this.compose(['exec','-T','-w','/workspace/development/frappe-bench',
        'dev','env/bin/python','/opt/lab/full_backup.py'],120000));
    } finally {
      await this.compose(['up','-d','--wait','--wait-timeout','180'],210000);
    }
  }
}
module.exports = { Backend, findProjectRoot, ping, SERVICES };
