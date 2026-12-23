const path = require('node:path');
const fs = require('node:fs');
(async () => {
  const { packager } = await import('@electron/packager');
  const root = path.resolve(__dirname, '..');
  const builds = await packager({ dir: root, out: path.join(root, 'dist'),
    name: 'MELISA Desktop', executableName: 'MELISA Desktop', platform: 'win32', arch: 'x64',
    electronVersion: require('../package.json').devDependencies.electron,
    appVersion: require('../package.json').version, asar: true, overwrite: false,
    prune: true, ignore: [/^\/(dist|test|evidencias|scripts)(\/|$)/, /\.log$/],
    win32metadata: { ProductName: 'MELISA Desktop', FileDescription: 'MELISA Desktop — prototipo local SQLite' },
    extraResource: [path.join(root, 'THIRD-PARTY-NOTICES.md')],
  });
  fs.mkdirSync(path.join(root, 'evidencias'), { recursive: true });
  fs.writeFileSync(path.join(root, 'evidencias', 'package.json'), JSON.stringify({
    version: require('../package.json').version, platform: 'win32', arch: 'x64', builds,
    standaloneBackend: false, signed: false, at: new Date().toISOString(),
  }, null, 2));
  console.log(builds.join('\n'));
})().catch(error => { console.error(error.message); process.exitCode = 1; });
