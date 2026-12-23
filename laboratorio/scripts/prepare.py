import json
import os
import shutil
from pathlib import Path

root = Path('/workspace/development/frappe-bench')
for folder in ('sites', 'logs', 'config', 'config/pids'):
    (root / folder).mkdir(parents=True, exist_ok=True)
config = {
    'redis_cache': 'redis://redis-cache:6379',
    'redis_queue': 'redis://redis-queue:6379', 'redis_socketio': 'redis://redis-queue:6379',
    'socketio_port': 9001, 'webserver_port': 8001, 'developer_mode': 0,
    'default_site': 'melissa-sqlite.localhost',
    'chromium_path': '/usr/lib/chromium/chromium-headless-shell',
}
(root / 'sites/common_site_config.json').write_text(json.dumps(config, indent=2))
(root / 'sites/apps.txt').write_text('frappe\nerpnext\nhrms\n')
(root / 'sites/currentsite.txt').write_text('melissa-sqlite.localhost\n')
assets = root / 'sites/assets'
if not assets.exists():
    shutil.copytree('/reference/assets', assets, symlinks=True)
os.chmod(root / 'sites/common_site_config.json', 0o600)
print('Bench de laboratorio preparado; aplicaciones, entorno y runtime originales montados de solo lectura.')
