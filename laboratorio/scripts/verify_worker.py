import json
import os
import time
import uuid
from pathlib import Path

import frappe

bench = Path('/workspace/development/frappe-bench')
os.chdir(bench)
frappe.init(site='melissa-sqlite.localhost', sites_path=str(bench / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
try:
    job = frappe.enqueue('frappe.utils.now', queue='short', timeout=60,
                         job_id='melisa-check-' + uuid.uuid4().hex)
    status = None
    for _ in range(45):
        status = job.get_status(refresh=True)
        status = getattr(status, 'value', status)
        if status in ('finished', 'failed', 'stopped', 'canceled'):
            break
        time.sleep(1)
    result = {'test': 'Ejecucion real de worker', 'passed': status == 'finished', 'status': status}
    (bench.parent / 'worker-test.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))
    if not result['passed']:
        raise RuntimeError('El worker no completo la tarea de prueba')
finally:
    frappe.db.rollback()
    frappe.destroy()
