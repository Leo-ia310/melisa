"""Prepare a private Linux code snapshot; reference mounts remain read-only.

Run --refresh after changing repository code, with app services stopped.
The default startup path only initializes a missing snapshot.
"""
import json
import shutil
import sys
import time
from pathlib import Path

source = Path('/opt/melisa-source')
target = Path('/workspace/development/melisa-code/erpnext')
receipt = target.parent / 'stage.json'
if receipt.exists() and '--refresh' not in sys.argv:
    print('Código local Linux preparado.')
    raise SystemExit(0)
started = time.monotonic()
assert (source / 'hooks.py').exists()
assert Path('/reference/erpnext-dist/js').is_dir()
target.mkdir(parents=True, exist_ok=True)
shutil.copytree(source, target, dirs_exist_ok=True,
                ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'node_modules', '.git', 'dist'))
# Existing reference builds match base ERPNext v16.64.0. Custom pages and
# formularios.js are served separately, without changing bundled source.
shutil.copytree('/reference/erpnext-dist', target / 'public/dist', dirs_exist_ok=True)
result = {'prepared': True, 'seconds': round(time.monotonic()-started, 2),
          'source': 'repository read-only', 'compiled_assets': 'reference v16.64.0 read-only',
          'target': str(target), 'refresh': '--refresh' in sys.argv}
receipt.write_text(json.dumps(result, indent=2))
print(json.dumps(result))
