"""Build the complete operator manual and its searchable metadata reference.

Uses only the saved inventory and local documentation. It never connects to the
ERP, runs transactions, reads credentials or changes application configuration.
"""
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import json
import re
import shutil

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether, CondPageBreak
from reportlab.platypus.tableofcontents import TableOfContents
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'output' / 'pdf'
TMP = ROOT / 'tmp' / 'pdfs' / 'manual-completo'
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)
inventory = json.loads((HERE / 'INVENTARIO-FUNCIONES.json').read_text(encoding='utf-8-sig'))
main = sorted([x for x in inventory['doctypes'] if x['registered'] and not x.get('istable')], key=lambda x:(x['app'], x.get('module') or '', x['name']))
children = sorted([x for x in inventory['doctypes'] if x['registered'] and x.get('istable')], key=lambda x:(x['app'], x.get('module') or '', x['name']))
reports = sorted([x for x in inventory['reports'] if x['registered']], key=lambda x:(x.get('module') or '', x['name']))
workspaces = [x for x in inventory['workspaces'] if x['registered']]
pages = [x for x in inventory['pages'] if x['registered']]
assert (len(main),len(children),len(reports),len(workspaces),len(pages)) == (599,430,228,33,25)

ES = {
'Account':'Cuenta contable','Accounting Period':'Período contable','Accounts Settings':'Configuración contable','Address':'Dirección','Appraisal':'Evaluación del desempeño','Asset':'Activo fijo','Asset Category':'Categoría de activo','Asset Maintenance':'Mantenimiento de activo','Asset Movement':'Movimiento de activo','Asset Repair':'Reparación de activo','Attendance':'Asistencia','Attendance Request':'Solicitud de asistencia','Auto Repeat':'Repetición automática','Bank':'Banco','Bank Account':'Cuenta bancaria','Bank Reconciliation Tool':'Conciliación bancaria','Bank Statement Import':'Importación de estado bancario','Bank Transaction':'Transacción bancaria','Batch':'Lote','BOM':'Lista de materiales','Budget':'Presupuesto','Campaign':'Campaña','Company':'Empresa','Contact':'Contacto','Contract':'Contrato','Cost Center':'Centro de costo','Country':'País','Currency':'Moneda','Currency Exchange':'Tipo de cambio','Customer':'Cliente','Customer Group':'Grupo de clientes','Delivery Note':'Nota de entrega','Delivery Trip':'Recorrido de entrega','Department':'Departamento','Designation':'Puesto de trabajo','Employee':'Empleado','Employee Advance':'Anticipo de empleado','Employee Checkin':'Marcación de empleado','Employee Onboarding':'Incorporación de empleado','Employee Separation':'Salida de empleado','Event':'Evento','Expense Claim':'Rendición de gastos','File':'Archivo adjunto','Fiscal Year':'Ejercicio fiscal','GL Entry':'Movimiento de mayor','Holiday List':'Calendario de feriados','Issue':'Incidencia de soporte','Item':'Artículo','Item Attribute':'Atributo de artículo','Item Group':'Grupo de artículos','Item Price':'Precio de artículo','Job Applicant':'Candidato','Job Card':'Ficha de operación','Job Offer':'Oferta de empleo','Job Opening':'Vacante','Journal Entry':'Asiento contable','Landed Cost Voucher':'Comprobante de costos adicionales','Lead':'Interesado comercial','Leave Allocation':'Asignación de permisos','Leave Application':'Solicitud de permiso','Leave Type':'Tipo de permiso','Letter Head':'Membrete','Maintenance Schedule':'Programa de mantenimiento','Maintenance Visit':'Visita de mantenimiento','Material Request':'Solicitud de materiales','Mode of Payment':'Medio de pago','Non Conformance':'No conformidad','Note':'Nota','Notification':'Notificación','Opportunity':'Oportunidad','Payment Entry':'Registro de cobro o pago','Payment Ledger Entry':'Movimiento del libro de pagos','Payment Reconciliation':'Asignación y conciliación de pagos','Payment Request':'Solicitud de pago','Payment Term':'Condición de pago','Payment Terms Template':'Plantilla de condiciones de pago','Payroll Entry':'Proceso de nómina','Payroll Period':'Período de nómina','Pick List':'Lista de preparación','POS Closing Entry':'Cierre de punto de venta','POS Invoice':'Factura de punto de venta','POS Opening Entry':'Apertura de punto de venta','POS Profile':'Perfil de punto de venta','Price List':'Lista de precios','Pricing Rule':'Regla de precios','Print Format':'Formato de impresión','Print Settings':'Configuración de impresión','Product Bundle':'Paquete de productos','Production Plan':'Plan de producción','Project':'Proyecto','Project Template':'Plantilla de proyecto','Purchase Invoice':'Factura de compra','Purchase Order':'Pedido de compra','Purchase Receipt':'Recepción de compra','Quality Action':'Acción de calidad','Quality Inspection':'Inspección de calidad','Quotation':'Cotización','Request for Quotation':'Solicitud de cotización','Role':'Rol de acceso','Salary Component':'Concepto salarial','Salary Slip':'Recibo de salario','Salary Structure':'Estructura salarial','Salary Structure Assignment':'Asignación de estructura salarial','Sales Invoice':'Factura de venta','Sales Order':'Pedido de venta','Serial No':'Número de serie','Shift Assignment':'Asignación de turno','Shift Type':'Tipo de turno','Stock Entry':'Movimiento de inventario','Stock Ledger Entry':'Movimiento del libro de inventario','Stock Reconciliation':'Conciliación de inventario','Stock Reservation Entry':'Reserva de existencias','Stock Settings':'Configuración de inventario','Subcontracting Order':'Orden de subcontratación','Subcontracting Receipt':'Recepción de subcontratación','Subscription':'Suscripción','Supplier':'Proveedor','Supplier Quotation':'Cotización de proveedor','System Settings':'Configuración del sistema','Task':'Tarea','Territory':'Territorio','Timesheet':'Registro de horas','ToDo':'Pendiente asignado','Training Event':'Evento de formación','Travel Request':'Solicitud de viaje','UOM':'Unidad de medida','User':'Usuario','Warehouse':'Almacén','Warranty Claim':'Reclamación de garantía','Web Form':'Formulario web','Web Page':'Página web','Website Settings':'Configuración del sitio web','Workflow':'Flujo de aprobación','Work Order':'Orden de fabricación','Workstation':'Puesto o recurso de producción',
}

MODULES = {'Accounts':'Contabilidad y pagos','Assets':'Activos','Buying':'Compras','Selling':'Ventas','Stock':'Inventario','Setup':'Configuración de empresa','CRM':'CRM','HR':'Recursos humanos','Payroll':'Nómina','Manufacturing':'Fabricación','Subcontracting':'Subcontratación','Projects':'Proyectos','Quality Management':'Calidad','Support':'Soporte','Maintenance':'Mantenimiento','Core':'Núcleo y administración','Desk':'Escritorio y organización','Printing':'Impresión','Custom':'Personalización','Email':'Correo','Integrations':'Integraciones','Workflow':'Aprobaciones','Website':'Sitio web','Automation':'Automatización','Flow':'Herramientas Flow','Studio':'Herramientas de construcción','Geo':'Datos geográficos y moneda','Contacts':'Contactos','Regional':'Herramientas regionales','Telephony':'Telefonía','Bulk Transaction':'Procesamiento masivo','Communication':'Comunicación','ERPNext Integrations':'Integraciones del ERP','Utilities':'Utilidades'}
CHAPTERS = {'Accounts':'20 a 22','Assets':'23','Buying':'17','Selling':'14 y 15','Stock':'18 y 19','Setup':'12 y 24','CRM':'13','HR':'24 a 28','Payroll':'29','Manufacturing':'30 y 31','Subcontracting':'31','Projects':'32','Quality Management':'33','Support':'33','Maintenance':'23','Core':'34 a 36 y 40','Desk':'35 y 39','Printing':'35','Custom':'36','Email':'37','Integrations':'37','Workflow':'34','Website':'38','Automation':'37','Flow':'37','Studio':'36','Geo':'12 y 21','Contacts':'12','Regional':'38','Telephony':'37','Bulk Transaction':'36','Communication':'37','ERPNext Integrations':'37','Utilities':'36'}
SPECIAL_WORDS = ('Repost ', 'Reposting', 'Revaluation', 'Ledger Merge', 'Ledger Health', 'Bisect ', 'Closing ', 'Process ', 'Unreconcile', 'Deletion', 'Rename Tool', 'Bulk ', 'Importer', 'Import ', 'Data Import', 'Data Export', 'System Console', 'Server Script', 'Client Script', 'Customize Form', 'Custom Field', 'Property Setter', 'DocType', 'Permission', 'OAuth', 'Token', 'Automation ', 'Flow ', 'Studio ', 'Webhook', 'Connected App', 'Queue', 'RQ ', 'SQL', 'DuckDB', 'Recorder', 'Patch ', 'Package', 'Tax ', 'Income Tax', 'Payroll Correction', 'Gratuity', 'Stock Reconciliation', 'Period Closing', 'Asset Value Adjustment')

def label(d):
    return ES.get(d['name'], d.get('label_es') or d['name'])

def mode(d):
    name = d['name']
    if d.get('istable'): return 'FILA'
    if d.get('read_only') or not any(p.get('create') or p.get('write') for p in d.get('permissions', [])):
        return 'CONSULTA'
    if name.endswith(' Log') or name.endswith(' Ledger') or name.endswith(' Ledger Entry') or name in ('Version','Bin','Error Log','Access Log','Activity Log','Deleted Document','Integration Request','Prepared Report'):
        return 'CONSULTA'
    if d.get('issingle'): return 'AJUSTE'
    if any(word in name for word in SPECIAL_WORDS): return 'ESPECIAL'
    if d.get('is_submittable'): return 'CONFIRMA'
    return 'FICHA'

MODE_HELP = {
'FICHA':'Busca el nombre exacto; abre un registro o Nuevo si está autorizado, completa los campos y guarda. Si ofrece acciones, usa la guía del módulo antes de ejecutarlas. Guardar puede activar reglas o automatizaciones.',
'CONFIRMA':'Busca el nombre exacto; crea o abre el borrador, completa y revisa campos, guarda y solicita revisión antes de Enviar / Submit. Comprueba su efecto en los documentos relacionados; no repitas la confirmación.',
'AJUSTE':'El administrador busca la configuración, revisa valores actuales, prepara un ensayo y guarda solo cambios aprobados. Una configuración puede alterar procesos o activar servicios.',
'CONSULTA':'Abre o filtra registros existentes y sigue su documento origen. No crees, edites ni elimines filas para cambiar un saldo o un estado. Solicita a soporte el diagnóstico o reprocesamiento apropiado.',
'ESPECIAL':'Herramienta de administración o proceso especializado. Revisa la guía del módulo, alcance, permisos y respaldo; ensaya con soporte antes de ejecutar. No es una operación cotidiana del operador.',
'FILA':'Se completa desde la tabla del documento padre. Abre el padre, añade o edita la fila, revisa sus columnas y guarda el padre; su efecto depende de la confirmación y reglas del documento padre.',
}
FIELD_HELP = {
'Link':'selecciona un registro existente del tipo indicado','Dynamic Link':'elige la referencia del tipo seleccionado en el campo relacionado','Table':'añade filas dentro del documento padre','Table MultiSelect':'selecciona los registros vinculados permitidos','Select':'elige una opción de la lista','Check':'marca solo cuando la condición corresponda','Date':'introduce la fecha de la operación o vigencia','Datetime':'revisa fecha y hora','Time':'introduce la hora requerida','Currency':'revisa el importe y moneda con el responsable','Float':'introduce la cantidad o valor con la precisión requerida','Int':'introduce un número entero','Percent':'revisa el porcentaje y su base','Duration':'registra la duración en el formato que ofrezca la pantalla','Attach':'adjunta un archivo ficticio autorizado','Attach Image':'adjunta una imagen ficticia autorizada','Data':'completa el texto o identificador indicado','Small Text':'describe el dato solicitado','Text':'describe el dato solicitado','Text Editor':'redacta el contenido con la visibilidad autorizada','Code':'solo soporte debe revisar o modificar código','JSON':'solo soporte debe revisar datos estructurados','Read Only':'consulta el valor calculado o gestionado por el sistema','Autocomplete':'elige o escribe el valor admitido',
}
visible=lambda d:[f for f in d.get('fields',[]) if not f.get('hidden') and f.get('label')]

parents = defaultdict(list)
for d in inventory['doctypes']:
    if not d['registered']: continue
    for f in d.get('fields',[]):
        if f.get('fieldtype') in ('Table','Table MultiSelect') and f.get('options'):
            parents[f['options']].append(f"{d['name']} / {f.get('label') or f['fieldname']}")

basic_backup = HERE/'MANUAL-BASICO.md'
if not basic_backup.exists(): shutil.copy2(HERE/'MANUAL-DE-USO.md',basic_backup)
pdf_backup = OUT/'MELISA-Manual-de-uso-basico.pdf'
if not pdf_backup.exists() and (OUT/'MELISA-Manual-de-uso.pdf').exists():
    shutil.copy2(OUT/'MELISA-Manual-de-uso.pdf',pdf_backup)
basic=basic_backup.read_text(encoding='utf-8').split('\n---')[0]
basic=re.sub(r'(?i)páginas? (\d)',r'apartado \1',basic)
basic=basic.replace('### Cómo usar este manual\n\n','### Cómo usar este manual\n\nLos números siguientes son apartados; usa el índice del PDF para encontrar sus páginas. La ampliación empieza en el apartado 11 y el catálogo completo está en los anexos A a F.\n\n')
basic=basic.replace('# Manual de uso de MELISA Desktop','# Manual completo de uso de MELISA Desktop')
combined=basic+'\n\n'+(HERE/'GUIA-MODULOS.md').read_text(encoding='utf-8').replace('# Funciones por módulo\n','')

for name,filename in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/filename)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial',boldItalic='Arial-Bold')
styles={
'title':ParagraphStyle('Title',fontName='Arial-Bold',fontSize=26,leading=31,spaceAfter=16,textColor=colors.black),
'chapter':ParagraphStyle('Chapter',fontName='Arial-Bold',fontSize=20,leading=25,spaceAfter=14,keepWithNext=True,textColor=colors.black),
'module':ParagraphStyle('Module',fontName='Arial-Bold',fontSize=13,leading=17,spaceBefore=14,spaceAfter=8,keepWithNext=True,textColor=colors.black),
'heading':ParagraphStyle('Heading',fontName='Arial-Bold',fontSize=11.8,leading=15,spaceBefore=11,spaceAfter=5,keepWithNext=True,textColor=colors.black),
'body':ParagraphStyle('Body',fontName='Arial',fontSize=10,leading=14,spaceAfter=7,textColor=colors.HexColor('#24313f'),allowWidows=0,allowOrphans=0),
'note':ParagraphStyle('Note',fontName='Arial',fontSize=9.7,leading=13.7,backColor=colors.HexColor('#edf3f8'),borderPadding=8,spaceBefore=7,spaceAfter=12,textColor=colors.HexColor('#24313f')),
'small':ParagraphStyle('Small',fontName='Arial',fontSize=8.3,leading=11.3,spaceAfter=5,textColor=colors.HexColor('#465565')),
'card':ParagraphStyle('Card',fontName='Arial',fontSize=8.7,leading=11.5,spaceAfter=4,textColor=colors.HexColor('#24313f')),
'cardtitle':ParagraphStyle('CardTitle',fontName='Arial-Bold',fontSize=9.5,leading=12,spaceBefore=6,spaceAfter=3,textColor=colors.black),
}

class ManualDoc(BaseDocTemplate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.addPageTemplates(PageTemplate('Main',frames=[Frame(55,58,485.28,734,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=self.footer))
        self.chapter_name='Manual completo'
    def beforeDocument(self):
        self.chapter_name='Manual completo'
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name in ('Chapter','Module'):
            text=f.getPlainText()
            level=0 if f.style.name=='Chapter' else 1
            key=f._manual_key
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text,key,level=level,closed=level>0)
            if level==0:
                self.notify('TOCEntry',(0,text,self.page,key))
                self.chapter_name=text
            page_map[key]=self.page
    def footer(self,canvas,doc):
        canvas.saveState()
        canvas.setFont('Arial',8)
        canvas.setFillColor(colors.HexColor('#536170'))
        canvas.drawString(55,817,'MELISA DESKTOP 0.2.0  /  MANUAL Y CATÁLOGO DE FUNCIONES')
        canvas.setStrokeColor(colors.HexColor('#d8e0e8'))
        canvas.line(55,44,540,44)
        canvas.drawString(55,29,'Capacitación con datos ficticios  |  SQLite experimental')
        canvas.drawRightString(540,29,str(doc.page))
        canvas.restoreState()

story=[]
page_map={}
key_counter=0
def para(text,style='body'):
    return Paragraph(escape(str(text)),styles[style])
def heading(text,kind='chapter'):
    global key_counter
    key_counter+=1
    f=para(text,kind)
    f._manual_key=f'section-{key_counter}'
    return f
def chapter(text):
    story.append(PageBreak())
    story.append(heading(text))

story.extend([Spacer(1,39),para('Manual completo de uso de MELISA Desktop','title'),para('Guía de capacitación y referencia para todo el equipo','heading'),para('Empieza por tu puesto. Consulta los anexos cuando necesites localizar una función poco frecuente. Los nombres en inglés permiten encontrar pantallas aunque la traducción cambie.'),Spacer(1,15),para('41 apartados de orientación y procedimientos','heading'),para('599 tipos de formulario principales registrados · 228 reportes · 33 espacios de trabajo · 25 páginas especiales · 430 tipos de fila internos.'),para('El inventario enumera definiciones registradas; no equivale a 599 procesos operativos certificados. Algunas opciones son configuraciones, registros generados o herramientas de soporte.'),Spacer(1,12),para('Solo MELISA Desarrollo y datos ficticios. El prototipo necesita Docker y WSL. La compatibilidad completa de todos los módulos y la localización fiscal y laboral nicaragüense siguen pendientes.','note'),para('Este archivo conserva la guía inicial y agrega módulos, procedimientos y un catálogo exhaustivo del registro revisado. El archivo HTML que lo acompaña permite filtrar nombres y consultar los campos completos sin internet.','body'),para('Cómo localizar una tarea','heading'),para('Ventas y caja: 5, 13 a 16. Compras y almacén: 6, 17 a 19. Contabilidad: 7, 20 a 23. RRHH: 24 a 29. Producción: 30 y 31. Proyectos y calidad: 32 y 33. Administración: 34 a 40. Prácticas: 10 y 41.')])
chapter('Índice')
toc=TableOfContents()
toc.levelStyles=[ParagraphStyle('Toc',fontName='Arial',fontSize=9.4,leading=13.5,spaceBefore=3,leftIndent=0,firstLineIndent=0,rightIndent=25)]
story.append(toc)

for line in combined.splitlines():
    line=line.strip()
    if not line or line.startswith('# ') or line.startswith('Guía de capacitación para operadores'): continue
    if line.startswith('## '): chapter(line[3:]); continue
    if line.startswith('### '): story.append(para(line[4:],'heading')); continue
    if line.startswith('!['):
        image_path=ROOT/'desktop/evidencias/desktop.png'
        iw,ih=ImageReader(str(image_path)).getSize()
        story.extend([Image(str(image_path),width=485,height=485*ih/iw),Spacer(1,8)])
        continue
    if line.startswith('> '): story.append(para(line[2:],'note')); continue
    if line.startswith('- '): story.append(para('• '+line[2:])); continue
    story.append(para(line))

annex_md=[]
def md_add(text=''): annex_md.append(text)
def add_chapter(title,intro):
    chapter(title)
    story.append(para(intro))
    md_add('## '+title); md_add(); md_add(intro); md_add()

add_chapter('Anexo A Cómo usar el catálogo','Los patrones siguientes indican una forma de acceso y revisión según metadatos estándar. No describen por sí solos todos los efectos de una herramienta ni sustituyen su procedimiento de módulo. Las configuraciones efectivas, permisos y campos condicionales pueden cambiar el recorrido.')
for k,v in MODE_HELP.items():
    story.extend([para(k,'heading'),para(v)])
    md_add('### '+k); md_add(v); md_add()
story.append(para('En el anexo B, busca el nombre exacto mediante la lupa. Los campos son una selección visible de referencia, priorizando obligatorios editables. No es la lista completa de requisitos. El HTML adjunto contiene todos los campos exportados, sus tipos, opciones de selección y vínculos.','note'))
story.append(para('Los roles que aparecen en el catálogo son los declarados en las definiciones estándar; no prueban los permisos de una persona ni autorizan una acción. Las columnas de contraseña, HTML y código de botones no se exportan en el inventario.','small'))

add_chapter('Anexo B Todos los formularios principales','Se incluyen los 599 tipos principales registrados. Están ordenados por aplicación y módulo. Algunas herramientas son especializadas o generan registros automáticamente; sigue su patrón y la guía del módulo. Ninguna entrada se marca como validada solo por estar instalada.')
module_key=None
all_pdf_names=[]
for d in main:
    k=(d['app'],d.get('module') or 'Sin módulo')
    if k!=module_key:
        module_key=k
        title=f"{d['app']} / {MODULES.get(k[1],k[1])}"
        story.append(CondPageBreak(115))
        story.append(heading(title,'module'))
        story.append(para('Guía de uso: apartados '+CHAPTERS.get(k[1],'34 a 40')+'. Patrón e interpretación: anexo A.','small'))
        md_add('### '+title); md_add()
    fields=visible(d)
    editable=[f for f in fields if not f.get('read_only')]
    selected=sorted(editable,key=lambda f:not f.get('reqd'))[:4]
    if not selected: selected=fields[:4]
    shown='; '.join((f.get('label_es') or f['label'])+(' [obligatorio]' if f.get('reqd') else '') for f in selected) or 'Sin campos visibles de captura en la definición exportada; consulta el formulario y su acceso autorizado.'
    roles=list(dict.fromkeys(p['role'] for p in d.get('permissions',[]) if p.get('role') and (p.get('read') or p.get('write') or p.get('create'))))
    title=d['name']+(f" / {label(d)}" if label(d)!=d['name'] else '')
    card=[para(title,'cardtitle'),para('Patrón: '+mode(d)+(' · Árbol jerárquico' if d.get('is_tree') else '')+'. Campos: '+shown+'.','card')]
    if roles: card.append(para('Roles estándar de referencia: '+', '.join(roles[:4])+(' y otros' if len(roles)>4 else '')+'.','small'))
    story.append(KeepTogether(card))
    md_add('#### '+title); md_add('Patrón: '+mode(d)+'. Campos: '+shown+'.'); md_add()
    all_pdf_names.append(d['name'])

add_chapter('Anexo C Todos los reportes','Se incluyen los 228 reportes registrados por nombre exacto. Uso común: buscar, completar los filtros obligatorios que muestre el reporte, ejecutar o actualizar y contrastar con el documento de origen. Revisa el apartado 39. El tipo de implementación no demuestra compatibilidad SQLite ni permiso de acceso.')
last=None
for r in reports:
    module=r.get('module') or 'Sin módulo'
    if module!=last:
        last=module; story.append(CondPageBreak(100)); story.append(heading(MODULES.get(module,module),'module')); md_add('### '+module)
    disabled=' · Deshabilitado en la definición' if r.get('disabled') else ''
    card=[para(r['name'],'cardtitle'),para(f"Referencia: {r.get('ref_doctype') or 'no indicada'} · Tipo: {r.get('report_type') or 'no indicado'}{disabled}. Buscar > revisar filtros > ejecutar > comprobar resultado.",'card')]
    story.append(KeepTogether(card))
    md_add('- '+r['name']+' | Referencia: '+str(r.get('ref_doctype') or 'no indicada')+' | '+str(r.get('report_type') or 'no indicado'))
    all_pdf_names.append(r['name'])

add_chapter('Anexo D Espacios de trabajo y páginas especiales','Los 33 espacios agrupan accesos; abrir uno no confirma documentos ni activa un módulo. Selecciona el espacio en la barra lateral. Si no aparece, revisa tu perfil y permisos con el administrador. Las 25 páginas especiales pueden ofrecer herramientas distintas de un formulario; abre su acceso en el módulo correspondiente.')
for w in sorted(workspaces,key=lambda x:(x['app'],x['name'])):
    links=[v.get('link_to') for v in (w.get('shortcuts',[])+w.get('links',[])) if v.get('link_to')]
    card=[para(w['name'],'cardtitle'),para(f"Espacio de {w['app']} · Módulo {w.get('module') or 'no indicado'}. Accesos de referencia: "+(', '.join(dict.fromkeys(links))[:300] if links else 'usa las opciones visibles de tu perfil')+'.','card')]
    story.append(KeepTogether(card))
    md_add('- Espacio '+w['name']+' | '+str(w.get('module')))
story.append(CondPageBreak(100))
story.append(heading('Páginas especiales','module'))
SPECIAL_HELP={
'point-of-sale':'Sigue el apartado 15. Requiere perfil y apertura de caja preparados; comprueba artículos, medios de pago y comprobante antes de terminar.',
'permission-manager':'Administración de permisos; revisa roles y prueba el acceso con una cuenta de prueba. Apartado 34.',
'backups':'Página del framework. Para la copia Desktop validada utiliza Archivo > Crear copia de seguridad; no supone una restauración guiada.',
'bom-browser':'Consulta la estructura de una BOM preparada. No confirma ni produce artículos por sí sola.',
'bom-comparison-tool':'Selecciona recetas compatibles y revisa diferencias de materiales u operaciones con producción.',
'visual-plant-floor':'Consulta o gestiona la vista de planta según la configuración y permisos. Requiere preparación del módulo de fabricación.',
'sales-funnel':'Revisa el embudo comercial y sus criterios. No equivale a ventas contabilizadas.',
'stock-balance':'Consulta la herramienta de saldo con los filtros que muestre y contrasta el resultado con los movimientos.',
'valuation-rate-breakdown':'Herramienta de valoración para revisión especializada; identifica artículo y documento antes de interpretar sus costos.',
'warehouse-capacity-summary':'Consulta capacidades y ubicaciones cuando estén configuradas; no modifica por sí sola un conteo físico.',
'employee-profile':'Consulta el perfil del empleado según permisos. Usa solo datos ficticios en esta capacitación.',
'organizational-chart':'Revisa la jerarquía preparada de empleados; no altera por sí sola sus contratos ni permisos.',
'workflow-builder':'Administrador: diseña estados y transiciones y prueba con usuarios y documentos ficticios antes de activar.',
'print-format-builder':'Encargado: prepara un formato de impresión y comprueba su resultado con documentos ficticios.',
'print-format-builder-beta':'Constructor alternativo de formatos. Requiere pruebas; no reemplaces un formato aprobado sin revisar.',
'print':'Abre la impresión del documento desde su formulario y comprueba formato, destinatario e importes.',
'report-print':'Abre desde el reporte correspondiente y revisa filtros, columnas y páginas antes de imprimir.',
'setup-wizard':'Asistente de preparación inicial. No repetir sobre el sitio preparado ni modificar país o empresa para practicar.',
'workspace-restore':'Herramienta administrativa de espacios de trabajo; no es una recuperación de la base de datos.',
'component-explorer':'Explorador de componentes para desarrollo. No corresponde a operación de ventas o contabilidad.',
'dashboard-view':'Consulta el panel y sus fuentes y filtros. Contrasta indicadores con reportes de origen.',
'desktop':'Abre la navegación de escritorio y selecciona el espacio de trabajo permitido.',
'notifications':'Consulta avisos y abre el documento relacionado; recibir un aviso no confirma una tarea.',
'profile':'Revisa el perfil de tu sesión y cambia únicamente los datos autorizados.',
'search':'Busca documentos u opciones por su nombre y revisa el resultado correcto antes de editar.',
}
for p in sorted(pages,key=lambda x:(x.get('module') or '',x['name'])):
    story.append(KeepTogether([para(p['name'],'cardtitle'),para((p.get('title') or p['name'])+' · '+SPECIAL_HELP.get(p['name'],'Acceso especializado del módulo; pide acompañamiento para revisar sus opciones antes de ejecutar acciones.'),'card')]))
    md_add('- Página '+p['name']+' | '+SPECIAL_HELP.get(p['name'],'Herramienta del módulo; revisar opciones y permisos.'))

add_chapter('Anexo E Todas las tablas de filas','Estos 430 tipos de fila forman parte de otros documentos. No son 430 pantallas adicionales para operar. Para usarlos abre el documento padre, localiza su tabla, añade o modifica la fila, revisa sus columnas y guarda o confirma el padre según su flujo. El HTML permite consultar todos los campos de cada fila.')
last=None
for d in children:
    k=(d['app'],d.get('module') or '')
    if k!=last:
        last=k; story.append(CondPageBreak(100)); story.append(heading(k[0]+' / '+MODULES.get(k[1],k[1]),'module')); md_add('### '+k[0]+' / '+k[1])
    usage=parents.get(d['name'],[])
    text='Se usa en: '+('; '.join(usage[:3]) if usage else 'sin padre directo identificado en las definiciones exportadas; revisar con soporte')+(' y otros' if len(usage)>3 else '')+'.'
    story.append(KeepTogether([para(d['name'],'cardtitle'),para(text,'card')]))
    md_add('- '+d['name']+' | '+text)
    all_pdf_names.append(d['name'])

add_chapter('Anexo F Fuentes cobertura y uso del catálogo digital','El inventario se cotejó con las definiciones de Frappe, ERPNext y HRMS presentes en el runtime y con los nombres registrados del sitio melissa-sqlite.localhost. Se consultaron únicamente fuentes y registros de metadatos; no se ejecutaron pruebas transaccionales ni se modificaron documentos para preparar este manual.')
for text in [
'Cobertura: 1029 definiciones de DocType registradas, divididas en 599 principales y 430 tablas hijas; 228 reportes; 33 espacios de trabajo y 25 páginas especiales. Dos definiciones principales y dos reportes presentes en las fuentes pero no registrados en el sitio se excluyeron del catálogo operativo.',
'Fuentes locales: desktop/README.md, desktop/ENTREGA-0.2.0.md, desktop/TAREAS-PENDIENTES.md, desktop/src/main.cjs, desktop/evidencias/desktop.png y scripts de referencia bajo laboratorio/scripts. Los procedimientos de módulos no ensayados se presentan como orientación de capacitación pendiente de validación.',
'El archivo MELISA-Catalogo-completo.html que acompaña al PDF se abre con un navegador, sin conexión. Usa el cuadro de búsqueda para filtrar nombres, módulos y campos, y despliega cada ficha para consultar sus campos y tipo de captura. Una marca de obligatorio corresponde a la definición exportada; otras reglas pueden añadir requisitos.',
'Los nombres exactos en inglés son claves de búsqueda. Las traducciones descriptivas del manual no garantizan que la interfaz use las mismas palabras. Si no aparece una opción, revisa módulo, perfil y permisos; no cambies roles ni configuración para forzar acceso.',
'Conserva el manual y el catálogo juntos al compartirlos. No contienen contraseñas, tokens ni registros de empleados, clientes o proveedores. No adjuntes respaldos de base ni archivos privados para explicar un error.',
]: story.append(para(text)); md_add(text); md_add()

expanded=combined+'\n\n'+'\n'.join(annex_md)+'\n'
(HERE/'MANUAL-DE-USO.md').write_text(expanded,encoding='utf-8')
doc=ManualDoc(str(OUT/'MELISA-Manual-de-uso.pdf'),pagesize=(595.28,841.89),title='Manual completo de uso de MELISA Desktop',author='MELISA',pageCompression=1)
doc.multiBuild(story)
reader=PdfReader(OUT/'MELISA-Manual-de-uso.pdf')
all_text='\n'.join(p.extract_text() or '' for p in reader.pages)
missing=[n for n in all_pdf_names if n not in all_text]
assert not missing, f'Missing inventory names: {missing[:20]}'
assert all('MELISA' in (p.extract_text() or '') for p in reader.pages)
stats={'pages':len(reader.pages),'forms':len(main),'child_tables':len(children),'reports':len(reports),'workspaces':len(workspaces),'special_pages':len(pages),'indexed_sections':page_map,'name_coverage_checked':len(all_pdf_names),'missing_names':missing}
(TMP/'verificacion.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')

# Self-contained searchable reference. No CDN, requests or external JavaScript.
parts=['<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Catálogo completo de funciones de MELISA</title><style>body{font:16px/1.55 Arial,sans-serif;max-width:1100px;margin:0 auto;padding:28px;color:#24313f;background:#f5f7fa}h1,h2,h3{color:#111}header,.entry,.guide{background:white;padding:20px;border:1px solid #d8e0e8;border-radius:8px;margin:12px 0}#search{font:inherit;width:100%;box-sizing:border-box;padding:14px;border:2px solid #3974a9;border-radius:6px}summary{cursor:pointer;font-weight:bold}small{color:#536170}table{width:100%;border-collapse:collapse;font-size:13px}th,td{padding:8px;vertical-align:top;text-align:left;border:1px solid #d9d9d9;overflow-wrap:anywhere}th{background:#eef3f8}.note{padding:12px;background:#eef3f8}.hidden{display:none}.module{color:#536170;font-size:14px}nav a{margin-right:15px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;font-size:13px}@media print{#search,.tools{display:none}body{background:white;padding:0}.entry{break-inside:avoid}details>div{display:block}}</style><header><h1>Catálogo completo de funciones de MELISA</h1><p>Referencia del prototipo Desktop 0.2.0. Busca por nombre exacto, módulo o campo. Las fichas técnicas no certifican procesos ni habilitan permisos.</p><p class="note">Solo capacitación con datos ficticios. Consulta el PDF para los procedimientos por módulo. Configuraciones, integraciones y herramientas especializadas requieren acompañamiento.</p><nav><a href="#forms">Formularios</a><a href="#reports">Reportes</a><a href="#spaces">Espacios y páginas</a><a href="#rows">Filas internas</a></nav><p class="tools"><input id="search" type="search" placeholder="Buscar una función o campo" aria-label="Buscar una función o campo"><span id="count" role="status"></span></p></header><section class="guide"><h2>Cómo completar los campos</h2><p>Obligatorio indica la regla declarada en la fuente. La pantalla puede exigir otros campos según condiciones y permisos. Solo lectura o escondido no debe modificarse para evitar validaciones. Los campos de contraseña no se exportan.</p>']
for typ,help_text in FIELD_HELP.items(): parts.append('<p><b>'+escape(typ)+':</b> '+escape(help_text)+'.</p>')
parts.append('</section><h2 id="forms">Todos los formularios principales</h2>')
def html_form(d):
    fields=d.get('fields',[])
    m=mode(d)
    out=['<details class="entry"><summary>'+escape(d['name'])+(' — '+escape(label(d)) if label(d)!=d['name'] else '')+'</summary><div><p class="module">'+escape(d['app']+' / '+str(d.get('module')))+' · '+m+'</p><p>'+escape(MODE_HELP[m])+'</p>']
    if d.get('istable'): out.append('<p><b>Documentos padre:</b> '+escape('; '.join(parents.get(d['name'],[])) or 'No identificados directamente en esta exportación; revisar con soporte.')+'</p>')
    out.append('<p>Guía del módulo: apartados '+escape(CHAPTERS.get(d.get('module'),'34 a 40'))+'. Sin validación funcional general de SQLite.</p>')
    if fields:
        out.append('<table><thead><tr><th>Campo</th><th>Tipo y cómo usarlo</th><th>Reglas de referencia</th><th>Opciones o vínculos</th></tr></thead><tbody>')
        for f in fields:
            rules=[]
            if f.get('reqd'): rules.append('Obligatorio declarado')
            if f.get('read_only'): rules.append('Solo lectura')
            if f.get('hidden'): rules.append('Oculto en la definición')
            text=FIELD_HELP.get(f.get('fieldtype'),'revisa el formato admitido en la pantalla')
            out.append('<tr><td>'+escape(f.get('label_es') or f.get('label') or f['fieldname'])+'<br><small>'+escape(f['fieldname'])+'</small></td><td>'+escape(str(f.get('fieldtype')))+': '+escape(text)+'</td><td>'+escape('; '.join(rules) or 'Según formulario y permisos')+'</td><td><pre>'+escape(str(f.get('options') or ''))+'</pre></td></tr>')
        out.append('</tbody></table>')
    else: out.append('<p>No hay campos exportados de captura; revisar el acceso y procedimiento con soporte.</p>')
    out.append('<p><small>Fuente de definición: '+escape(d['source'])+'</small></p></div></details>')
    return ''.join(out)
parts.extend(html_form(d) for d in main)
parts.append('<h2 id="reports">Todos los reportes</h2>')
for r in reports:
    parts.append('<details class="entry"><summary>'+escape(r['name'])+'</summary><div><p>'+escape(str(r.get('module'))+' / '+str(r.get('ref_doctype') or 'Referencia no indicada')+' / '+str(r.get('report_type')))+('</p><p>Deshabilitado en la definición.</p>' if r.get('disabled') else '</p>')+'<ol><li>Busca el nombre exacto y revisa permisos.</li><li>Completa los filtros obligatorios mostrados por ese reporte.</li><li>Ejecuta o actualiza y espera el resultado.</li><li>Revisa empresa, período, moneda y unidades; contrasta con su documento de origen.</li></ol><p>No se ha certificado el funcionamiento de todos los reportes en SQLite. Apartado 39 del PDF.</p></div></details>')
parts.append('<h2 id="spaces">Espacios de trabajo y páginas especiales</h2>')
for w in workspaces:
    links=[v.get('link_to') for v in w.get('links',[])+w.get('shortcuts',[]) if v.get('link_to')]
    parts.append('<details class="entry"><summary>Espacio '+escape(w['name'])+'</summary><div><p>Selecciona este espacio en la barra lateral según tu perfil. Abrirlo no activa una integración ni confirma documentos.</p><p>'+escape(', '.join(dict.fromkeys(links)) or 'Revisa los accesos visibles de tu usuario.')+'</p></div></details>')
for p in pages:
    parts.append('<details class="entry"><summary>Página '+escape(p['name'])+'</summary><div><p>'+escape(SPECIAL_HELP.get(p['name'],'Herramienta especializada del módulo; revisar con soporte.'))+'</p></div></details>')
parts.append('<h2 id="rows">Todas las tablas de filas</h2><p>Se usan dentro de documentos padre; no se registran como operaciones sueltas.</p>')
parts.extend(html_form(d) for d in children)
parts.append('<script>const input=document.getElementById("search"),entries=[...document.querySelectorAll(".entry")],count=document.getElementById("count");const normalized=s=>s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");const texts=entries.map(e=>normalized(e.textContent));function filter(){const terms=normalized(input.value).split(/\\s+/).filter(Boolean);let n=0;entries.forEach((e,i)=>{const ok=terms.every(t=>texts[i].includes(t));e.classList.toggle("hidden",!ok);if(ok)n++});count.textContent=" "+n+" fichas visibles"}input.addEventListener("input",filter);filter();</script></html>')
(OUT/'MELISA-Catalogo-completo.html').write_text(''.join(parts),encoding='utf-8')
print(json.dumps({k:v for k,v in stats.items() if k!='indexed_sections'},ensure_ascii=False))
