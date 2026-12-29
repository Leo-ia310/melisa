"""Shared, resumable fixtures for the authorized fictional Desktop company."""
import json
import os
import traceback
from pathlib import Path
from datetime import date
import frappe

ROOT=Path('/workspace/development')
os.chdir(ROOT/'frappe-bench')
frappe.init(site='melissa-sqlite.localhost',sites_path='sites')
frappe.connect()
frappe.set_user('Administrator')
assert frappe.conf.db_type=='sqlite'
COMPANY='MELISA Desarrollo'
assert frappe.db.exists('Company',COMPANY)
PATH=ROOT/'enriched-dataset.json'
state=json.loads(PATH.read_text()) if PATH.exists() else {'fictional':True,'company':COMPANY,'records':{},'renames':{},'stages':{}}

FIRST=['Valeria','Gabriel','Camila','Andrés','Lucía','Mateo','Sofía','Diego','Mariana','Sebastián','Isabella','Javier','Adriana','Fernando','Daniela','Ricardo','Elena','Esteban','Natalia','Emilio']
LAST=['Montenegro','Salvatierra','Castañeda','Montalván','Altamirano','Bermúdez','Solórzano','Espinoza','Madrigal','Villalobos','Mendieta','Palacios','Figueroa','Cabrera','Zelaya','Carranza','Urbina','Pineda','Lacayo','Treminio']
PLACES=['Los Cedros','Monte Claro','Las Brisas','El Robledal','La Arboleda','Vista Alegre','El Manantial','Las Lomas','El Naranjal','Santa Aurora','Los Almendros','La Colina','El Encanto','Los Pinos','El Portal','El Laurel','La Esperanza','Valle Verde','La Pradera','Los Olivos']


def person(i):
    return f'{FIRST[i%20]} {LAST[(i//20+i)%20]} {LAST[(i//7+i+9)%20]}'


def customer_label(i):
    if i%3==0:
        return person(i)
    types=['Comercial','Mercadito','Distribuidora','Variedades','Abastecedora','Mini Súper','Tienda','Comisariato','Bazar','Almacén','Comercializadora','Despensa','Surtidora','Punto Comercial','Centro Comercial']
    return f'{types[(i//20)%len(types)]} {PLACES[i%20]}'


def supplier_label(i):
    types=['Suministros','Distribuciones','Importadora','Mayorista','Abastecimientos']
    return f'{types[(i//20)%5]} {PLACES[(i+4)%20]}'


def checkpoint():
    tmp=PATH.with_suffix('.next.json')
    tmp.write_text(json.dumps(state,ensure_ascii=False,indent=2,default=str))
    tmp.replace(PATH)


def transact():
    frappe.db.commit()
    frappe.db._conn.commit()
    frappe.db.sql('BEGIN IMMEDIATE')


def put(key,doctype,values,submit=False,filters=None):
    prior=state['records'].get(key)
    if prior:
        assert prior['doctype']==doctype and frappe.db.exists(doctype,prior['name'])
        return prior['name']
    transact()
    name=frappe.db.get_value(doctype,filters,'name') if filters else None
    if not name:
        doc=frappe.get_doc({'doctype':doctype,**values}).insert()
        if submit:
            doc.submit()
        name=doc.name
    frappe.db.commit()
    state['records'][key]={'doctype':doctype,'name':name,'submitted':submit}
    checkpoint()
    if len(state['records'])%25==0:
        print(json.dumps({'records_added':len(state['records']),'last':key},ensure_ascii=False),flush=True)
    return name


def rename(doctype,old,new,fields=None):
    key=f'{doctype}:{old}'
    if key in state['renames']:
        return state['renames'][key]
    transact()
    if old!=new and frappe.db.exists(doctype,old):
        assert not frappe.db.exists(doctype,new), f'Colisión de nombres: {doctype} {new}'
        profiler=None
        if os.environ.get('MELISA_PROFILE_RENAME'):
            import cProfile
            profiler=cProfile.Profile()
            profiler.enable()
        new=frappe.rename_doc(doctype,old,new,force=True,merge=False,show_alert=False,rebuild_search=False)
        if profiler:
            profiler.disable()
            import pstats
            with (ROOT/'rename-profile.txt').open('w') as output:
                pstats.Stats(profiler,stream=output).sort_stats('cumtime').print_stats(24)
    assert frappe.db.exists(doctype,new), (doctype,old,new)
    if fields:
        frappe.db.set_value(doctype,new,fields,update_modified=False)
    frappe.db.commit()
    state['renames'][key]=new
    checkpoint()
    if os.environ.get('MELISA_PROFILE_RENAME') and 'profiler' in locals() and profiler:
        print('Perfil de un renombrado guardado.',flush=True)
        frappe.destroy()
        raise SystemExit(0)
    if len(state['renames'])%25==0:
        print(json.dumps({'renamed':len(state['renames']),'type':doctype},ensure_ascii=False),flush=True)
    return new


def finish(stage):
    frappe.db.commit()
    state['stages'][stage]=True
    checkpoint()
    print(json.dumps({'stage':stage,'completed':True,'records_added':len(state['records']),'renamed':len(state['renames'])},ensure_ascii=False),flush=True)
    frappe.destroy()


def fail(stage):
    frappe.db.rollback()
    with (ROOT/'enriched-dataset-traces.log').open('a') as stream:
        stream.write('\n'+stage+'\n'+traceback.format_exc())
    checkpoint()
    frappe.destroy()
