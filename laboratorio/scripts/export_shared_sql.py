"""Export only explicitly selected fictional business tables, never authentication."""
import json
import sqlite3
from pathlib import Path
import frappe
frappe.init(site='melissa-sqlite.localhost',sites_path='sites')
frappe.connect()
assert frappe.conf.db_type=='sqlite'
types=['Customer','Supplier','Item','Item Group','Customer Group','Supplier Group','Price List','Item Price','UOM','Company','Account','Warehouse','Sales Invoice','Purchase Invoice','Payment Entry','Quotation','Sales Order','Purchase Order','Journal Entry','Stock Entry','Purchase Receipt','Delivery Note','Employee','Department','Designation','Branch','Salary Component','Salary Structure','Salary Structure Assignment','Salary Slip','Payroll Entry','Attendance','Leave Type','Leave Allocation','Leave Application','Expense Claim','Expense Claim Type','Holiday List','Holiday List Assignment','Bank','Bank Account','Asset','Asset Category','Location','POS Profile','POS Opening Entry']
tables=set()
for dt in types:
    meta=frappe.get_meta(dt)
    assert not meta.issingle
    tables.add('tab'+dt)
    for field in meta.fields:
        if field.fieldtype in ('Table','Table MultiSelect'):tables.add('tab'+field.options)
private_columns={table:{f.fieldname for f in frappe.get_meta(table[3:]).fields if f.fieldtype=='Password' or any(word in f.fieldname.lower() for word in ('password','secret','token','api_key'))} for table in tables}
root=Path('/workspace/development')
config=json.loads(Path('sites/melissa-sqlite.localhost/site_config.json').read_text())
db=Path('sites/melissa-sqlite.localhost/db')/(config['db_name']+'.db')
target=root/'melisa-datos-ficticios.sql'
with sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True) as conn:
    conn.execute('BEGIN')
    with target.open('w',encoding='utf-8') as out:
        out.write('-- Datos ficticios MELISA Desarrollo. SQLite, tablas de negocio seleccionadas.\n-- Referencia de datos; NO ejecutar sobre un sitio existente: puede sobrescribir su estructura.\n-- Sin usuarios, sesiones, configuracion de sitio ni credenciales. No es un respaldo completo.\nBEGIN TRANSACTION;\n')
        for table in sorted(tables):
            schema=conn.execute('SELECT sql FROM sqlite_master WHERE type=\'table\' AND name=?',(table,)).fetchone()
            if not schema:continue
            out.write(schema[0]+';\n')
            columns=[r[1] for r in conn.execute('PRAGMA table_info("'+table.replace('"','""')+'")')]
            quoted='"'+table.replace('"','""')+'"'
            for row in conn.execute('SELECT * FROM '+quoted):
                values=[]
                for column,value in zip(columns,row):
                    if column in private_columns[table]:value=None
                    values.append('NULL' if value is None else "X'"+value.hex()+"'" if isinstance(value,bytes) else str(value) if isinstance(value,(int,float)) else "'"+str(value).replace("'","''")+"'")
                out.write('INSERT INTO '+quoted+' VALUES('+','.join(values)+');\n')
        out.write('COMMIT;\n')
print(json.dumps({'tables':len(tables),'bytes':target.stat().st_size,'file':target.name}))
frappe.destroy()
