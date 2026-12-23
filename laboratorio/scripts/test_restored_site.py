"""Verify an independent restored Frappe site and HTTP authentication."""
import json
import os
import subprocess
import time
from pathlib import Path
import frappe
import requests

root = Path('/workspace/development')
bench = root / 'frappe-bench'
result = json.loads((root / 'restore-full-test.json').read_text())
site = result['restored_site']
assert site.startswith('melissa-restore-') and site.endswith('.localhost')
for folder in ('logs','locks','public/files','private/files','private/backups'):
    (bench / 'sites' / site / folder).mkdir(parents=True, exist_ok=True, mode=0o700)
os.chdir(bench)
frappe.init(site=site, sites_path=str(bench / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
marker = 'PRUEBA MELISA RESTAURACION ' + site
try:
    database = next(row[2] for row in frappe.db.sql('PRAGMA database_list') if row[1] == 'main')
    assert str(Path(database).resolve()).startswith(str(bench / 'sites' / site) + '/')
    assert frappe.get_doc('Company','MELISA Desarrollo').default_currency == 'NIO'
    existing = frappe.db.get_value('ToDo',{'description':marker},'name')
    doc = frappe.get_doc('ToDo',existing) if existing else frappe.get_doc({'doctype':'ToDo', 'description':marker}).insert()
    frappe.db.commit()
    # A dedicated, unpublished server fixes _site to the restored site.
    # The normal server fixes _site to the source site even with another Host.
    server = subprocess.Popen(['bench','--site',site,'serve','--port','8002','--noreload'],
                              cwd=bench, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for attempt in range(60):
            assert server.poll() is None, 'Restored test server exited'
            try:
                response = requests.get('http://127.0.0.1:8002/api/method/ping',headers={'Host':site},timeout=2)
                if response.status_code == 200:
                    break
            except requests.RequestException:
                pass
            time.sleep(1)
        else:
            raise AssertionError('Restored test server did not become ready')
        with requests.Session() as session:
            session.headers['Host'] = site
            password = Path('/run/lab-secrets/admin-password.txt').read_text().strip()
            response = session.post('http://127.0.0.1:8002/api/method/login',
                data={'usr':'Administrator','pwd':password}, timeout=30)
            response.raise_for_status()
            response = session.get('http://127.0.0.1:8002/api/resource/ToDo/' + doc.name, timeout=30)
            response.raise_for_status()
            assert response.json()['data']['description'] == marker
            attachments = frappe.get_all('File',filters={'file_name':['like','PRUEBA-MELISA-RESTORE%']},fields=['file_url'])
            for attachment in attachments:
                response = session.get('http://127.0.0.1:8002' + attachment.file_url,timeout=30)
                response.raise_for_status()
                assert response.content.startswith(b'PRUEBA MELISA RESTAURACION')
            result['attachments_read_over_http'] = len(attachments)
    finally:
        server.terminate()
        try:
            server.wait(timeout=15)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait(timeout=5)
    result['framework_opened_restored_db'] = True
    result['restored_site_http_login'] = True
    result['restored_site_http_document'] = True
finally:
    frappe.destroy()
frappe.init(site='melissa-sqlite.localhost', sites_path=str(bench / 'sites'))
frappe.connect()
try:
    assert not frappe.db.exists('ToDo', {'description':marker})
    result['source_site_not_modified_by_restore'] = True
finally:
    frappe.destroy()
(root / 'restore-full-test.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
