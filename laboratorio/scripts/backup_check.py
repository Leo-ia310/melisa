"""Verify a SQLite online backup without modifying the source database."""
import json
import sqlite3
from datetime import datetime
from pathlib import Path

root = Path('/workspace/development')
site = root / 'frappe-bench/sites/melissa-sqlite.localhost'
config = json.loads((site / 'site_config.json').read_text())
assert config['db_type'] == 'sqlite'
source = site / 'db' / (config['db_name'] + '.db')
assert source.is_file()
backup_dir = root / 'lab-backups'
backup_dir.mkdir(mode=0o700, exist_ok=True)
target = backup_dir / ('sqlite-' + datetime.now().strftime('%Y%m%d-%H%M%S-%f') + '.db')
with sqlite3.connect(source.as_uri() + '?mode=ro', uri=True) as src:
    with sqlite3.connect(target) as dst:
        src.backup(dst)
target.chmod(0o600)
with sqlite3.connect(target) as restored:
    integrity = restored.execute('PRAGMA integrity_check').fetchall()
    assert integrity == [('ok',)], integrity
    tables = ['tabCompany', 'tabSales Invoice', 'tabPurchase Invoice', 'tabSalary Slip']
    counts = {table: restored.execute('SELECT COUNT(*) FROM "' + table + '"').fetchone()[0]
              for table in tables}
result = {'backup_method': 'sqlite3.Connection.backup', 'source': str(source),
          'backup': str(target), 'integrity_check': integrity, 'restored_counts': counts,
          'scope': 'Database reopened independently; full Frappe site restoration not tested.'}
(root / 'backup-test.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
