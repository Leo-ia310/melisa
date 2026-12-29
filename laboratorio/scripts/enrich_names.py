"""Replace visible fixture labels using standard renames; preserve accounting."""
from population_common import *
if state['stages'].get('names'):
    print('Los nombres naturales ya están aplicados; no se repite el lote.')
    frappe.destroy()
    raise SystemExit(0)

# Names change; DocType schemas do not. Keep only schema metadata across the
# framework's full cache invalidations during this exclusive maintenance batch.
# All document/value caches are still invalidated normally on every rename.
import importlib
meta_module=importlib.import_module('frappe.model.meta')
original_get_meta=meta_module.get_meta
original_public_get_meta=frappe.get_meta
schema_cache={}
def stable_get_meta(doctype,cached=True):
    if cached and isinstance(doctype,str) and doctype in schema_cache:
        return schema_cache[doctype]
    result=original_get_meta(doctype,cached=cached)
    if isinstance(doctype,str):schema_cache[doctype]=result
    return result
meta_module.get_meta=stable_get_meta
frappe.get_meta=stable_get_meta


def fingerprint():
    result={}
    for dt,fields in [('GL Entry',['debit','credit']),('Stock Ledger Entry',['actual_qty','stock_value_difference']),('Sales Invoice',['grand_total','outstanding_amount']),('Purchase Invoice',['grand_total','outstanding_amount']),('Payment Entry',['paid_amount','received_amount'])]:
        result[dt]=frappe.db.sql(f'SELECT COUNT(*),'+','.join(f'COALESCE(SUM(`{f}`),0)' for f in fields)+f' FROM `tab{dt}` WHERE company=%s',(COMPANY,))[0]
    return result


def descriptions(doctype,filter_field,name,field,value):
    if not frappe.get_meta(doctype).has_field(field):
        return
    for doc in frappe.get_all(doctype,filters={filter_field:name},pluck='name',limit_page_length=0):
        frappe.db.set_value(doctype,doc,field,value,update_modified=False)


try:
    if 'rename_fingerprint' not in state:
        state['rename_fingerprint']=fingerprint()
        checkpoint()
    for i in range(200):
        old=f'DEMO MELISA Cliente {i+1:03d} — Comercio ficticio'
        label=customer_label(i)
        new=rename('Customer',old,label,{'customer_name':label})
        for dt in ['Sales Invoice','Sales Order','Delivery Note']:
            descriptions(dt,'customer',new,'customer_name',label)
        descriptions('Quotation','party_name',new,'customer_name',label)
        descriptions('Payment Entry','party',new,'party_name',label)
        frappe.db.commit()
    for i in range(40):
        old=f'DEMO MELISA Proveedor {i+1:03d} — Distribuidora ficticia'
        label=supplier_label(i)
        new=rename('Supplier',old,label,{'supplier_name':label})
        for dt in ['Purchase Invoice','Purchase Order','Purchase Receipt','Supplier Quotation']:
            descriptions(dt,'supplier',new,'supplier_name',label)
        descriptions('Payment Entry','party',new,'party_name',label)
        frappe.db.commit()
    packs=['250 g','500 g','1 kg','2 kg','Presentación familiar','Caja de 12 unidades']
    for i in range(300):
        old=f'DEMO-MELISA-{i+1:04d}'
        new=f'ART-{i+1:05d}'
        current=state['renames'].get(f'Item:{old}',old)
        title=frappe.db.get_value('Item',current,'item_name').split(' presentación ')[0]
        title=f'{title} {packs[i%6]}'
        # Size and category distinguish duplicate generic product names.
        title=f'{title} · Línea {i//30+1}'
        new=rename('Item',old,new,{'item_name':title,'description':title})
        for dt in ['Sales Invoice Item','Purchase Invoice Item','Quotation Item','Purchase Order Item','Item Price']:
            descriptions(dt,'item_code',new,'item_name',title)
        frappe.db.commit()
    renames=[('Customer Group','Clientes de demostración','Clientes comerciales',{'customer_group_name':'Clientes comerciales'}),
      ('Supplier Group','Proveedores de demostración','Proveedores nacionales',{'supplier_group_name':'Proveedores nacionales'}),
      ('Price List','Venta demostración NIO','Venta al público NIO',{'price_list_name':'Venta al público NIO'}),
      ('Price List','Compra demostración NIO','Compra mayorista NIO',{'price_list_name':'Compra mayorista NIO'}),
      ('Mode of Payment','Efectivo DEMO','Efectivo',{'mode_of_payment':'Efectivo'}),
      ('POS Profile','MELISA Caja DEMO','Caja principal',None),
      ('Account','Banco de demostración - MLD','Banco Horizonte - MLD',{'account_name':'Banco Horizonte'})]
    for cat in ['Abarrotes','Bebidas','Limpieza','Papelería','Ferretería','Hogar','Cuidado personal','Accesorios','Empaques','Alimentos']:
        renames.append(('Item Group',f'DEMO {cat}',f'{cat} comerciales',{'item_group_name':f'{cat} comerciales'}))
    for dt,old,new,fields in renames:
        # Do not merge with an unrelated pre-existing master.
        if frappe.db.exists(dt,old) or f'{dt}:{old}' in state['renames']:
            rename(dt,old,new,fields)
    original=json.loads((ROOT/'demo-dataset.json').read_text())
    for key,record in original['documents'].items():
        dt=record['doctype']
        if frappe.get_meta(dt).has_field('remarks'):
            text='Abastecimiento de mercadería' if 'compra' in key else 'Operación comercial'
            if key.startswith('pago-'):text='Aplicación de pago según documento de referencia'
            if key.startswith('cotizacion-'):text='Propuesta comercial con vigencia de 30 días'
            frappe.db.set_value(dt,record['name'],'remarks',text,update_modified=False)
    frappe.db.commit()
    before=state['rename_fingerprint']
    after=fingerprint()
    for dt,values in before.items():
        assert len(values)==len(after[dt])
        assert all(abs(float(x)-float(y))<.005 for x,y in zip(values,after[dt])), (dt,values,after[dt])
    state['rename_financial_invariants_preserved']=True
    meta_module.get_meta=original_get_meta
    frappe.get_meta=original_public_get_meta
    frappe.clear_cache()
    finish('names')
except Exception:
    meta_module.get_meta=original_get_meta
    frappe.get_meta=original_public_get_meta
    fail('names')
    raise
