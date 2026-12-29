# Funciones por módulo

## 11 Cómo recorrer todas las funciones

Este bloque amplía la guía inicial. Cada apartado explica una tarea, qué buscar, qué preparar y cómo comprobar su resultado. Busca los nombres en inglés con la lupa cuando la traducción no coincida. Los permisos y la configuración pueden ocultar botones o añadir campos obligatorios.

### Qué significa disponible

El inventario adjunto se obtuvo leyendo las definiciones oficiales montadas en solo lectura y cotejando sus nombres con el registro del sitio SQLite. Encontrar un formulario no significa que su proceso esté configurado, que tu usuario tenga acceso ni que haya superado una prueba transaccional en este prototipo.

- Casos comprobados: compra y venta de referencia, movimientos de inventario asociados, cobros y pagos totales y parciales, decimales, determinadas cancelaciones, un asiento y una nómina ficticia; cinco reportes adicionales, PDF y respaldo con restauración en sitio separado. No equivale a cobertura de todo el ERP.
- Requieren preparación y validación: CRM, POS, presupuestos, bancos, activos, fabricación, subcontratación, proyectos, calidad, soporte y la mayor parte de RRHH y nómina. Las instrucciones permiten orientar la capacitación, pero no certifican esos flujos en SQLite.
- Requieren conectividad o servicios adicionales: correo externo, SMS, telefonía, banca conectada, integraciones, servicios de inteligencia artificial y publicación web. El backend actual no tiene salida a internet y Electron bloquea destinos externos.
- Herramientas internas: registros de errores, colas, permisos, scripts, estructuras y reprocesamientos. El catálogo las identifica para que soporte pueda encontrarlas; no son tareas del operador.

### Cómo leer el catálogo completo

El anexo contiene todos los formularios principales registrados, reportes, páginas especiales, espacios de trabajo y tablas de filas. Para cada formulario muestra su módulo, patrón de uso y campos de referencia. Los campos condicionales y las reglas de negocio pueden exigir datos adicionales. Las filas se completan dentro de su documento padre; no se capturan como operaciones sueltas.

### Orden para aprender

1. Aprende los apartados 1 a 3 y practica consultar documentos sin modificarlos.
2. Revisa el módulo de tu puesto con el encargado y prepara sus catálogos.
3. Realiza un solo recorrido completo con datos ficticios y verifica su resultado.
4. Usa el catálogo para localizar herramientas poco frecuentes. Si el patrón dice soporte o generado, no intentes crear un registro manual.

> La lista de roles de este manual es una recomendación de trabajo. No demuestra que esos permisos estén configurados. El administrador debe asignar y comprobar el acceso de cada persona.

## 12 Empresa catálogos y configuración inicial

### Empresa y ejercicio contable

Busca Company / Empresa y Fiscal Year / Ejercicio fiscal. El encargado revisa país, moneda, fechas y cuentas antes de capturar operaciones. En este laboratorio la empresa autorizada es MELISA Desarrollo, con moneda NIO. No cambies moneda base, país o plan de cuentas de una empresa con movimientos como parte de una práctica.

1. Abre la empresa existente y revisa sus datos sin modificarlos.
2. El encargado comprueba el ejercicio vigente y las fechas permitidas.
3. Revisa almacenes, centros de costo y cuentas predeterminadas que usarán ventas, compras e inventario.
4. Guarda cambios solo cuando hayan sido aprobados y ensayados sobre una copia de prueba.

### Organizar clientes proveedores y productos

Customer Group, Supplier Group, Territory, Item Group, Brand y UOM organizan las fichas. Crea o selecciona el grupo correcto antes de dar de alta registros. Para unidades de medida, el encargado debe definir equivalencias y comprobar cantidades convertidas; una caja y una unidad no tienen necesariamente el mismo costo ni la misma cantidad.

### Direcciones y contactos

1. Busca Contact o Address y selecciona Nuevo si no existe el registro.
2. Completa nombre o dirección ficticios y vincula el cliente o proveedor en los enlaces disponibles.
3. Marca el uso principal, de facturación o envío cuando corresponda.
4. Guarda y abre la ficha del tercero para comprobar que aparece asociado. Revisa la dirección elegida en cada documento.

### Precios y condiciones

Price List define una lista de compra o venta y su moneda. Item Price asigna un precio a un artículo dentro de esa lista. Payment Term y Payment Terms Template definen vencimientos y cuotas, no registran pagos. Terms and Conditions guarda textos que se pueden incorporar a documentos.

> El operador puede seleccionar listas y condiciones aprobadas. Crear tasas de cambio, impuestos, ejercicios, cuentas o equivalencias corresponde al encargado.

## 13 CRM y seguimiento comercial

### Registrar un interesado

Busca Lead / Prospecto. Este registro sirve para alguien que todavía no es cliente confirmado.

1. Crea un Lead con nombre ficticio, origen y datos de contacto disponibles.
2. Asigna el seguimiento al responsable según el procedimiento del equipo.
3. Registra comunicaciones y próxima actividad; no marques una venta como realizada solo por hablar con el interesado.
4. Guarda y revisa su estado. Usa Prospect para agrupar o gestionar organizaciones prospectivas cuando el flujo del encargado lo requiera.

### Abrir una oportunidad

1. Busca Opportunity y crea una desde el interesado o cliente correspondiente; si el documento ofrece Crear, úsalo para conservar el enlace.
2. Registra los artículos o servicios de interés, importe estimado y fecha prevista cuando aplique.
3. Actualiza la etapa con Sales Stage y registra la razón si se pierde.
4. Comprueba que cada oportunidad tenga responsable y siguiente acción. Una oportunidad no factura ni mueve dinero.

### Campañas contratos y citas

- Campaign organiza una campaña. Relaciona los interesados con ella y compara resultados en reportes de CRM.
- Appointment y su configuración permiten organizar citas según disponibilidad y permisos. Comprueba fecha, horario y responsable.
- Contract y Contract Template conservan acuerdos y plantillas. Revisa partes, período y condiciones con el responsable antes de cambiar su estado.
- Email Campaign requiere correo configurado y conectividad; crearla no demuestra que se hayan enviado mensajes en este entorno.

### Revisar el embudo

Busca la página sales-funnel o los reportes de CRM del catálogo. Filtra período y responsable cuando estén disponibles. Revisa oportunidades ganadas y perdidas contra documentos relacionados; no confundas importe estimado con ingreso contabilizado.

## 14 Cotizaciones pedidos y entregas de venta

### Preparar una cotización

1. Busca Quotation. Selecciona el interesado o cliente y la empresa de prueba.
2. Añade artículos, cantidades, precios, validez y condiciones.
3. Guarda y revisa impuestos, moneda y total. Confirma si el flujo lo solicita.
4. Imprime o guarda una copia. Una cotización no es una factura ni un cobro.

### Convertir la aceptación en pedido

1. Desde la cotización aceptada, utiliza Crear / Create > Sales Order si la opción está disponible.
2. Revisa las líneas transferidas, fechas de entrega, cantidades y condiciones.
3. Guarda y confirma con autorización. Anota el número de pedido.
4. Comprueba su estado y cantidades pendientes. Cambia un pedido confirmado solo mediante el procedimiento aprobado.

### Preparar y registrar una entrega

Pick List puede ayudar a seleccionar artículos del almacén; Packing Slip documenta el empaque. Delivery Note registra la salida mediante la entrega.

1. Desde el pedido, crea Delivery Note o utiliza la opción para obtener sus artículos en un documento nuevo.
2. Revisa cantidades efectivamente entregadas, almacén, series y lotes si aplican.
3. Guarda y confirma después de verificar el despacho. Consulta inventario para comprobar el movimiento.
4. Crea la factura vinculada usando los documentos anteriores. No vuelvas a descontar las mismas unidades con una factura independiente que actualice existencias.

### Entregas parciales y servicios

Entrega únicamente lo despachado y conserva el vínculo al pedido para controlar lo pendiente. Un servicio sin inventario puede no necesitar Delivery Note. El encargado define el recorrido por tipo de artículo. Installation Note registra instalaciones y Delivery Trip organiza recorridos cuando esos procesos estén preparados.

## 15 Punto de venta precios y promociones

### Preparar una caja POS

Busca POS Profile, POS Settings y Mode of Payment. El encargado define empresa, almacén, listas, impuestos, cuentas y medios permitidos antes de abrir caja. Este proceso no está certificado en el prototipo SQLite.

1. Con el perfil autorizado, registra POS Opening Entry cuando el flujo lo requiera e indica saldos iniciales reales de la práctica.
2. Abre la página point-of-sale y comprueba usuario, perfil y caja.
3. Selecciona cliente, añade artículos y revisa cantidades y total.
4. Selecciona los medios e importes recibidos. Confirma la venta una sola vez y verifica su comprobante y registro.
5. No vuelvas a cobrar esa misma operación mediante un Payment Entry independiente sin revisar cómo quedó registrado el POS.

### Cerrar caja

Busca POS Closing Entry y selecciona la apertura y período correctos. Revisa ventas, devoluciones y medios. Cuenta el efectivo de práctica, registra diferencias justificadas y confirma solo después de revisión. POS Invoice Merge Log y Cashier Closing son registros o herramientas relacionados; no deben alterarse para hacer coincidir el arqueo.

### Precios especiales y descuentos

1. En Item Price verifica lista, moneda, artículo, unidad y vigencia.
2. Pricing Rule define reglas de precio o descuento con condiciones; Promotional Scheme organiza esquemas promocionales.
3. Coupon Code y Loyalty Program requieren una política previa y pruebas de cálculo.
4. Prueba la regla en un borrador y revisa el importe por línea y el total antes de aprobarla. No combines descuentos sin conocer su efecto.

### Combos y facturación preliminar

Product Bundle relaciona un producto de venta con sus componentes. Pide al encargado verificar qué artículos afectan inventario. Proforma Invoice sirve para el proceso preliminar configurado; no la confundas con una factura contabilizada. La disponibilidad y secuencia exactas deben verificarse antes de su uso.

## 16 Devoluciones cancelaciones y correcciones

### Antes de corregir

Identifica documento original, estado, cantidades, pagos y entregas relacionados. Una devolución comercial, una anulación contable y una corrección de texto tienen efectos distintos. Este apartado describe el flujo general; las devoluciones y sus variantes siguen pendientes de validación exhaustiva en SQLite.

### Devolución de una venta

1. Abre la factura o entrega original y consulta los documentos relacionados.
2. Si el flujo aprobado ofrece Devolución / Return o nota de crédito, créala desde el original para conservar el vínculo.
3. Revisa artículos, cantidades devueltas, almacén y ajuste de impuestos. El formulario puede mostrar cantidades o importes negativos según el tipo.
4. Guarda y solicita revisión antes de confirmar. Verifica saldo contable y movimiento de stock.
5. Si debe devolverse dinero, registra ese desembolso por separado siguiendo el procedimiento del encargado; una nota de crédito no demuestra un reembolso de efectivo.

### Devolución a un proveedor

Desde la compra o recepción original utiliza la devolución correspondiente. Registra lo enviado de vuelta y comprueba las referencias. Si el proveedor deja un crédito o devuelve dinero, el encargado debe conciliarlo con la devolución y el pago correspondiente.

### Cancelar o enmendar

Solo el responsable autorizado debe cancelar documentos confirmados. Puede ser necesario resolver primero pagos o documentos dependientes. Si se ofrece Amend / Enmendar, revisa el nuevo documento y su referencia al anterior antes de confirmar. No borres registros, no cambies fechas al azar y no crees asientos compensatorios sin revisión.

### Comprobar el resultado

Consulta factura, cuentas por cobrar o pagar, mayor e inventario cuando aplique. Las pruebas existentes de cancelación cubren pagos y facturas concretas; no prueban todas las dependencias ni autorizan cancelar documentos reales.

## 17 Solicitudes cotizaciones y pedidos de compra

### Solicitar materiales

1. Busca Material Request. Selecciona el propósito correcto: compra, traslado, fabricación u otro autorizado.
2. Registra artículos, cantidades, fecha requerida y almacén cuando aplique.
3. Guarda, revisa y confirma si el flujo lo exige.
4. Comprueba el estado. Una solicitud no prueba que el proveedor recibió un pedido ni que los artículos llegaron.

### Pedir ofertas y compararlas

1. Abre Request for Quotation y selecciona artículos y proveedores.
2. Genera el documento para compartir por el medio autorizado. El correo automático requiere conectividad y configuración que este backend no tiene.
3. Registra cada oferta recibida en Supplier Quotation con moneda, precios, vigencia y condiciones.
4. Compara costo total, impuestos y plazos en los reportes disponibles; registra la selección aprobada.

### Emitir el pedido

Desde la oferta elegida crea Purchase Order si el formulario ofrece la opción. Revisa proveedor, cantidades, costos, fechas y condiciones; guarda y confirma. Conserva las referencias a solicitud y cotización para no pedir dos veces lo mismo.

### Recibir y facturar

1. Desde el pedido crea Purchase Receipt y registra únicamente lo recibido.
2. Revisa almacén, unidades, lotes, series e inspección requerida; confirma tras la recepción física de práctica.
3. Crea Purchase Invoice vinculada a la recepción o pedido según el flujo.
4. Comprueba que la factura no vuelva a introducir inventario ya recibido. Revisa el saldo y registra después el pago como explica el apartado 6.

### Evaluar proveedores

Supplier Scorecard y sus criterios, variables y períodos permiten evaluar desempeño. El encargado configura las fórmulas y fuentes. Revisar una puntuación no cambia automáticamente facturas ni garantiza una selección de proveedor.

## 18 Almacenes movimientos y conteos

### Almacenes y niveles de existencia

Warehouse define los almacenes; los grupos organizan el árbol y las ubicaciones operativas reciben movimientos. Stock Balance muestra cantidades y valor para los filtros elegidos. Bin es un saldo generado por artículo y almacén: no lo edites manualmente.

### Trasladar materiales

1. Busca Stock Entry y crea un documento con el propósito Material Transfer cuando corresponda.
2. Indica origen, destino, artículos y cantidades. Para una transferencia, ambos almacenes deben corresponder al recorrido autorizado.
3. Completa series o lotes requeridos y revisa unidades.
4. Guarda, revisa y confirma. Consulta el saldo de origen y destino; un traslado interno no es una compra ni una venta.

### Otras entradas y salidas

Material Receipt y Material Issue sirven para entradas o salidas que el responsable haya definido. No los uses para duplicar una compra, venta o producción ya registrada. Cada movimiento debe tener una razón y un soporte de práctica identificables.

### Conteo y conciliación

1. Coordina un corte de movimientos y realiza el conteo físico de práctica.
2. Busca Stock Reconciliation y usa la fecha, almacenes y artículos aprobados.
3. Registra la cantidad objetivo y valores solo con revisión del encargado de inventario y contabilidad.
4. Confirma una sola vez y revisa diferencias en reportes. Una conciliación puede generar ajustes contables y de valoración.

### Reservas y reabastecimiento

Stock Reservation Entry gestiona reservas cuando el proceso está habilitado. Los niveles de reorden del artículo y Material Request ayudan a planear compras. Revisa stock disponible, reservado y proyectado: no son la misma cifra. Repost Item Valuation y Stock Closing Entry corresponden a mantenimiento especializado, no a correcciones cotidianas.

## 19 Lotes series variantes y costos

### Trabajar con lotes o números de serie

El encargado debe decidir en Item si se controla por lote o serie antes de usar el artículo. Batch conserva lotes y Serial No identifica unidades. Serial and Batch Bundle agrupa referencias de un movimiento cuando el flujo lo requiere.

1. En la recepción o entrada, indica los lotes o series realmente recibidos de la práctica.
2. En salidas, selecciona unidades o lotes que pertenezcan al almacén correcto y tengan disponibilidad.
3. Revisa vencimiento y cantidades antes de confirmar.
4. Consulta Stock Ledger Entry y reportes por lotes o series para rastrear su recorrido. No reutilices una serie para representar otra unidad.

### Crear variantes

Item Attribute y sus valores describen atributos, por ejemplo talla o color. El encargado prepara una plantilla de artículo y utiliza la creación de variantes disponible. Verifica código, unidad, precios y configuración de cada variante antes de comprarla o venderla. Item Alternative documenta sustitutos autorizados, no reemplaza automáticamente un producto sin revisión.

### Costos adicionales

1. Busca Landed Cost Voucher cuando haya flete, seguro u otros costos que deban distribuirse al inventario.
2. Selecciona los documentos admitidos y revisa las líneas de costos.
3. Comprueba el método de distribución y las cuentas con el encargado.
4. Confirma solo después de validar el efecto de valoración en una copia de prueba. No cambies el precio de venta para representar un costo de compra.

### Inspección y ubicación

Quality Inspection permite registrar controles de recepción o proceso; usa la plantilla indicada y resultados reales de la práctica. Putaway Rule y herramientas de capacidad ayudan a definir ubicaciones. Su configuración y compatibilidad deben ensayarse antes de aplicar movimientos automáticos.

## 20 Contabilidad cuentas y asientos

### Revisar el plan de cuentas

Busca Account. Los grupos organizan y las cuentas de detalle reciben movimientos según su configuración. Cost Center, Accounting Dimension y Finance Book agregan clasificaciones. El encargado define cuáles usar; el operador no crea una cuenta nueva porque un formulario dé error.

### Registrar un asiento autorizado

1. Busca Journal Entry y selecciona empresa, fecha y tipo de comprobante.
2. Añade las cuentas de detalle, débitos y créditos correspondientes al caso ficticio aprobado.
3. Completa tercero, referencia, centro de costo o dimensión cuando el sistema lo exija.
4. Verifica que el total de débitos sea igual al de créditos y que exista explicación.
5. Guarda, revisa y confirma. Abre General Ledger para comprobar las líneas y su documento origen.

### Impuestos y vencimientos

Sales Taxes and Charges Template, Purchase Taxes and Charges Template, Item Tax Template, Tax Category y Tax Rule definen reglas. Tax Withholding Category y otras herramientas pueden representar retenciones, pero su presencia no demuestra que el régimen nicaragüense esté implementado. Un profesional responsable debe definir y aprobar tasas, cuentas, base y redondeos.

### Presupuestos y control por período

Budget y Monthly Distribution permiten distribuir presupuestos. Define período, cuentas y dimensiones; revisa el comportamiento de advertencia o bloqueo antes de habilitarlo. Accounting Period puede restringir operaciones. Una restricción de fecha no debe eliminarse solo para confirmar un documento atrasado.

### Lectura y trazabilidad

GL Entry, Payment Ledger Entry y Advance Payment Ledger Entry son registros derivados del motor. Úsalos para consultar el origen de saldos. No crees ni edites filas directamente. Ledger Health, Ledger Merge y los reprocesamientos son herramientas especializadas que requieren diagnóstico, respaldo y un ensayo separado.

## 21 Bancos conciliaciones y anticipos

### Preparar cajas y bancos

Bank define la entidad, Bank Account vincula una cuenta bancaria y Account representa su cuenta contable. Mode of Payment define el medio y sus cuentas por empresa cuando corresponda. El encargado debe comprobar esa relación antes de registrar pagos.

### Conciliación bancaria

1. Reúne un estado de cuenta ficticio y revisa el período.
2. Si se usa Bank Statement Import, prepara una plantilla de prueba y valida el mapeo de columnas con soporte antes de importar.
3. Abre Bank Reconciliation Tool y selecciona banco, cuenta y fechas.
4. Vincula cada Bank Transaction con los pagos o movimientos correctos. Revisa importe, fecha y referencia.
5. Investiga diferencias y duplicados. Conciliar identifica correspondencias; no autoriza crear gastos o ingresos inventados para cuadrar.

### Anticipos y pagos sin factura

Payment Entry puede registrar anticipos si el proceso contable lo permite. Selecciona el tercero y cuentas correctos; no asignes una factura inexistente. Después utiliza Payment Reconciliation para relacionar anticipos y facturas compatibles, revisando las asignaciones y saldos antes de ejecutar.

### Diferencias de moneda

Currency Exchange contiene tipos de cambio de referencia. En cada operación deben revisarse moneda y tasas efectivas. Exchange Rate Revaluation puede generar ajustes contables; solo el encargado debe ejecutarlo después de validar el período y el cálculo. Las pruebas en NIO no certifican todos los flujos multimoneda.

### Transferencias y solicitudes

Un Payment Entry de transferencia interna requiere las cuentas de origen y destino apropiadas. Payment Request solicita un pago y puede depender de correo o pasarela; no equivale a dinero recibido. Payment Order y Bank Clearance deben usarse dentro del procedimiento preparado, sin asumir ejecución bancaria automática.

## 22 Cierres suscripciones y cobros recurrentes

### Cierre de período

1. El encargado revisa borradores, pagos sin asignar, diferencias bancarias y movimientos pendientes.
2. Concilia mayor, cuentas por cobrar y pagar, balance, resultados e inventario para el mismo corte.
3. Genera y verifica un respaldo antes del cierre.
4. Si corresponde, prepara Period Closing Voucher y revisa cuentas y período antes de confirmar. No lo ejecutes como ejercicio sobre movimientos que quieras conservar abiertos.
5. Comprueba los reportes posteriores y restricciones del período.

### Suscripciones

Subscription Plan define condiciones de un plan y Subscription relaciona tercero, fechas y facturación. Configura primero un caso ficticio y verifica calendario, artículos, impuestos y documento generado. Process Subscription es una herramienta de procesamiento; no la ejecutes repetidamente para intentar acelerar facturas sin revisar duplicados.

### Repetición y diferidos

Auto Repeat puede crear documentos periódicos según plantilla y calendario. Process Deferred Accounting procesa importes diferidos conforme a la configuración contable. El encargado debe ensayar una sola ejecución y verificar sus asientos y referencias. Que una regla esté guardada no demuestra que se ejecutará mientras la computadora está apagada.

### Cobranza y estados de cuenta

Dunning y Dunning Type permiten gestionar avisos según las condiciones preparadas. Process Statement Of Accounts genera estados de cuenta según sus opciones. Antes de compartirlos, revisa destinatario, corte y saldos. En el entorno actual no debe darse por enviado un mensaje externo solo porque se creó una solicitud o tarea.

> Repost Accounting Ledger, Repost Payment Ledger, Unreconcile Payment y las herramientas de cierre masivo son de soporte contable. Su presencia en el catálogo no significa que deban ejecutarse durante la operación diaria.

## 23 Activos fijos y mantenimiento

### Registrar un activo

1. El encargado prepara Asset Category, cuentas, métodos y ubicaciones.
2. Busca Asset y relaciona el artículo y documento de adquisición cuando el flujo lo requiera.
3. Completa fechas, costo, ubicación, responsable y datos de depreciación aprobados.
4. Guarda y confirma según el formulario. Verifica la ficha y el programa de depreciación antes de cualquier contabilización.

### Traslados y reparaciones

Asset Movement registra cambios de ubicación o custodia. Selecciona activo, origen, destino, fecha y responsable; revisa y confirma. Asset Repair documenta reparaciones y sus costos según el procedimiento. Cambiar la ubicación en una nota informal no sustituye el movimiento aprobado.

### Mantenimiento preventivo

1. Configura Asset Maintenance Team y el plan de Asset Maintenance con tareas, responsables y frecuencias.
2. Revisa Asset Maintenance Log para las intervenciones programadas.
3. Registra fecha real y resultado de cada trabajo. No lo marques completado sin realizarlo.
4. Para mantenimiento vendido a clientes, revisa Maintenance Schedule y Maintenance Visit, vinculando tercero, artículos y visitas según el flujo.

### Depreciación y cambios de valor

Asset Depreciation Schedule muestra el calendario. Asset Value Adjustment y Asset Capitalization cambian importes y pueden afectar contabilidad; deben prepararse y validarse por el encargado. Comprueba los asientos resultantes y no uses una reparación o ajuste para modificar el costo sin soporte.

> Los activos, sus métodos y las reglas de depreciación no están certificados para uso fiscal local en este prototipo. La capacitación debe hacerse con activos ficticios en el entorno de prueba.

## 24 Empleados estructura y ciclo laboral

### Dar de alta un empleado ficticio

1. Busca Employee. Registra nombre, empresa y estado de la práctica.
2. Completa fecha de ingreso, departamento, puesto y demás campos obligatorios.
3. El responsable revisa si debe asociarse un User y qué acceso tendrá. La ficha de empleado y la cuenta de acceso no son lo mismo.
4. Guarda y comprueba la ficha y su posición en organizational-chart o employee-profile cuando esas páginas estén disponibles para el usuario.

### Preparar la estructura

Department, Designation, Branch, Employment Type, Employee Grade y Employee Group organizan personas y reglas. Holiday List y sus asignaciones definen días no laborables. Usa los calendarios y grupos aprobados antes de procesar asistencia, permisos o salario.

### Incorporación y salida

Employee Onboarding y sus plantillas organizan tareas de ingreso; asigna responsables y revisa pendientes. Employee Separation y sus plantillas organizan la salida. Exit Interview registra la entrevista y Full and Final Statement reúne conceptos según el flujo preparado. No desactives accesos ni liquides saldos sin la autorización correspondiente.

### Cambios de puesto y datos sensibles

Employee Transfer y Employee Promotion documentan cambios con fechas y propiedades definidas. Bank Details Change Request organiza solicitudes de cambio bancario; revisa identidad y aprobación antes de aplicar datos. No incluyas información personal real en ejercicios ni compartas fichas completas por chat.

### Vehículos y solicitudes

Vehicle, Driver, Vehicle Log, Asset Request y Travel Request cubren recursos o solicitudes relacionadas. Registra propósito, fechas y responsable; sigue las aprobaciones configuradas. Crear una solicitud no implica que el gasto, vehículo o activo ya esté autorizado.

## 25 Turnos marcaciones y asistencia

### Preparar turnos

1. El encargado configura Shift Type con horarios y reglas, y Shift Location si corresponde.
2. Asigna el turno por Shift Assignment o utiliza Shift Assignment Tool con alcance revisado.
3. Para calendarios repetidos utiliza Shift Schedule y Shift Schedule Assignment cuando estén preparados.
4. Comprueba empleado, vigencia y horario antes de generar asistencia.

### Registrar marcaciones

Employee Checkin guarda eventos de entrada o salida. Revisa empleado, fecha y hora, tipo de registro y turno relacionado cuando aplique. Un registro de marcación no demuestra por sí solo una asistencia consolidada; las reglas de turno y procesamiento determinan su efecto.

### Registrar o solicitar asistencia

1. Busca Attendance para registrar la asistencia autorizada del día.
2. Selecciona empleado, fecha, estado y turno cuando lo solicite el formulario.
3. Verifica que no exista ya otro registro para el mismo caso.
4. Guarda y confirma si corresponde. Consulta el reporte de asistencia para comprobar el resultado.
5. Attendance Request permite solicitar una regularización según el flujo aprobado; no reemplaces sin revisión registros existentes.

### Herramientas masivas y horas extra

Employee Attendance Tool permite trabajar sobre varios empleados. Antes de aplicar, revisa fecha, selección y duplicados con el encargado. Overtime Type y Overtime Slip organizan horas extra cuando esa configuración existe; registra tiempos y aprobación, sin asumir una tasa legal incorporada.

> No cambies horarios, reglas de tardanza o días laborables para hacer que un cálculo coincida. Primero identifica si el dato de origen, el turno o la regla requieren corrección. La asistencia automática y sus efectos en nómina necesitan pruebas separadas.

## 26 Vacaciones permisos y ausencias

### Configurar el derecho y el período

El encargado prepara Leave Type, Leave Period, Leave Policy y Leave Policy Assignment. Leave Allocation asigna días según la política aprobada; no equivale a una solicitud de vacaciones. Holiday List, Leave Block List y reglas de aprobación pueden afectar el cómputo.

### Solicitar una ausencia

1. Busca Leave Application y selecciona el empleado de prueba y tipo de permiso.
2. Indica fechas de inicio y fin, medio día si aplica y motivo.
3. Revisa los días calculados y el saldo que muestre el formulario.
4. Guarda y sigue el flujo de aprobación disponible. Según la configuración, una acción de workflow puede sustituir un botón general de confirmación.
5. Comprueba estado final y saldo en los reportes de permisos. No interpretes un borrador como permiso aprobado.

### Aprobar y revisar

El aprobador verifica fechas, calendario, cobertura y saldo antes de aceptar o rechazar. Si la solicitud cambia, debe revisarse de nuevo. Leave Ledger Entry es un registro derivado: consúltalo para rastrear movimientos, sin editarlo directamente.

### Compensación ajustes y monetización

Compensatory Leave Request gestiona solicitudes por compensación cuando la política lo permite. Leave Adjustment modifica saldos con motivo y autorización. Leave Encashment procesa conceptos de monetización según configuración. Estas opciones pueden afectar importes; no utilices ninguna como sustituto de revisar una solicitud o asignación errónea.

### Revisión del equipo

Usa los reportes de HR del catálogo con empleado, departamento y período cuando existan esos filtros. Verifica que el resultado corresponda a documentos aprobados, no solo solicitudes presentadas.

## 27 Reclutamiento formación y desempeño

### Abrir una vacante

1. Prepara Staffing Plan y Job Requisition si la organización usa ese proceso.
2. Registra Job Opening con puesto, departamento, fechas y requisitos aprobados.
3. Registra cada candidato ficticio en Job Applicant y su fuente.
4. Actualiza estados después de cada revisión; publicar una vacante externamente requiere un canal habilitado y no se prueba por guardarla.

### Entrevistas y oferta

Interview Type define tipos y criterios de entrevista. Crea Interview con candidato y participantes, y registra Interview Feedback según los permisos. Para una contratación aprobada, prepara Job Offer y sus términos; revisa antes de confirmar. Appointment Letter y sus plantillas ayudan a emitir la comunicación correspondiente. La creación final de Employee debe evitar duplicar una persona ya existente.

### Formación

1. Crea Training Program y Training Event con contenido, fecha, instructor y participantes.
2. Registra asistencia o resultado en los documentos ofrecidos por el flujo.
3. Completa Training Feedback y Training Result con evaluaciones de práctica.
4. Revisa Employee Skill Map y Skill cuando el responsable gestione competencias.

### Evaluación del desempeño

Prepara Appraisal Cycle, Appraisal Template, KRA, Goal y criterios de feedback. Crea Appraisal para el empleado y período correctos; registra objetivos y puntuaciones con evidencias. Employee Performance Feedback recoge valoraciones según permisos. Revisa y cierra el proceso con el responsable; no modifiques puntuaciones ajenas para completar una pantalla.

### Quejas y referencias

Employee Grievance y Grievance Type organizan incidencias laborales confidenciales. Employee Referral registra referencias de candidatos. Restringe estos datos al personal autorizado; las prácticas deben usar casos inventados.

## 28 Gastos anticipos y viajes

### Solicitar un anticipo de empleado

1. Busca Employee Advance e indica empleado, empresa, propósito, fecha e importe ficticio.
2. Adjunta el soporte de práctica si el procedimiento lo requiere.
3. Guarda y sigue la revisión y confirmación configuradas.
4. El responsable registra el desembolso por el mecanismo contable que corresponda. Una solicitud confirmada no demuestra salida de dinero.

### Presentar una rendición

1. Busca Expense Claim. Selecciona empleado y empresa.
2. Agrega líneas con fecha, Expense Claim Type, descripción e importe, y adjunta comprobantes ficticios.
3. Vincula anticipos disponibles cuando el proceso lo permita y revisa el total reconocido.
4. Envía a revisión. El aprobador verifica importes aceptados, rechazados y cuentas antes de confirmar.
5. El responsable registra el reembolso o compensación y comprueba la liquidación del anticipo. No dupliques el pago como gasto y como devolución independiente.

### Viajes y vehículo

Travel Request y Purpose of Travel registran la solicitud de viaje y su finalidad. Indica fechas, destinos, costos estimados y responsable. Vehicle Log conserva consumos o servicios del vehículo según configuración; comprueba kilometraje y fechas antes de guardar. La autorización de viaje y la rendición de gastos son documentos diferentes.

### Revisar pendientes

Consulta los reportes de gastos y anticipos del catálogo por empleado y período. Diferencia importe solicitado, aprobado, pagado y pendiente. Si no coinciden, revisa documentos relacionados antes de crear otra rendición.

## 29 Nómina estructuras y recibos

### Preparar los componentes

Salary Component define un concepto de ingreso o deducción. Salary Structure reúne componentes y fórmulas; Salary Structure Assignment vincula estructura, empleado y vigencia. Payroll Period y Payroll Settings definen parámetros. El encargado debe validar bases, días, fórmulas, precisión y cuentas con un profesional competente.

### Ensayo de un recibo

1. Comprueba empleado, empresa, calendario, estructura asignada y período de prueba.
2. Crea Salary Slip para ese empleado y fechas.
3. Revisa días, asistencia o ausencias usadas, ingresos, deducciones y neto.
4. Guarda y deja que RRHH revise cada concepto. Confirma únicamente después de aprobar el cálculo.
5. Consulta el recibo y los reportes de nómina para comprobar el resultado. Confirmar un recibo no demuestra pago bancario.

### Nómina de un grupo

Payroll Entry organiza la selección de empleados y el período. Revisa filtros, lista y posibles recibos existentes antes de crear nuevos. Utiliza las acciones de generación y confirmación que ofrezca el flujo; verifica los documentos creados y su contabilidad antes de preparar el pago. No repitas una generación masiva sin revisar qué ya existe.

### Novedades salariales

Additional Salary, Employee Incentive, Arrear, Salary Withholding, Retention Bonus y Payroll Correction cubren novedades según las reglas de cada formulario. Indica empleado, período, concepto, motivo e importe aprobado. Comprueba que el recibo los incorpore una sola vez.

### Impuestos y beneficios

Income Tax Slab, Employee Tax Exemption Declaration, Employee Benefit Application, Employee Benefit Claim, Gratuity y sus reglas son herramientas configurables. No representan por sí solas INSS, IR, prestaciones ni legislación nicaragüense. El único caso de nómina probado fue ficticio; este manual no habilita pagar nómina real.

## 30 Fabricación recetas y planificación

### Preparar una receta de producción

1. Registra artículos terminados y materias primas con unidades coherentes.
2. Busca BOM / Lista de materiales e indica producto y cantidad base.
3. Agrega materiales y cantidades. Incluye operaciones y costos solo según la configuración aprobada.
4. Revisa pérdidas, subproductos y conversiones si aplican; guarda y confirma.
5. Usa bom-browser o bom-comparison-tool para revisar estructura o comparar recetas. No cambies una receta vigente sin evaluar órdenes relacionadas.

### Operaciones y recursos

Operation define actividades; Workstation y Workstation Type organizan recursos. Routing agrupa operaciones. Plant Floor y visual-plant-floor ofrecen contexto de planta cuando esa función está preparada. El responsable configura capacidad, tiempos y costos antes de programar.

### Planificar necesidades

Production Plan puede tomar demanda de pedidos o una selección aprobada de productos. Revisa cantidades, fechas y disponibilidad antes de generar solicitudes u órdenes. Sales Forecast y Master Production Schedule son herramientas de previsión y planificación; sus cifras no sustituyen movimientos de inventario.

### Crear la orden

Desde el plan o directamente en Work Order, indica producto, BOM, cantidad, almacenes y fechas. Revisa materiales disponibles y operaciones. Guarda y confirma solo con la receta y el flujo validados en una copia de prueba.

> BOM Creator, BOM Update Tool y BOM Update Log ayudan con generación o mantenimiento. Las actualizaciones masivas no son una práctica del operador. Este módulo está instalado, pero no se ha certificado su recorrido completo en SQLite.

## 31 Ejecución de producción y subcontratación

### Ejecutar una orden de fabricación

1. Abre Work Order y revisa producto, receta, cantidad y almacenes.
2. Usa las acciones disponibles para transferir materiales al proceso cuando el flujo lo requiera. Revisa cada Stock Entry antes de confirmar.
3. Registra Job Card para operaciones, tiempos, cantidades y responsable según la orden.
4. Registra consumos y producto terminado mediante los documentos de fabricación que ofrezca el flujo.
5. Comprueba cantidades producidas, materiales consumidos, desperdicios, saldos y costos. Un Job Card terminado no demuestra por sí solo que el producto haya entrado al almacén.

### Paradas y seguimiento

Downtime Entry registra paradas con recurso, fechas y causa. Consulta los reportes de fabricación para comparar plan, ejecución y consumo. Si los tiempos o cantidades no coinciden, corrige el documento de origen autorizado antes de modificar costos.

### Preparar un trabajo subcontratado

Subcontracting BOM relaciona productos y materiales del proceso preparado. Purchase Order y Subcontracting Order se usan según el flujo configurado para el proveedor. Revisa propiedad de los materiales, cantidades, almacenes y servicios antes de enviar materiales de práctica.

### Recibir del subcontratista

1. Desde la orden correspondiente utiliza Subcontracting Receipt cuando proceda.
2. Comprueba producto recibido, materias primas consumidas, sobrantes y almacén.
3. Guarda y revisa con inventario y contabilidad antes de confirmar.
4. Vincula la facturación del proveedor mediante el recorrido aprobado y verifica que no se dupliquen entradas ni costos.

Subcontracting Inward Order cubre un recorrido distinto de subcontratación entrante. No lo uses como sustituto de la orden saliente. Este conjunto requiere un ensayo completo de compras, materiales, recepción y cuentas antes de su operación.

## 32 Proyectos tareas y horas

### Crear un proyecto

1. Busca Project e indica nombre ficticio, empresa, cliente si aplica y fechas.
2. Selecciona Project Type o una Project Template si están preparadas.
3. Define responsable y alcance; guarda y comprueba las tareas creadas por plantilla.
4. Actualiza el estado conforme al avance, conservando las referencias a ventas o compras cuando existan.

### Trabajar con tareas

Busca Task, vincula proyecto y describe el resultado esperado. Define responsable, fechas, prioridad y dependencias según el formulario. Asigna la tarea al usuario autorizado y registra comentarios o archivos de soporte. Un porcentaje escrito no demuestra entrega: verifica el trabajo antes de marcarla completada.

### Registrar horas

1. Busca Timesheet y selecciona empleado o usuario y empresa conforme al formulario.
2. Agrega líneas con Activity Type, proyecto, tarea, inicio y fin o duración.
3. Comprueba solapamientos, horas facturables y tarifas aprobadas.
4. Guarda, revisa y confirma si el flujo lo exige. Si corresponde facturar horas, crea la factura relacionada mediante la opción preparada y revisa las líneas transferidas.

### Costos y seguimiento

Activity Cost registra costos o tarifas por actividad según la configuración. Project Update documenta avances. Revisa reportes de horas, costos y rentabilidad con períodos coherentes. Un proyecto con ventas previstas no equivale a ingresos cobrados ni a rentabilidad final.

> Las plantillas ayudan a repetir tareas, pero no autorizan publicar información de clientes ni enviar comunicaciones externas. Comprueba permisos sobre archivos y comentarios del proyecto.

## 33 Calidad soporte y garantías

### Inspeccionar un producto

Quality Inspection Template define parámetros; Quality Inspection registra muestras y resultados vinculados al documento correspondiente. Selecciona plantilla, artículo, lote o serie y referencia, registra medidas y resultado, y somete a revisión. No marques aprobado un control solo para permitir una recepción.

### Gestionar una no conformidad

1. Busca Non Conformance y describe el incumplimiento ficticio con referencia y fecha.
2. Vincula Quality Procedure o criterios aplicables cuando lo solicite el formulario.
3. Registra Quality Action con responsable, acciones y plazo.
4. Revisa evidencias y eficacia antes de cerrar. Quality Review, Quality Meeting y Quality Goal apoyan el seguimiento; no sustituyen la corrección comprobada.

### Abrir un caso de soporte

1. Busca Issue y selecciona cliente o contacto si aplica.
2. Describe el problema, prioridad, tipo y referencia del producto o servicio.
3. Asigna responsable y registra comunicaciones o solución.
4. Actualiza estado solo cuando corresponda y verifica la conformidad del solicitante antes de darlo por resuelto.

### Niveles de servicio y garantías

Service Level Agreement define reglas de tiempos y prioridades; el encargado debe preparar calendarios y condiciones. Warranty Claim registra reclamaciones vinculadas al artículo o serie cuando corresponda. Comprueba fechas, alcance y documentos antes de aceptar una garantía.

### Solicitar comentarios

Quality Feedback Template y Quality Feedback recogen evaluaciones según los formularios preparados. El correo de soporte, las llamadas y la recepción automática de incidencias requieren servicios configurados; no se consideran operativos por aparecer en el menú.

## 34 Usuarios permisos y aprobaciones

### Crear y comprobar un usuario

1. El administrador busca User y crea una cuenta individual de prueba.
2. Define el tipo de acceso y asigna los roles mínimos del puesto mediante Role Profile o las opciones del formulario.
3. Configura las restricciones requeridas con User Permission y revisa empresa y documentos accesibles.
4. Prueba con esa cuenta que pueda realizar su tarea y que no pueda acceder a funciones ajenas. No uses Administrator como cuenta compartida.

### Revisar permisos

La página permission-manager y Role Permission for Page and Report permiten administrar accesos según sus herramientas. Permission Inspector ayuda a diagnosticar. Cambiar un permiso afecta a usuarios y documentos; el operador debe solicitar el ajuste y no modificarlo por su cuenta.

### Aprobaciones por workflow

1. El administrador define Workflow State, acciones y transiciones con responsables.
2. Crea Workflow para el tipo de documento y revisa cómo se relaciona cada estado con borrador, confirmado o cancelado.
3. Prueba el recorrido con usuarios distintos y documentos ficticios.
4. El operador usa únicamente las acciones ofrecidas en su estado actual. No cambia un campo de estado manualmente para simular aprobación.

### Compartir y auditar

Una asignación indica quién atiende un documento; compartirlo concede acceso según permisos. Comprueba destinatario y alcance antes de compartir. Version, Activity Log, Access Log y Audit Trail ayudan a revisar cambios o accesos registrados. No borres trazas para ocultar errores.

### Sesiones y seguridad

System Settings y Security Settings son responsabilidad del administrador. Usa una contraseña individual y cierra sesión en equipos compartidos. El manual y el inventario no contienen contraseñas, tokens ni datos reales.

## 35 Buscar organizar colaborar e imprimir

### Listas filtros y vistas

1. Abre una lista mediante la lupa y el tipo de documento.
2. Filtra por campos disponibles, revisa estado y abre el registro correcto.
3. Si tu usuario tiene permiso, ajusta columnas o guarda un List Filter para repetir una consulta.
4. Usa Calendar View o Kanban Board solo cuando el tipo de documento y la configuración los admitan. Cambiar de vista no confirma operaciones.

### Recordatorios y colaboración

ToDo registra pendientes y asignaciones. Event organiza eventos de calendario y Note guarda notas. En los formularios puedes encontrar comentarios, adjuntos y asignaciones. Indica siempre a qué documento se refiere la tarea y comprueba que el destinatario tenga acceso. Un comentario no reemplaza una aprobación ni un movimiento contable.

### Paneles

Dashboard, Dashboard Chart y Number Card presentan indicadores según su fuente y filtros. Revisa período, empresa y actualización antes de interpretarlos. El administrador prepara el panel; un número del tablero debe poder explicarse con sus documentos o reportes de origen.

### Impresión y formatos

Print Format, Letter Head, Print Heading, Print Style y Print Settings controlan la presentación. El encargado prepara y prueba los formatos con documentos ficticios. Antes de imprimir, comprueba empresa, destinatario, número, importes y páginas. Archivo > Imprimir usa la vista actual y no garantiza que sea el formato de factura.

### Archivos y privacidad

File registra adjuntos y su referencia. Utiliza datos ficticios y comprueba si un archivo es privado o público antes de adjuntarlo. No conviertas un adjunto en público para resolver un acceso sin revisar quién debe verlo. Las descargas y copias deben conservar el tratamiento confidencial que corresponda.

## 36 Importaciones exportaciones y personalización

### Importar datos de prueba

1. Coordina con el administrador un respaldo y un ensayo en un entorno separado.
2. Abre Data Import, elige el tipo permitido y descarga la plantilla que ofrezca el sistema.
3. Completa pocas filas ficticias con nombres y referencias existentes. Revisa si se crearán registros o actualizarán otros.
4. Carga, valida y revisa los errores antes de ejecutar. No repitas una importación sin consultar su resultado y Data Import Log.
5. Comprueba los registros creados, cantidades y referencias. Una importación no garantiza confirmación ni conciliación contable.

### Exportar

Usa la opción de exportación de la lista o Data Export, según permisos. Selecciona campos y filtros necesarios y revisa el contenido antes de compartir. Una exportación de datos no sustituye el respaldo completo de base, adjuntos y configuración.

### Personalizar formularios

Customize Form y Custom Field cambian la presentación o añaden campos; Property Setter y DocType Layout son herramientas de configuración. El administrador debe probar el efecto en formularios, permisos e impresión antes de distribuir cambios. No ocultes un campo necesario para evitar una validación.

### Scripts y construcción

Client Script, Server Script, DocType, Studio App y herramientas de Build permiten desarrollos o personalizaciones según permisos y habilitación. No son acciones para un operador. Requieren revisión técnica y pruebas; guardar un script puede ejecutar lógica con efectos sobre documentos.

### Acciones masivas

Bulk Update, Rename Tool, herramientas de transacciones masivas y Transaction Deletion Record pueden afectar muchos registros. No las uses para limpiar prácticas ni corregir un saldo. El administrador debe conocer el alcance y conservar trazas y datos según las reglas del proyecto.

## 37 Automatizaciones correo e integraciones

### Tareas automáticas

Assignment Rule distribuye documentos; Notification define avisos; Auto Repeat repite documentos; Reminder y Milestone ayudan a seguir fechas. El administrador configura condición, destinatario y frecuencia y prueba un caso ficticio. Una regla activa necesita sus servicios y no ejecuta tareas con el equipo apagado.

### Automatizaciones avanzadas

Automation Flow, Automation Event Subscription, Automation Settings y sus registros describen automatizaciones del framework. Define disparador, alcance y pasos solo con revisión técnica. Prueba idempotencia y resultado antes de activar tareas que puedan generar documentos. Automation Run y colas se consultan para diagnosticar; no se crean manualmente.

### Correo SMS y telefonía

Email Account, Email Domain, Email Template y Email Queue requieren una cuenta y conectividad. SMS Settings, SMS Center y las herramientas de Telephony requieren proveedores y configuración. El backend actual está aislado de internet, por lo que una cola o registro pendiente no demuestra entrega externa. Nunca incluyas claves de proveedor en capturas o manuales.

### Conectar servicios

Connected App, OAuth Client, OAuth Provider Settings, Webhook, Google Calendar, Google Contacts, LDAP Settings, Slack Webhook URL y Plaid Settings son configuraciones de integración. Los administradores deben definir alcance, permisos, credenciales y prueba de conexión. No actives opciones ni cambies la red del laboratorio para seguir este manual.

### Herramientas Flow e inteligencia artificial

Las definiciones Flow Provider, Flow Model, Flow Agent, Flow Tool, Flow Skill y Flow Knowledge Base aparecen en el inventario del framework. Necesitan habilitación, modelos, fuentes y configuración adicionales; no se ha certificado un asistente MELISA operativo. Los servicios externos no son accesibles desde la red actual. No subas datos ni credenciales para probarlos.

## 38 Sitio web portal y herramientas regionales

### Contenido web

Website Settings, Website Theme y Website Sidebar organizan la presentación. Web Page y Web Template definen contenido y plantillas; Help Category y Help Article organizan ayuda. El responsable prepara contenido ficticio, revisa su ruta y visibilidad y prueba la vista previa o página local disponible.

### Formularios públicos

1. El administrador define en Web Form el tipo de documento y los campos admitidos.
2. Revisa autenticación, permisos de lectura y escritura y visibilidad de los datos.
3. Prueba con registros ficticios en un entorno separado, verificando qué puede ver alguien sin sesión.
4. No publiques información real ni habilites acceso externo durante esta capacitación. La ventana Desktop restringe destinos y navegación; usa solo las vistas que permita.

### Portal y solicitudes de privacidad

Portal Settings configura acceso a recursos de portal según permisos. Personal Data Download Request y Personal Data Deletion Request son herramientas para solicitudes de privacidad, con efectos y requisitos propios. No las ejecutes para borrar prácticas ni prometas que eliminan todos los datos relacionados sin una revisión técnica y legal.

### Medición y comunicación

UTM Campaign, UTM Medium, UTM Source y reportes de vistas ayudan a clasificar origen o actividad cuando existe un sitio operativo. Guardar contenido en el servidor local no lo publica automáticamente en internet ni demuestra recepción de contactos externos.

### Funciones de otros países

El módulo Regional incluye definiciones como UAE VAT Settings, South Africa VAT Settings y Lower Deduction Certificate. Están vinculadas a contextos específicos y no representan cumplimiento nicaragüense. No configures un régimen extranjero para hacer pasar una validación local. Import Supplier Invoice y EDI requieren formato, proceso y pruebas específicos.

## 39 Reportes análisis y trazabilidad

### Ejecutar un reporte de cualquier módulo

1. Busca el nombre exacto incluido en el catálogo de reportes. Si no aparece, revisa permisos con el encargado.
2. Abre los filtros. Completa empresa, fechas, período y demás campos obligatorios que muestre ese reporte; no todos utilizan los mismos filtros.
3. Ejecuta o actualiza. Si se genera en segundo plano, espera el resultado de Prepared Report cuando el flujo lo indique.
4. Comprueba unidades, moneda, columnas y criterio de corte antes de interpretar.
5. Contrasta al menos un registro con su documento de origen y exporta o imprime solo lo autorizado.

### Qué consultar según la pregunta

- Ventas y CRM: pedidos pendientes, análisis de ventas, embudo, facturación y clientes.
- Compras: solicitudes, pedidos, recepciones, proveedores y costos.
- Stock: existencias, movimientos, antigüedad, lotes, series y disponibilidad.
- Contabilidad: mayor, balance, resultados, vencimientos, bancos y presupuesto.
- RRHH y nómina: asistencia, ausencias, gastos, estructuras y recibos.
- Fabricación: órdenes, necesidades, consumos, tiempos y recursos.
- Proyectos, calidad, activos y soporte: avance, intervenciones, resultados y casos.

### No confundir magnitudes

Pedido no es factura; factura no es cobro; importe facturado no es utilidad; existencia física no es disponibilidad después de reservas; salario calculado no es salario pagado. Un mismo documento puede aparecer en distintos reportes con criterios diferentes.

### Validación de este prototipo

La entrega 0.2.0 documenta cinco reportes adicionales conciliados en un caso ficticio: resultados, balance, cuentas por cobrar, cuentas por pagar y existencias. El inventario de 228 reportes registrados muestra disponibilidad de definiciones, no que todos funcionen correctamente con SQLite. Si uno falla, conserva filtros y mensaje y solicita diagnóstico sin modificar sus datos de origen.

## 40 Administración recuperación y límites

### Respaldar sin interrumpir una captura

Guarda formularios y coordina una pausa. Usa Archivo > Crear copia de seguridad, un nombre nuevo y destino autorizado; espera el mensaje de copia verificada. El respaldo contiene base, adjuntos y configuración sensible. No lo subas a Git ni lo compartas sin gestionar su protección.

### Recuperar un respaldo

La restauración corresponde a soporte. Debe realizarse en un sitio separado con versiones compatibles, comprobar integridad, adjuntos, acceso y saldos y conservar intacto el origen. El prototipo no incorpora en el menú una restauración general guiada para operadores. No reemplaces manualmente el archivo SQLite con el programa abierto.

### Diagnosticar servicios

El usuario puede informar el mensaje visible y la tarea. El administrador consulta el estado del proyecto melissa-desktop-lab y sus registros sin mostrar credenciales. Error Log, Scheduled Job Log, RQ Job, Integration Request y registros de importación ayudan a localizar fallos; no deben limpiarse para ocultarlos.

### Funciones que siguen fuera de la entrega completa

- Instalador autónomo para otro Windows sin Docker o WSL: pendiente.
- Instalación limpia y uso exhaustivo con Windows físicamente desconectado: pendiente.
- Concurrencia financiera, cortes abruptos, devoluciones y todos los módulos: validación pendiente.
- Localización tributaria y laboral nicaragüense: no certificada.
- Sincronización de bases entre computadoras y acceso remoto compartido: no forman parte de la primera entrega validada.

### Cuando no sepas qué tocar

Busca la función en el catálogo y revisa su patrón: documento confirmado, ficha, configuración, consulta generada o herramienta especializada. Si es del administrador, generado o no probado, pide acompañamiento. El objetivo de este manual es localizar y entender las funciones, sin convertir una herramienta instalada en una función certificada para producción.

## 41 Prácticas por puesto y comprobación final

### Ventas y caja

Con datos ficticios y catálogos preparados, recorre cliente > cotización > pedido > entrega > factura > cobro. Si se omiten documentos intermedios, el encargado debe definir cuándo y dónde se mueve inventario. Anota números, revisa cantidad e importe pendientes y comprueba que no haya doble cobro.

### Compras y almacén

Recorre solicitud > ofertas > pedido > recepción > factura > pago. Comprueba stock antes y después de una recepción parcial y compara lo recibido con lo facturado. No confirmes dos entradas de inventario por las mismas unidades.

### Administración y contabilidad

Revisa pagos asignados, bancos, mayor, cuentas por cobrar y pagar, resultados, balance y existencias para el mismo corte. Un encargado debe poder explicar al menos un saldo hasta su documento de origen y crear un respaldo verificado sin interrumpir capturas pendientes.

### RRHH y nómina

Recorre empleado ficticio > turno y asistencia > permiso > estructura asignada > recibo revisado. Verifica período, días y conceptos sin asumir cumplimiento legal. El pago y los datos bancarios deben mantenerse ficticios durante la práctica.

### Módulos especializados

Producción, proyectos, activos, calidad, soporte, automatizaciones y web requieren cada uno un escenario pequeño aprobado antes de usar herramientas masivas. Define resultado esperado, referencias y cómo consultar el efecto. Si un flujo falla en SQLite, conserva el error y solicita validación; no cambies lógica de negocio para completarlo.

### El equipo está listo para avanzar cuando

- Cada persona encuentra sus documentos y sabe distinguir borrador, confirmado y cancelado.
- Puede explicar qué acción mueve stock, cuál genera deuda y cuál registra dinero.
- Conoce qué campos debe revisar y cuándo pedir autorización.
- Comprueba el resultado sin repetir la operación y reporta fallos con referencias.
- Respeta permisos, privacidad y el uso exclusivo de datos ficticios en este prototipo.
