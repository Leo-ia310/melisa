"""Private full-site backup with an online SQLite snapshot; no secret output."""
import hashlib
import json
import os
import sqlite3
import tarfile
import tempfile
from datetime import datetime
from pathlib import Path

os.umask(0o077)
root = Path('/workspace/development')
sites = root / 'frappe-bench/sites'
site = sites / 'melissa-sqlite.localhost'
config = json.loads((site / 'site_config.json').read_text())
assert config['db_type'] == 'sqlite'
backup_dir = root / 'lab-backups'
backup_dir.mkdir(mode=0o700, exist_ok=True)
stamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
target = backup_dir / f'melisa-full-{stamp}.tar.gz'
source = site / 'db' / (config['db_name'] + '.db')
with tempfile.TemporaryDirectory(prefix='snapshot-', dir=backup_dir) as temporary:
    staging = Path(temporary)
    database = staging / source.name
    with sqlite3.connect(source.as_uri() + '?mode=ro', uri=True) as src, sqlite3.connect(database) as dst:
        src.backup(dst)
        assert dst.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    manifest = {'format': 1, 'site': site.name, 'db_file': source.name, 'at': stamp,
                'db_sha256': hashlib.file_digest(database.open('rb'), 'sha256').hexdigest(),
                'scope': 'SQLite snapshot, site config, public/private attachments; code version must match'}
    (staging / 'manifest.json').write_text(json.dumps(manifest, indent=2))
    with tarfile.open(target, 'w:gz') as archive:
        archive.add(database, arcname='db/' + source.name)
        archive.add(staging / 'manifest.json', arcname='manifest.json')
        archive.add(site / 'site_config.json', arcname='site_config.json')
        for relative in ('public/files', 'private/files'):
            folder = site / relative
            if folder.exists():
                # Tar contains attachments, never credentials from outside this site.
                for file in sorted(folder.rglob('*')):
                    if file.is_symlink():
                        raise RuntimeError('An attachment symlink requires manual review')
                archive.add(folder, arcname=relative)
target.chmod(0o600)
receipt = {'passed': True, 'archive': str(target), 'bytes': target.stat().st_size,
           'sha256': hashlib.file_digest(target.open('rb'), 'sha256').hexdigest(),
           'includes': ['consistent SQLite database', 'site configuration', 'public/private files'],
           'contains_secrets': True, 'permissions': oct(target.stat().st_mode & 0o777)}
(root / 'full-backup-receipt.json').write_text(json.dumps(receipt, indent=2))
print(json.dumps(receipt, indent=2))
