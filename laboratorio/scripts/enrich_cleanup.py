"""Finish cosmetic labels and denormalized titles, keeping the audit history."""
from population_common import *
import importlib
meta_module=importlib.import_module('frappe.model.meta')
original_get_meta=meta_module.get_meta
original_public_meta=frappe.get_meta
schema={}
def stable_meta(doctype,cached=True):
    if cached and isinstance(doctype,str) and doctype in schema:return schema[doctype]
    value=original_get_meta(doctype,cached=cached)
    if isinstance(doctype,str):schema[doctype]=value
    return value
meta_module.get_meta=frappe.get_meta=stable_meta

try:
    for dt,old,new,values in [
      ('Customer','PRUEBA-MELISA Cliente','Comercial El Estero',{'customer_name':'Comercial El Estero'}),
      ('Supplier','PRUEBA-MELISA Proveedor','Suministros Las Palmeras',{'supplier_name':'Suministros Las Palmeras'}),
      ('Item','PRUEBA-MELISA-001','ART-00000',{'item_name':'Arroz blanco 1 kg','description':'Arroz blanco empacado de un kilogramo.'}),
      ('Salary Component','PRUEBA-MELISA Salario base','Salario base administrativo',{'salary_component':'Salario base administrativo'}),
      ('Salary Structure','PRUEBA-MELISA Mensual','Planilla administrativa',None),
    ]:
        if frappe.db.exists(dt,old) or f'{dt}:{old}' in state['renames']:
            rename(dt,old,new,values)
    old_contacts=frappe.get_all('Contact',or_filters=[['name','like','%DEMO%'],['name','like','%PRUEBA-MELISA%']],pluck='name',order_by='name',limit_page_length=0)
    for i,old in enumerate(old_contacts):
        links=frappe.get_all('Dynamic Link',filters={'parenttype':'Contact','parent':old},fields=['link_doctype','link_name'])
        party=next((r.link_name for r in links if r.link_doctype in ('Customer','Supplier')),None)
        assert party,old
        label=person(800+i);first,last=label.split(' ',1)
        rename('Contact',old,f'{label}-{party}',{'first_name':first,'last_name':last,'full_name':label,'company_name':party})
    # Refresh ordinary display fields following the framework's linked-name updates.
    for dt,link,master,source,target in [
      ('Sales Invoice','customer','Customer','customer_name','customer_name'),
      ('Purchase Invoice','supplier','Supplier','supplier_name','supplier_name'),
      ('Salary Slip','employee','Employee','employee_name','employee_name'),
      ('Sales Invoice Item','item_code','Item','item_name','item_name'),
      ('Purchase Invoice Item','item_code','Item','item_name','item_name'),
    ]:
        for row in frappe.get_all(dt,fields=['name',link,target],limit_page_length=0):
            value=frappe.db.get_value(master,row[link],source)
            if value and row[target]!=value:
                frappe.db.set_value(dt,row.name,target,value,update_modified=False)
    for row in frappe.get_all('Payment Entry',filters={'company':COMPANY},fields=['name','party_type','party','party_name']):
        if row.party_type in ('Customer','Supplier'):
            value=frappe.db.get_value(row.party_type,row.party,f'{row.party_type.lower()}_name')
            if value and row.party_name!=value:frappe.db.set_value('Payment Entry',row.name,'party_name',value,update_modified=False)
    frappe.db.commit()
    meta_module.get_meta=original_get_meta
    frappe.get_meta=original_public_meta
    frappe.clear_cache()
    finish('cleanup')
except Exception:
    meta_module.get_meta=original_get_meta
    frappe.get_meta=original_public_meta
    fail('cleanup')
    raise
