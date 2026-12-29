"""Additional fictional purchasing/sales, with standard stock and GL posting."""
from datetime import timedelta
from decimal import Decimal
from population_common import *
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry

try:
    assert state['stages'].get('names')
    company=frappe.get_doc('Company',COMPANY)
    warehouse=frappe.db.get_value('Item Default',{'parent':'ART-00001','company':COMPANY},'default_warehouse')
    assert warehouse
    selling='Venta al público NIO';buying='Compra mayorista NIO'
    group_customer='Clientes comerciales';group_supplier='Proveedores nacionales'
    territory=frappe.db.get_value('Territory',{'is_group':0},'name')
    customers=[state['renames'][f'Customer:DEMO MELISA Cliente {i+1:03d} — Comercio ficticio'] for i in range(200)]
    suppliers=[state['renames'][f'Supplier:DEMO MELISA Proveedor {i+1:03d} — Distribuidora ficticia'] for i in range(40)]
    for i in range(200,300):
        label=customer_label(i)
        customers.append(put(f'customer-{i}','Customer',{'customer_name':label,'customer_type':'Individual' if i%3==0 else 'Company','customer_group':group_customer,'territory':territory,'default_currency':'NIO','email_id':f'comercio{i+1}@clientes.example'},filters={'customer_name':label}))
    for i in range(40,60):
        label=supplier_label(i)
        suppliers.append(put(f'supplier-{i}','Supplier',{'supplier_name':label,'supplier_type':'Company','supplier_group':group_supplier,'country':'Nicaragua','default_currency':'NIO','email_id':f'compras{i+1}@proveedores.example'},filters={'supplier_name':label}))
    product_types=['Resma de papel carta','Marcador permanente azul','Carpeta tamaño oficio','Cinta adhesiva','Grapas estándar','Bolígrafo tinta negra','Cuaderno rayado','Sobre manila','Papel térmico','Etiqueta autoadhesiva','Bolsa reutilizable','Caja corrugada','Cuerda de embalaje','Película para empaque','Protector de documentos','Limpiador multiusos','Paño de microfibra','Guantes de limpieza','Dispensador de jabón','Cepillo de piso','Café molido especial','Galletas integrales','Azúcar granulada','Té de hierbas','Chocolate en polvo','Organizador de escritorio','Bandeja de archivo','Portafolio ejecutivo','Calculadora de escritorio','Perforadora de papel']
    root_group=frappe.db.get_value('Item Group',{'is_group':1},'name')
    group=put('item-group-additional','Item Group',{'item_group_name':'Suministros generales','parent_item_group':root_group},filters={'name':'Suministros generales'})
    items=[]
    for i in range(150):
        code=f'ART-{i+301:05d}';title=f'{product_types[i%30]} · Formato {i//30+1}'
        cost=round(18.75+(i%37)*8.5,2);price=round(cost*1.4,2)
        put(f'item-{i+300}','Item',{'item_code':code,'item_name':title,'description':f'{title}. Suministro para operaciones comerciales.','item_group':group,'stock_uom':'Unidad','is_stock_item':1,'item_defaults':[{'company':COMPANY,'default_warehouse':warehouse,'income_account':company.default_income_account,'expense_account':company.default_expense_account,'buying_cost_center':company.cost_center,'selling_cost_center':company.cost_center}]},filters={'name':code})
        for kind,plist,amount in [('sale',selling,price),('buy',buying,cost)]:
            put(f'price-{kind}-{i+300}','Item Price',{'item_code':code,'price_list':plist,'currency':'NIO','price_list_rate':amount,'uom':'Unidad'},filters={'item_code':code,'price_list':plist})
        items.append({'code':code,'cost':cost,'price':price})
    state['business_masters']={'customers':customers,'suppliers':suppliers,'new_items':[x['code'] for x in items],'warehouse':warehouse}
    checkpoint()

    def lines(i,qty,sale):
        return [{'item_code':items[(3*i+j)%150]['code'],'qty':qty,'rate':items[(3*i+j)%150]['price' if sale else 'cost'],'warehouse':warehouse,'cost_center':company.cost_center,'income_account':company.default_income_account,'expense_account':company.default_expense_account} for j in range(3)]

    def create(key,dt,values,submit=False):
        remarks=f'{values.pop("note","Operación comercial")} · Ref. {key.upper()}'
        return put(key,dt,{'company':COMPANY,**values,'remarks':remarks},submit,filters={'company':COMPANY,'remarks':remarks})

    for i in range(100):
        when=date(2026,1,1)+timedelta(days=i//10)
        create(f'abastecimiento-{i+1:04d}','Purchase Invoice',{'supplier':suppliers[i%60],'posting_date':str(when),'due_date':str(when+timedelta(days=30)),'set_posting_time':1,'currency':'NIO','conversion_rate':1,'buying_price_list':buying,'price_list_currency':'NIO','plc_conversion_rate':1,'disable_rounded_total':1,'update_stock':1,'items':lines(i,100,False),'note':'Abastecimiento de mercadería'},True)
    for i in range(200):
        when=date(2026,3,1)+timedelta(days=i)
        create(f'distribucion-{i+1:04d}','Sales Invoice',{'customer':customers[(i+50)%300],'posting_date':str(when),'due_date':str(when+timedelta(days=30)),'set_posting_time':1,'currency':'NIO','conversion_rate':1,'selling_price_list':selling,'price_list_currency':'NIO','plc_conversion_rate':1,'disable_rounded_total':1,'update_stock':1,'items':lines(i,1+i%4,True),'note':'Venta con entrega en bodega'},True)
    cash=frappe.db.get_value('Account',{'company':COMPANY,'account_type':'Cash','is_group':0},'name')
    for i in range(150):
        key=f'aplicacion-{i+1:04d}'
        if key in state['records']:continue
        source=state['records'][f'{"distribucion" if i<100 else "abastecimiento"}-{i+1 if i<100 else i-99:04d}']
        bill=frappe.get_doc(source['doctype'],source['name'])
        amount=Decimal(str(bill.outstanding_amount))
        if i%3==0:amount=(amount/2).quantize(Decimal('.01'))
        entry=get_payment_entry(bill.doctype,bill.name,party_amount=float(amount),bank_account=cash)
        entry.posting_date=bill.posting_date;entry.reference_date=bill.posting_date
        values=entry.as_dict()
        for field in ('doctype','name','__islocal','docstatus'):values.pop(field,None)
        create(key,'Payment Entry',values,True)
    for i in range(150):
        when=date(2026,4,1)+timedelta(days=i)
        create(f'oferta-{i+1:04d}','Quotation',{'quotation_to':'Customer','party_name':customers[(i+150)%300],'transaction_date':str(when),'valid_till':str(when+timedelta(days=30)),'order_type':'Sales','currency':'NIO','selling_price_list':selling,'items':lines(i,3,True),'note':'Propuesta de suministro'},i%3==0)
    for i in range(100):
        when=date(2026,9,1)+timedelta(days=i//3)
        create(f'pedido-compra-{i+1:04d}','Purchase Order',{'supplier':suppliers[i%60],'transaction_date':str(when),'schedule_date':str(when+timedelta(days=10)),'currency':'NIO','buying_price_list':buying,'items':[{**x,'schedule_date':str(when+timedelta(days=10))} for x in lines(i,12,False)],'note':'Pedido de reposición programada'})
        create(f'pedido-venta-{i+1:04d}','Sales Order',{'customer':customers[(i+100)%300],'transaction_date':str(when),'delivery_date':str(when+timedelta(days=7)),'order_type':'Sales','currency':'NIO','selling_price_list':selling,'items':[{**x,'delivery_date':str(when+timedelta(days=7))} for x in lines(i,5,True)],'note':'Pedido de distribución comercial'})
    for i in range(100):
        when=date(2026,11,1)+timedelta(days=i%28)
        common={'posting_date':str(when),'due_date':str(when+timedelta(days=30)),'set_posting_time':1,'currency':'NIO','conversion_rate':1,'disable_rounded_total':1,'update_stock':0}
        create(f'factura-pendiente-{i+1:04d}','Sales Invoice',{**common,'customer':customers[i%300],'selling_price_list':selling,'items':lines(i,2,True),'note':'Factura en preparación'})
        create(f'compra-pendiente-{i+1:04d}','Purchase Invoice',{**common,'supplier':suppliers[i%60],'buying_price_list':buying,'items':lines(i,10,False),'note':'Compra pendiente de revisión'})
    finish('business')
except Exception:
    fail('business')
    raise
