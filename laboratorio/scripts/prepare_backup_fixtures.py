import os
from pathlib import Path
import frappe
bench = Path('/workspace/development/frappe-bench')
os.chdir(bench)
frappe.init(site='melissa-sqlite.localhost',sites_path=str(bench/'sites'))
frappe.connect()
frappe.set_user('Administrator')
try:
    assert frappe.db.exists('Company','MELISA Desarrollo')
    for private in (0,1):
        name = f'PRUEBA-MELISA-RESTORE-{private}.txt'
        if not frappe.db.exists('File',{'file_name':name,'attached_to_doctype':'Company','attached_to_name':'MELISA Desarrollo'}):
            frappe.get_doc({'doctype':'File','file_name':name,'is_private':private,
                'attached_to_doctype':'Company','attached_to_name':'MELISA Desarrollo',
                'content':f'PRUEBA MELISA RESTAURACION {private}. Datos ficticios, sin validez fiscal.'}).insert()
    frappe.db.commit()
    print('Dos adjuntos ficticios de respaldo preparados en MELISA Desarrollo.')
finally:
    frappe.destroy()
