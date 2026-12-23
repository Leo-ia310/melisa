"""Restore to a NEW laboratory site, never overwrite a database or source site."""
import hashlib
import json
import os
import sqlite3
import tarfile
from datetime import datetime
from pathlib import Path, PurePosixPath

os.umask(0o077)
root = Path('/workspace/development')
receipt = json.loads((root / 'full-backup-receipt.json').read_text())
archive_path = Path(receipt['archive'])
assert archive_path.resolve().is_relative_to(root / 'lab-backups')
assert hashlib.file_digest(archive_path.open('rb'), 'sha256').hexdigest() == receipt['sha256']
sites = root / 'frappe-bench/sites'
source = sites / 'melissa-sqlite.localhost'
site_name = 'melissa-restore-' + datetime.now().strftime('%Y%m%d%H%M%S%f') + '.localhost'
target = sites / site_name
assert not target.exists()
target.mkdir(mode=0o700)
with tarfile.open(archive_path, 'r:gz') as archive:
    members = archive.getmembers()
    for member in members:
        name = PurePosixPath(member.name)
        assert not name.is_absolute() and '..' not in name.parts
        assert member.isfile() or member.isdir()
        assert member.name in ('manifest.json', 'site_config.json') or (
            name.parts[0] in ('db','public','private') and
            (name.parts[0] == 'db' or len(name.parts) >= 2 and name.parts[1] == 'files'))
    archive.extractall(target, members=members, filter='data')
for folder in ('logs','locks','public/files','private/files','private/backups'):
    (target / folder).mkdir(parents=True, exist_ok=True, mode=0o700)
manifest = json.loads((target / 'manifest.json').read_text())
database = target / 'db' / manifest['db_file']
assert hashlib.file_digest(database.open('rb'), 'sha256').hexdigest() == manifest['db_sha256']
config = json.loads((target / 'site_config.json').read_text())
config['pause_scheduler'] = 1
config['host_name'] = 'http://' + site_name + ':8001'
(target / 'site_config.json').write_text(json.dumps(config, indent=2))
(target / 'site_config.json').chmod(0o600)
database.chmod(0o600)
summary = {}
with sqlite3.connect(database) as db:
    assert db.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    for table in ('tabCompany','tabSales Invoice','tabPurchase Invoice','tabPayment Entry','tabGL Entry','tabSalary Slip'):
        summary[table] = db.execute('SELECT COUNT(*) FROM "' + table + '"').fetchone()[0]
files = []
for relative in ('public/files','private/files'):
    for file in sorted((source / relative).rglob('*')) if (source / relative).exists() else []:
        if file.is_file():
            restored = target / file.relative_to(source)
            assert restored.is_file()
            assert hashlib.file_digest(file.open('rb'), 'sha256').hexdigest() == hashlib.file_digest(restored.open('rb'), 'sha256').hexdigest()
            files.append(str(file.relative_to(source)))
result = {'passed': True, 'archive': str(archive_path), 'restored_site': site_name,
          'integrity': 'ok', 'scheduler_paused': True, 'counts': summary, 'verified_attachments': files}
(root / 'restore-full-test.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
