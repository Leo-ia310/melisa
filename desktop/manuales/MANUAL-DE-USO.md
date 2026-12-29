# Manual completo de uso de MELISA Desktop

Guía de capacitación para operadores · Versión 0.2.0

## 1 Empieza por aquí

Este manual enseña al personal a entrar a MELISA, encontrar opciones, registrar ventas y compras, consultar saldos y pedir ayuda. Está basado en el prototipo Desktop 0.2.0 y en la interfaz original de ERPNext.

> Capacitación: usa únicamente la empresa ficticia MELISA Desarrollo y datos inventados. Esta versión sigue en pruebas; no está autorizada para registrar operaciones reales ni emitir documentos fiscales.

### Tu primer día

1. Abre MELISA Desktop con doble clic en el acceso directo. Si no está, pide al encargado que abra Iniciar-Melissa-Desktop.bat desde la carpeta del proyecto.
2. Espera mientras se preparan los servicios. Si se abre Docker Desktop, déjalo funcionar. No abras varias veces el programa.
3. Si aparece el acceso, utiliza el usuario y la contraseña que te entregue el encargado. Si entra directamente, hay una sesión guardada.
4. Antes de capturar un documento, revisa que su campo Empresa sea MELISA Desarrollo. En las consultas selecciona también esa empresa.
5. Para practicar, empieza consultando una factura existente. Crear y confirmar documentos viene después de entender los botones de la apartado 3.

### Si te pierdes

Usa Archivo > Inicio en el menú superior de la ventana. Después utiliza la lupa de la barra lateral para buscar una opción. La aplicación mezcla nombres en español e inglés; este manual incluye los dos cuando hace falta.

No necesitas tocar Docker, la base de datos ni archivos del sistema para vender, comprar o consultar. Si la aplicación pide configuración que no conoces, guarda el borrador y avisa al encargado.

### Cómo usar este manual

Los números siguientes son apartados; usa el índice del PDF para encontrar sus páginas. La ampliación empieza en el apartado 11 y el catálogo completo está en los anexos A a F.

apartado 2: pantalla y buscador. apartado 3: botones y estados. apartado 4: clientes, proveedores y artículos. apartado 5: ventas y cobros. apartado 6: compras y pagos. apartado 7: inventario y reportes. apartado 8: respaldo y cierre. apartado 9: problemas frecuentes. apartado 10: práctica guiada y responsabilidades.

## 2 Reconoce la pantalla

Esta captura corresponde al entorno de prueba. La ubicación de algunos accesos cambia según el usuario, sus permisos y el módulo abierto.

![Pantalla de referencia de MELISA](../evidencias/desktop.png)

### Dónde tocar

- Lupa en la barra izquierda: abre la búsqueda. Escribe el nombre de la opción y elige el resultado correspondiente, por ejemplo Sales Invoice o Customer.
- Selector de módulo arriba a la izquierda: en la captura dice Configuración. Permite cambiar el espacio de trabajo; los iconos de la izquierda también dan acceso a módulos.
- Zona central: muestra accesos y contenido. Abajo aparecen Nueva Factura de Venta, Nueva Factura de Compra, New Payment Entry, New Customer y New Item.
- Círculo del usuario abajo a la izquierda: abre las opciones de tu sesión. El menú puede incluir cerrar sesión o Logout.
- Archivo, en el marco de la aplicación: contiene Inicio, Imprimir, Crear copia de seguridad y las opciones para salir. Es distinto del menú interno del ERP.

### Encontrar un documento existente

1. Busca el tipo de documento, por ejemplo Sales Invoice.
2. Abre la lista y usa los filtros disponibles: cliente, fecha o estado. Si conoces el número, búscalo.
3. Pulsa sobre el número o nombre del documento para abrirlo. Antes de cambiar algo, comprueba su cliente, importe y estado.

> Si un nombre en español no aparece, busca el nombre en inglés indicado en este manual. Si tampoco aparece, puede faltar permiso: pide ayuda; no cambies tu rol.

## 3 Entiende los botones antes de confirmar

### Nuevo o New

Abre un formulario vacío. Todavía no has registrado una operación. En algunos accesos aparece Añadir o Add.

### Guardar o Save

En facturas y pagos, guarda el documento como borrador. El borrador sirve para revisar y corregir; guardarlo no equivale a confirmarlo. En fichas como Cliente o Artículo, Guardar conserva directamente sus datos porque no tienen el mismo ciclo de confirmación.

### Enviar o Submit

Confirma documentos como facturas y pagos y puede generar movimientos contables o de inventario. Revisa todo antes de pulsarlo. La traducción puede variar. Si no estás seguro, deja el documento en borrador y pide revisión.

### Estados que debes reconocer

- Borrador / Draft: todavía pendiente de confirmar.
- Enviado / Submitted: confirmado. Una factura puede mostrar además Por pagar, Vencida, Pagada o un estado equivalente.
- Cancelado / Cancelled: el documento se anuló. No lo uses como comprobante vigente.
- Pendiente / Outstanding Amount: cantidad que falta cobrar o pagar. Es un importe, no un botón.

### Crear o Create

En un documento existente puede abrir opciones relacionadas, por ejemplo un pago. Verifica que estás creando el tipo de documento correcto. Una factura y su cobro son registros distintos.

### Cancelar y eliminar

Cancelar una factura confirmada puede revertir movimientos y afectar documentos relacionados. Eliminar un borrador también puede borrar trabajo. Estas acciones deben quedar a cargo del responsable autorizado; no las uses para probar qué hacen.

> Si una pantalla tarda después de Guardar o Enviar, no repitas el clic. Abre la lista y comprueba si el documento ya existe antes de intentar otra vez.

### Revisión de diez segundos

Comprueba Empresa, fecha, cliente o proveedor, moneda, artículos, cantidades, precios, almacén cuando aplique y total. En un pago, revisa además la cuenta de caja o banco y la factura relacionada.

## 4 Prepara clientes proveedores y artículos

Antes de crear una ficha, búscala. Dos nombres parecidos pueden ser el mismo cliente o producto. Si el catálogo ya está preparado, selecciona sus registros y evita crear otros.

### Cliente o Customer

1. Busca Customer o utiliza New Customer en Inicio.
2. Pulsa Nuevo. Escribe un nombre ficticio fácil de identificar, por ejemplo CAPACITACION Cliente Ana.
3. Elige el tipo de cliente y completa los campos obligatorios que muestre la pantalla. Usa el grupo y territorio indicados por el encargado.
4. Guarda. Comprueba que el nombre quedó correcto y que puedes encontrarlo en la lista.

### Proveedor o Supplier

1. Busca Supplier y pulsa Nuevo.
2. Escribe un nombre ficticio, por ejemplo CAPACITACION Proveedor Norte.
3. Completa tipo y grupo de proveedor según las opciones aprobadas. Guarda y verifica la ficha.

### Artículo o Item

1. Busca Item o utiliza New Item. Antes, comprueba si el producto ya existe por código o nombre.
2. Si necesitas uno nuevo, indica un código único, nombre, grupo y unidad de medida. Ejemplo ficticio: CAP-001, Cuaderno de capacitación.
3. La opción de mantener existencias determina si el artículo lleva inventario. Pide al encargado que la defina; no la cambies para resolver errores.
4. Guarda. El precio que se usará debe revisarse también en cada factura.

> Si faltan grupo, unidad, almacén, lista de precios o cuentas predeterminadas, detente y pide al encargado que los configure. No inventes cuentas contables ni cambies moneda para poder continuar.

### Datos que debe preparar el encargado

Empresa, ejercicio contable, almacenes, cuentas de caja y banco, listas de precios en NIO, impuestos y permisos. El operador usa esta configuración; no necesita crearla durante una venta.

En esta instalación se trabaja con MELISA Desarrollo. Las cuentas y almacenes concretos deben ser los de esa empresa; no selecciones uno solo porque aparece primero.

## 5 Registra una venta y su cobro

### Primero crea la factura

1. Abre Nueva Factura de Venta o busca Sales Invoice y pulsa Nuevo.
2. Selecciona MELISA Desarrollo, el cliente y las fechas requeridas. Comprueba que la moneda sea NIO.
3. En Artículos / Items, añade el código del producto. Revisa cantidad y precio unitario. Abre la fila si necesitas ver sus detalles.
4. Si es una venta que debe descontar existencias, pide al encargado confirmar el flujo. Usa Actualizar existencias / Update Stock y el almacén correcto solamente cuando el inventario no se haya registrado ya mediante una entrega.
5. Revisa descuentos, impuestos y total. No cambies impuestos para forzar un resultado. Guarda el borrador.
6. Con la revisión del responsable, pulsa Enviar / Submit. Anota el número de factura y comprueba el estado.

### Después registra el dinero recibido

1. Abre la factura confirmada. Revisa cuánto está pendiente. Si se usó un flujo de venta con pago inmediato o POS, verifica primero si el cobro ya quedó registrado.
2. Busca en Crear / Create la opción Pago / Payment. El nombre puede variar. Si no está disponible, pide ayuda antes de crear un pago independiente.
3. Comprueba que el tipo sea Recibir / Receive, que el cliente sea correcto y que la referencia sea esa factura.
4. Selecciona la caja o banco autorizado. Indica el importe realmente recibido y revisa el importe asignado a la factura en Referencias / References.
5. Guarda, revisa y confirma el pago. Vuelve a la factura y actualiza la vista para comprobar el saldo pendiente.

> Ejemplo ficticio sin impuestos ni descuentos: una factura de C$300 con un cobro de C$100 debe dejar C$200 pendientes. Nunca registres C$300 si solo recibiste C$100.

### Imprimir

Abre la factura y usa su vista de impresión si está disponible; revisa el formato antes de imprimir o descargar PDF. Archivo > Imprimir imprime la vista actual. Para una copia PDF puedes elegir Guardar como PDF en el diálogo de impresión, si Windows ofrece esa opción. Los documentos de prueba no tienen validez fiscal.

## 6 Registra una compra y su pago

### Primero registra la factura del proveedor

1. Abre Nueva Factura de Compra o busca Purchase Invoice y pulsa Nuevo.
2. Selecciona MELISA Desarrollo y el proveedor. Revisa fecha, vencimiento y moneda NIO. Completa la referencia del comprobante del proveedor cuando corresponda.
3. Agrega artículos, cantidades y costos. Comprueba que la unidad y el almacén correspondan a lo recibido.
4. Si la factura debe registrar también la entrada de inventario, utiliza Actualizar existencias / Update Stock solo en el flujo aprobado. Si ya existe una recepción de compra que movió el inventario, pide al encargado vincularla correctamente.
5. Revisa impuestos, descuentos y total. Guarda el borrador y, después de revisarlo, confirma con Enviar / Submit.
6. Conserva el número del documento. Una factura de compra confirmada no significa por sí sola que el proveedor ya esté pagado.

### Después registra el dinero entregado

1. Abre la factura confirmada y revisa el saldo pendiente. Comprueba antes si ya tiene pagos relacionados.
2. Desde Crear / Create, abre Pago / Payment, si tu usuario tiene esa opción.
3. Verifica que el tipo sea Pagar / Pay, que el proveedor sea correcto y que la factura figure en Referencias / References.
4. Selecciona la caja o banco autorizado de donde sale el dinero. Indica el monto real y revisa cuánto se asigna a la factura.
5. Guarda, revisa y confirma el pago. Regresa a la factura y comprueba que el pendiente disminuyó según lo pagado.

> Ejemplo ficticio sin impuestos ni descuentos: comprar 10 unidades a C$100 da una factura de C$1,000. Pagar C$400 deja C$600 pendientes.

### Evita duplicar existencias o pagos

Una recepción, una entrega y una factura pueden pertenecer a la misma operación. No captures dos entradas o salidas independientes por el mismo movimiento. Si hay un documento previo, consulta cómo enlazarlo. Si el pago ya aparece relacionado, no crees otro para hacer desaparecer un saldo sin revisar.

## 7 Consulta inventario y reportes

Para consultar no necesitas crear ni confirmar documentos. Utiliza siempre la misma empresa y el mismo período cuando compares resultados.

### Qué hay en el almacén

1. Busca Stock Balance, que puede aparecer como Balance de existencias o Saldo de existencias.
2. Selecciona MELISA Desarrollo, el rango de fechas y, si corresponde, el almacén y artículo.
3. Ejecuta o actualiza el reporte. Revisa la cantidad final y la unidad de medida.
4. Si una cifra no coincide, compara las fechas, el almacén y los documentos confirmados. No hagas un ajuste de inventario para ocultar la diferencia.

### Qué te deben los clientes

Busca Accounts Receivable / Cuentas por cobrar. Selecciona empresa, fecha de corte y cliente si lo necesitas. Revisa el importe pendiente y las facturas que lo componen. Si esperabas saldo cero, verifica que el cobro esté confirmado y asignado a la factura correcta.

### Qué debes a los proveedores

Busca Accounts Payable / Cuentas por pagar. Aplica empresa y fecha de corte. Un pago en borrador o sin asignación correcta puede no reducir el pendiente esperado.

### Reportes para el encargado contable

- General Ledger / Libro mayor: movimientos de cuentas y documentos relacionados.
- Profit and Loss Statement / Estado de resultados o Pérdidas y ganancias: ingresos, gastos y resultado del período.
- Balance Sheet / Balance general: activos, pasivos y patrimonio a la fecha o período seleccionado.

### Si el reporte parece vacío

Revisa primero empresa, fechas, filtros y estado de los documentos. Quita filtros que no necesitas y vuelve a ejecutar. Si aparece un error técnico, guarda una captura del mensaje para soporte; no modifiques cuentas ni vuelvas a registrar operaciones.

> Los reportes reflejan los datos y filtros del sistema. El encargado debe conciliarlos antes de usarlos para decisiones o declaraciones. Las pruebas del prototipo no certifican cumplimiento fiscal nicaragüense.

## 8 Respalda y termina la jornada

### Antes de salir

1. Termina la operación en curso y guarda los formularios pendientes. Anota los números de documentos que requieran revisión.
2. Revisa los cobros y pagos del día y avisa al encargado si hay importes que no coinciden.
3. Si el equipo es compartido, cierra tu sesión desde el menú del usuario cuando termines. Cerrar la ventana por sí solo puede conservar la sesión.

### Crear una copia de seguridad

Esta tarea debe coordinarla el encargado. Durante el respaldo, la aplicación suspende temporalmente servicios para obtener una copia consistente.

1. Avisa a quienes estén usando el sistema y guarda todos los formularios.
2. En el menú superior de la ventana selecciona Archivo > Crear copia de seguridad.
3. Elige la carpeta autorizada y un nombre nuevo. El programa no sobrescribe un respaldo existente.
4. Espera el mensaje de que la copia se guardó y verificó correctamente. No cierres el programa durante el proceso.
5. Anota dónde quedó el respaldo y comprueba que el archivo exista. Si aparece un error, no lo des por terminado: avisa al encargado.

> El respaldo incluye información sensible. No lo envíes por chats ni lo subas al repositorio. Sus permisos están restringidos al usuario de Windows que lo exportó y SYSTEM; no se afirma que esté cifrado. Si se llevará a otro equipo, soporte debe gestionar el acceso y probar la restauración.

### Salir y detener los servicios

Para apagar el entorno al terminar la jornada, usa Archivo > Detener servicios de escritorio y salir y espera a que cierre. Archivo > Salir cierra la ventana y detiene los servicios iniciados por esa instancia; los que ya estaban activos pueden seguir funcionando.

No cierres Docker a la fuerza ni apagues Windows mientras se guarda un documento o se crea un respaldo. La restauración de una copia corresponde a soporte y debe ensayarse en una instalación separada; copiar un archivo de respaldo sobre la base no es un procedimiento de recuperación.

## 9 Qué hacer cuando algo falla

### El programa tarda en abrir

Deja que termine de iniciar los servicios. El primer arranque puede tardar más si Docker estaba apagado. Evita abrir varias instancias. Si aparece un error o no avanza, envía al encargado el mensaje visible y qué estabas haciendo.

### No veo una opción o un botón

Usa la lupa y prueba su nombre en inglés. Comprueba que estás en el tipo de documento correcto. Si sigue sin aparecer, puede ser un permiso o un estado del documento: pide revisión. No uses una cuenta ajena.

### Hay campos obligatorios

Lee los nombres que señala el aviso y completa los datos que conozcas. Si pide cuentas, impuestos, centro de costo o configuración desconocida, guarda el borrador y consulta. No escribas valores al azar.

### El precio o el total no coincide

Revisa cantidad, unidad, precio, moneda, descuentos e impuestos antes de confirmar. Si ya está confirmado, solicita corrección al encargado; no crees otra factura para compensar por tu cuenta.

### Registré un dato mal o hice doble clic

Busca el documento en la lista y revisa su número y estado. Si es borrador, corrígelo si tienes permiso. Si está confirmado o aparecen dos operaciones, informa los números y detente. El encargado decidirá la cancelación, devolución o corrección apropiada.

### Se cortó la luz o cerró el programa

Abre nuevamente MELISA y consulta si la operación quedó registrada. Comprueba estado e importe antes de repetirla. Si no puedes verificarlo, pide ayuda; no supongas que falló solo porque la pantalla se cerró.

### Qué enviar a soporte

- La tarea: por ejemplo, estaba guardando una factura de venta.
- El número del documento y su estado, si ya existe.
- El texto exacto del error, la hora aproximada y los pasos previos.
- Una captura recortada al problema, sin contraseñas, datos personales ni información bancaria.

> No borres bases de datos, volúmenes Docker ni carpetas para intentar arreglar el sistema. No reinstales ni ejecutes scripts de pruebas por tu cuenta.

## 10 Practica con acompañamiento

Haz este ejercicio solo cuando el encargado haya preparado artículos, almacenes, precios y cuentas de prueba. Usa documentos nuevos identificados con CAPACITACION. El ejercicio sí crea movimientos; no lo repitas sin revisar lo ya registrado.

### Recorrido de práctica

1. Entra a MELISA y encuentra una factura existente. Identifica empresa, cliente, número, estado y total sin modificarla.
2. Crea un cliente ficticio solo si no existe. Luego prepara una factura de venta en borrador y deja que el encargado la revise.
3. En el ejemplo, usa un artículo de prueba con existencias suficientes y sin impuestos ni descuentos: 2 unidades a C$150 dan C$300. El encargado debe haber aprobado esa configuración; no cambies impuestos existentes para imitar el ejemplo.
4. Confirma una sola vez. Copia el número y consulta de nuevo el documento desde la lista.
5. Registra un cobro ficticio de C$100 en la caja de prueba indicada. Comprueba que la factura quede con C$200 pendientes.
6. Consulta Cuentas por cobrar con la empresa y fecha correctas. Encuentra la factura y explica su saldo.
7. Pide al encargado practicar después una compra y su pago, usando el mismo criterio de revisión. No ajustes existencias para preparar el ejercicio por tu cuenta.

### Quién hace cada cosa

- Operador de ventas: clientes, borradores de venta, confirmaciones y cobros únicamente según los permisos y la revisión acordados.
- Operador de compras: proveedores, compras y pagos según autorización.
- Encargado contable: cuentas, impuestos, conciliaciones, revisión de reportes y correcciones de documentos confirmados.
- Administrador o soporte: usuarios, roles, configuración técnica, respaldos y restauración. No compartas Administrator como usuario cotidiano del equipo.

### Recursos humanos y nómina

Employee / Empleado, Salary Slip / Recibo de salario y Payroll Entry / Entrada de nómina pertenecen a RRHH. Un responsable debe preparar empleados, contratos, estructuras y períodos. El prototipo probó un caso de nómina ficticio; esta guía no autoriza calcular ni pagar una nómina real ni certifica retenciones o prestaciones locales.

> Antes de trabajar sin ayuda, cada persona debe poder encontrar un documento, distinguir borrador de confirmado, explicar la diferencia entre factura y pago, revisar un saldo y reportar un error sin repetir la operación.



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


## Anexo A Cómo usar el catálogo

Los patrones siguientes indican una forma de acceso y revisión según metadatos estándar. No describen por sí solos todos los efectos de una herramienta ni sustituyen su procedimiento de módulo. Las configuraciones efectivas, permisos y campos condicionales pueden cambiar el recorrido.

### FICHA
Busca el nombre exacto; abre un registro o Nuevo si está autorizado, completa los campos y guarda. Si ofrece acciones, usa la guía del módulo antes de ejecutarlas. Guardar puede activar reglas o automatizaciones.

### CONFIRMA
Busca el nombre exacto; crea o abre el borrador, completa y revisa campos, guarda y solicita revisión antes de Enviar / Submit. Comprueba su efecto en los documentos relacionados; no repitas la confirmación.

### AJUSTE
El administrador busca la configuración, revisa valores actuales, prepara un ensayo y guarda solo cambios aprobados. Una configuración puede alterar procesos o activar servicios.

### CONSULTA
Abre o filtra registros existentes y sigue su documento origen. No crees, edites ni elimines filas para cambiar un saldo o un estado. Solicita a soporte el diagnóstico o reprocesamiento apropiado.

### ESPECIAL
Herramienta de administración o proceso especializado. Revisa la guía del módulo, alcance, permisos y respaldo; ensaya con soporte antes de ejecutar. No es una operación cotidiana del operador.

### FILA
Se completa desde la tabla del documento padre. Abre el padre, añade o edita la fila, revisa sus columnas y guarda el padre; su efecto depende de la confirmación y reglas del documento padre.

## Anexo B Todos los formularios principales

Se incluyen los 599 tipos principales registrados. Están ordenados por aplicación y módulo. Algunas herramientas son especializadas o generan registros automáticamente; sigue su patrón y la guía del módulo. Ninguna entrada se marca como validada solo por estar instalada.

### erpnext / Contabilidad y pagos

#### Account / Cuenta contable
Patrón: FICHA. Campos: Account Name [obligatorio]; Company [obligatorio]; Parent Account [obligatorio]; Account Number.

#### Account Category
Patrón: FICHA. Campos: Account Category Name [obligatorio]; Description; Root Type.

#### Account Closing Balance
Patrón: CONSULTA. Campos: Closing Date; Account; Cost Center; Debit Amount.

#### Accounting Dimension
Patrón: FICHA. Campos: Reference Document Type [obligatorio]; Dimension Name; Dimension Defaults.

#### Accounting Dimension Filter
Patrón: FICHA. Campos: Accounting Dimension [obligatorio]; Allow Or Restrict Dimension [obligatorio]; Applicable On Account [obligatorio]; Company [obligatorio].

#### Accounting Period / Período contable
Patrón: FICHA. Campos: Period Name [obligatorio]; Start Date [obligatorio]; End Date [obligatorio]; Company [obligatorio].

#### Accounts Settings / Configuración contable
Patrón: AJUSTE. Campos: Determine Address Tax Category from; Role allowed to bypass credit limit; Check Supplier invoice number uniqueness; Unlink Payment on cancellation of invoice.

#### Advance Payment Ledger Entry
Patrón: CONSULTA. Campos: Voucher Type; Voucher No; Against Voucher Type; Against Voucher No.

#### Bank / Banco
Patrón: FICHA. Campos: Bank Name [obligatorio]; SWIFT number; Website; Bank Transaction Mapping.

#### Bank Account / Cuenta bancaria
Patrón: FICHA. Campos: Account Name [obligatorio]; Bank [obligatorio]; Company Account; Account Type.

#### Bank Account Balance
Patrón: FICHA. Campos: Bank Account [obligatorio]; Date [obligatorio]; Balance [obligatorio].

#### Bank Account Subtype
Patrón: FICHA. Campos: Account Subtype.

#### Bank Account Type
Patrón: FICHA. Campos: Account Type.

#### Bank Clearance
Patrón: CONSULTA. Campos: Account [obligatorio]; From Date [obligatorio]; To Date [obligatorio]; Bank Account.

#### Bank Guarantee
Patrón: CONFIRMA. Campos: Bank Guarantee Type [obligatorio]; Amount [obligatorio]; Start Date [obligatorio]; Reference Document Type.

#### Bank Reconciliation Tool / Conciliación bancaria
Patrón: AJUSTE. Campos: Company; Bank Account; From Date; To Date.

#### Bank Statement Import / Importación de estado bancario
Patrón: FICHA. Campos: Company [obligatorio]; Bank Account [obligatorio]; Import File; Show Failed Logs.

#### Bank Statement Import Log
Patrón: CONSULTA. Campos: Bank Account [obligatorio]; File [obligatorio]; Closing Balance; Column Mapping.

#### Bank Transaction / Transacción bancaria
Patrón: CONFIRMA. Campos: Series [obligatorio]; Date; Status; Bank Account.

#### Bank Transaction Rule
Patrón: FICHA. Campos: Rule Name [obligatorio]; Transaction Type [obligatorio]; Description Rules [obligatorio]; Classify As [obligatorio].

#### Bisect Accounting Statements
Patrón: CONSULTA. Campos: From Date; To Date; Algorithm; Current Node.

#### Bisect Nodes
Patrón: CONSULTA. Campos: Root; Left Child; Right Child; Period_from_date.

#### Budget / Presupuesto
Patrón: CONFIRMA. Campos: Budget Against [obligatorio]; Company [obligatorio]; Series [obligatorio]; Account [obligatorio].

#### Cashier Closing
Patrón: CONFIRMA. Campos: From Time [obligatorio]; To Time [obligatorio]; Expense; Custody.

#### Chart of Accounts Importer
Patrón: CONSULTA. Campos: Company; Attach custom Chart of Accounts file.

#### Cheque Print Template
Patrón: FICHA. Campos: Bank Name [obligatorio]; Cheque Size; Starting position from top edge; Cheque Width.

#### Cost Center / Centro de costo
Patrón: FICHA. Campos: Cost Center Name [obligatorio]; Parent Cost Center [obligatorio]; Company [obligatorio]; Cost Center Number.

#### Cost Center Allocation
Patrón: CONFIRMA. Campos: Main Cost Center [obligatorio]; Valid From [obligatorio]; Company [obligatorio]; Cost Center Allocation Percentages [obligatorio].

#### Coupon Code
Patrón: FICHA. Campos: Coupon Name [obligatorio]; Coupon Type [obligatorio]; Customer; Coupon Code.

#### Currency Exchange Settings
Patrón: AJUSTE. Campos: API Endpoint [obligatorio]; Parameters [obligatorio]; Result Key [obligatorio]; Service Provider [obligatorio].

#### Dunning
Patrón: CONFIRMA. Campos: Company [obligatorio]; Date [obligatorio]; Customer [obligatorio]; Series.

#### Dunning Type
Patrón: FICHA. Campos: Dunning Type [obligatorio]; Company [obligatorio]; Dunning Fee; Rate of Interest (%) Yearly.

#### Exchange Rate Revaluation
Patrón: ESPECIAL. Campos: Posting Date [obligatorio]; Company [obligatorio]; Exchange Rate Revaluation Account [obligatorio]; Rounding Loss Allowance.

#### Finance Book
Patrón: FICHA. Campos: Name.

#### Financial Report Template
Patrón: FICHA. Campos: Template Name [obligatorio]; Report Type [obligatorio]; Module (for Export); Report Line Items.

#### Fiscal Year / Ejercicio fiscal
Patrón: FICHA. Campos: Year Name [obligatorio]; Year Start Date [obligatorio]; Year End Date [obligatorio]; Disabled.

#### GL Entry / Movimiento de mayor
Patrón: CONSULTA. Campos: Posting Date; Transaction Date; Account; Party Type.

#### Invoice Discounting
Patrón: CONFIRMA. Campos: Posting Date [obligatorio]; Company [obligatorio]; Invoices [obligatorio]; Short Term Loan Account [obligatorio].

#### Item Tax Template
Patrón: ESPECIAL. Campos: Title [obligatorio]; Tax Rates [obligatorio]; Company [obligatorio]; Disabled.

#### Journal Entry / Asiento contable
Patrón: CONFIRMA. Campos: Entry Type [obligatorio]; Series [obligatorio]; Posting Date [obligatorio]; Company [obligatorio].

#### Journal Entry Template
Patrón: FICHA. Campos: Journal Entry Type [obligatorio]; Company [obligatorio]; Series [obligatorio]; Template Title [obligatorio].

#### Ledger Health
Patrón: CONSULTA. Campos: Voucher Type; Voucher No; Debit-Credit mismatch; Checked On.

#### Ledger Health Monitor
Patrón: AJUSTE. Campos: Monitor for Last 'X' days [obligatorio]; Enable Health Monitor; Debit-Credit Mismatch; Discrepancy between General and Payment Ledger.

#### Ledger Merge
Patrón: ESPECIAL. Campos: Account [obligatorio]; Accounts to Merge [obligatorio]; Company [obligatorio]; Root Type [obligatorio].

#### Loyalty Point Entry
Patrón: CONSULTA. Campos: Loyalty Program [obligatorio]; Customer [obligatorio]; Loyalty Points [obligatorio]; Expiry Date [obligatorio].

#### Loyalty Program
Patrón: FICHA. Campos: Loyalty Program Name [obligatorio]; From Date [obligatorio]; Collection Rules [obligatorio]; Loyalty Program Type.

#### Mode of Payment / Medio de pago
Patrón: FICHA. Campos: Mode of Payment [obligatorio]; Type; Accounts; Enabled.

#### Monthly Distribution
Patrón: FICHA. Campos: Distribution Name [obligatorio]; Fiscal Year; Monthly Distribution Percentages.

#### Opening Invoice Creation Tool
Patrón: AJUSTE. Campos: Company [obligatorio]; Invoice Type [obligatorio]; Create Missing Party; Cost Center.

#### POS Closing Entry / Cierre de punto de venta
Patrón: ESPECIAL. Campos: Period End Date [obligatorio]; Posting Date [obligatorio]; POS Opening Entry [obligatorio]; Posting Time [obligatorio].

#### POS Invoice / Factura de punto de venta
Patrón: CONFIRMA. Campos: Series [obligatorio]; Company [obligatorio]; Date [obligatorio]; Currency [obligatorio].

#### POS Invoice Merge Log
Patrón: CONSULTA. Campos: Posting Date [obligatorio]; Customer [obligatorio]; POS Invoices [obligatorio]; Merge Invoices Based On [obligatorio].

#### POS Opening Entry / Apertura de punto de venta
Patrón: CONFIRMA. Campos: Period Start Date [obligatorio]; Posting Date [obligatorio]; Company [obligatorio]; POS Profile [obligatorio].

#### POS Profile / Perfil de punto de venta
Patrón: FICHA. Campos: Company [obligatorio]; Payment Methods [obligatorio]; Currency [obligatorio]; Write Off Account [obligatorio].

#### POS Settings
Patrón: AJUSTE. Campos: POS Additional Fields; POS Search Fields; Invoice Type Created via POS Screen; Create Ledger Entries for Change Amount.

#### Party Link
Patrón: FICHA. Campos: Primary Role [obligatorio]; Secondary Role; Primary Party; Secondary Party.

#### Payment Entry / Registro de cobro o pago
Patrón: CONFIRMA. Campos: Series [obligatorio]; Payment Type [obligatorio]; Posting Date [obligatorio]; Company [obligatorio].

#### Payment Gateway Account
Patrón: FICHA. Campos: Payment Gateway [obligatorio]; Payment Account [obligatorio]; Company [obligatorio]; Is Default.

#### Payment Ledger Entry / Movimiento del libro de pagos
Patrón: CONSULTA. Campos: Posting Date; Account Type; Account; Party Type.

#### Payment Order
Patrón: CONFIRMA. Campos: Series [obligatorio]; Company [obligatorio]; Payment Order Reference [obligatorio]; Company Bank Account [obligatorio].

#### Payment Reconciliation / Asignación y conciliación de pagos
Patrón: AJUSTE. Campos: Company [obligatorio]; Party Type [obligatorio]; Party [obligatorio]; Receivable / Payable Account [obligatorio].

#### Payment Request / Solicitud de pago
Patrón: CONFIRMA. Campos: Payment Request Type [obligatorio]; Series [obligatorio]; Amount [obligatorio]; Transaction Date.

#### Payment Term / Condición de pago
Patrón: FICHA. Campos: Payment Term Name; Invoice Portion (%); Mode of Payment; Due Date Based On.

#### Payment Terms Template / Plantilla de condiciones de pago
Patrón: FICHA. Campos: Payment Terms [obligatorio]; Template Name; Allocate Payment Based On Payment Terms.

#### Pegged Currencies
Patrón: AJUSTE. Campos: Sin campos visibles de captura en la definición exportada; consulta el formulario y su acceso autorizado..

#### Period Closing Voucher
Patrón: ESPECIAL. Campos: Fiscal Year [obligatorio]; Company [obligatorio]; Closing Account Head [obligatorio]; Remarks [obligatorio].

#### Pricing Rule / Regla de precios
Patrón: FICHA. Campos: Title [obligatorio]; Apply On [obligatorio]; Price or Product Discount [obligatorio]; Currency [obligatorio].

#### Process Deferred Accounting
Patrón: ESPECIAL. Campos: Type [obligatorio]; Service Start Date [obligatorio]; Service End Date [obligatorio]; Posting Date [obligatorio].

#### Process Payment Reconciliation
Patrón: ESPECIAL. Campos: Company [obligatorio]; Party Type [obligatorio]; Party [obligatorio]; Receivable/Payable Account [obligatorio].

#### Process Payment Reconciliation Log
Patrón: CONSULTA. Campos: Allocations; Reconciled; Total Allocations; Allocated.

#### Process Period Closing Voucher
Patrón: ESPECIAL. Campos: PCV [obligatorio]; Status; P&L Closing Balance; Dates to Process.

#### Process Statement Of Accounts
Patrón: ESPECIAL. Campos: Company [obligatorio]; Customers [obligatorio]; Report [obligatorio]; Frequency.

#### Process Subscription
Patrón: ESPECIAL. Campos: Posting Date [obligatorio]; Subscription.

#### Promotional Scheme
Patrón: FICHA. Campos: Apply On [obligatorio]; Company [obligatorio]; Disable; Pricing Rule Item Code.

#### Purchase Invoice / Factura de compra
Patrón: CONFIRMA. Campos: Series [obligatorio]; Supplier [obligatorio]; Posting Date [obligatorio]; Items [obligatorio].

#### Purchase Taxes and Charges Template
Patrón: FICHA. Campos: Title [obligatorio]; Company [obligatorio]; Default; Disabled.

#### Repost Accounting Ledger
Patrón: CONSULTA. Campos: Company; Vouchers; Delete Cancelled Ledger Entries.

#### Repost Payment Ledger
Patrón: CONSULTA. Campos: Posting Date [obligatorio]; Company [obligatorio]; Voucher Type; Selected Vouchers.

#### Sales Invoice / Factura de venta
Patrón: CONFIRMA. Campos: Series [obligatorio]; Customer [obligatorio]; Company [obligatorio]; Posting Date [obligatorio].

#### Sales Taxes and Charges Template
Patrón: FICHA. Campos: Title [obligatorio]; Company [obligatorio]; Default; Disabled.

#### Share Transfer
Patrón: CONFIRMA. Campos: Transfer Type [obligatorio]; Date [obligatorio]; Equity/Liability Account [obligatorio]; Share Type [obligatorio].

#### Share Type
Patrón: FICHA. Campos: Title [obligatorio]; Description.

#### Shareholder
Patrón: FICHA. Campos: Title [obligatorio]; Company [obligatorio].

#### Shipping Rule
Patrón: FICHA. Campos: Shipping Rule Label [obligatorio]; Company [obligatorio]; Shipping Account [obligatorio]; Disabled.

#### Subscription / Suscripción
Patrón: FICHA. Campos: Plans [obligatorio]; Party Type [obligatorio]; Party [obligatorio]; Generate Invoice At [obligatorio].

#### Subscription Plan
Patrón: FICHA. Campos: Plan Name [obligatorio]; Currency [obligatorio]; Item [obligatorio]; Subscription Price Based On [obligatorio].

#### Subscription Settings
Patrón: AJUSTE. Campos: Grace Period; Cancel Subscription After Grace Period; Prorate.

#### Tax Category
Patrón: ESPECIAL. Campos: Title [obligatorio]; Disabled.

#### Tax Rule
Patrón: ESPECIAL. Campos: Tax Type; Use for Shopping Cart; Sales Tax Template; Purchase Tax Template.

#### Tax Withholding Category
Patrón: ESPECIAL. Campos: Rates [obligatorio]; Accounts [obligatorio]; Deduct Tax On Basis [obligatorio]; Category Name.

#### Tax Withholding Group
Patrón: ESPECIAL. Campos: Group Name [obligatorio].

#### Unreconcile Payment
Patrón: ESPECIAL. Campos: Company; Voucher Type; Voucher No; Allocations.

### erpnext / Activos

#### Asset / Activo fijo
Patrón: CONFIRMA. Campos: Asset Name [obligatorio]; Item Code [obligatorio]; Company [obligatorio]; Location [obligatorio].

#### Asset Activity
Patrón: CONSULTA. Campos: Asset [obligatorio]; Subject [obligatorio]; Date [obligatorio]; User [obligatorio].

#### Asset Capitalization
Patrón: CONFIRMA. Campos: Target Asset [obligatorio]; Company [obligatorio]; Posting Date [obligatorio]; Posting Time [obligatorio].

#### Asset Category / Categoría de activo
Patrón: FICHA. Campos: Asset Category Name [obligatorio]; Accounts [obligatorio]; Finance Books; Enable Capital Work in Progress Accounting.

#### Asset Depreciation Schedule
Patrón: CONFIRMA. Campos: Asset [obligatorio]; Naming Series; Finance Book; Depreciation Schedule.

#### Asset Maintenance / Mantenimiento de activo
Patrón: FICHA. Campos: Asset Name [obligatorio]; Company [obligatorio]; Maintenance Team [obligatorio]; Maintenance Tasks [obligatorio].

#### Asset Maintenance Log
Patrón: CONSULTA. Campos: Series [obligatorio]; Maintenance Status [obligatorio]; Asset Maintenance; Asset Name.

#### Asset Maintenance Team
Patrón: FICHA. Campos: Maintenance Team Name [obligatorio]; Company [obligatorio]; Maintenance Team Members [obligatorio]; Maintenance Manager.

#### Asset Movement / Movimiento de activo
Patrón: CONFIRMA. Campos: Company [obligatorio]; Purpose [obligatorio]; Transaction Date [obligatorio]; Assets [obligatorio].

#### Asset Repair / Reparación de activo
Patrón: CONFIRMA. Campos: Series [obligatorio]; Failure Date [obligatorio]; Asset [obligatorio]; Completion Date.

#### Asset Shift Allocation
Patrón: CONFIRMA. Campos: Asset [obligatorio]; Naming Series [obligatorio]; Finance Book.

#### Asset Shift Factor
Patrón: FICHA. Campos: Shift Name [obligatorio]; Shift Factor [obligatorio]; Default.

#### Asset Value Adjustment
Patrón: ESPECIAL. Campos: Asset [obligatorio]; Date [obligatorio]; New Asset Value [obligatorio]; Difference Account [obligatorio].

#### Location
Patrón: FICHA. Campos: Location Name [obligatorio]; Parent Location; Is Container; Is Group.

### erpnext / Procesamiento masivo

#### Bulk Transaction Log
Patrón: CONSULTA. Campos: Date; Log Entries; Succeeded; Failed.

#### Bulk Transaction Log Detail
Patrón: ESPECIAL. Campos: Name; Status; Error Description; From Doctype.

### erpnext / Compras

#### Buying Settings
Patrón: AJUSTE. Campos: Supplier Naming By; Default Supplier Group; Default Buying Price List; Is Purchase Order required for Purchase Invoice & Receipt creation?.

#### Purchase Order / Pedido de compra
Patrón: CONFIRMA. Campos: Series [obligatorio]; Supplier [obligatorio]; Company [obligatorio]; Date [obligatorio].

#### Request for Quotation / Solicitud de cotización
Patrón: CONFIRMA. Campos: Series [obligatorio]; Company [obligatorio]; Date [obligatorio]; Suppliers [obligatorio].

#### Supplier / Proveedor
Patrón: FICHA. Campos: Supplier Name [obligatorio]; Supplier Type [obligatorio]; Series; Alias.

#### Supplier Quotation / Cotización de proveedor
Patrón: CONFIRMA. Campos: Series [obligatorio]; Supplier [obligatorio]; Date [obligatorio]; Company [obligatorio].

#### Supplier Scorecard
Patrón: FICHA. Campos: Evaluation Period [obligatorio]; Weighting Function [obligatorio]; Scoring Standings [obligatorio]; Scoring Criteria [obligatorio].

#### Supplier Scorecard Criteria
Patrón: FICHA. Campos: Criteria Name [obligatorio]; Max Score [obligatorio]; Criteria Formula [obligatorio]; Criteria Weight.

#### Supplier Scorecard Period
Patrón: CONFIRMA. Campos: Naming Series [obligatorio]; Start Date [obligatorio]; End Date [obligatorio]; Criteria [obligatorio].

#### Supplier Scorecard Standing
Patrón: FICHA. Campos: Standing Name; Color; Min Grade; Max Grade.

#### Supplier Scorecard Variable
Patrón: FICHA. Campos: Variable Name [obligatorio]; Parameter Name [obligatorio]; Path [obligatorio]; Custom?.

### erpnext / CRM

#### Appointment
Patrón: FICHA. Campos: Name [obligatorio]; Scheduled Time [obligatorio]; Status [obligatorio]; Email [obligatorio].

#### Appointment Booking Settings
Patrón: AJUSTE. Campos: Appointment Duration (In Minutes) [obligatorio]; Availability Of Slots; Holiday List; Notify Via Email.

#### CRM Settings
Patrón: AJUSTE. Campos: Campaign Naming By; Default Quotation Validity Days; Allow Lead Duplication based on Emails; Auto Creation of Contact.

#### Campaign / Campaña
Patrón: FICHA. Campos: Campaign Name [obligatorio]; Naming Series; Campaign Schedules; Description.

#### Competitor
Patrón: FICHA. Campos: Competitor Name [obligatorio]; Website.

#### Contract / Contrato
Patrón: CONFIRMA. Campos: Party Type [obligatorio]; Party Name [obligatorio]; Contract Terms [obligatorio]; Signed.

#### Contract Template
Patrón: FICHA. Campos: Title; Contract Terms and Conditions; Requires Fulfilment; Fulfilment Terms and Conditions.

#### Email Campaign
Patrón: FICHA. Campos: Campaign [obligatorio]; Start Date [obligatorio]; Email Campaign For  [obligatorio]; Recipient [obligatorio].

#### Lead / Interesado comercial
Patrón: FICHA. Campos: Status [obligatorio]; Series; Organization Name; Email.

#### Market Segment
Patrón: FICHA. Campos: Market Segment.

#### Opportunity / Oportunidad
Patrón: FICHA. Campos: Series [obligatorio]; Opportunity From [obligatorio]; Party [obligatorio]; Status [obligatorio].

#### Opportunity Lost Reason
Patrón: FICHA. Campos: Lost Reason.

#### Opportunity Type
Patrón: FICHA. Campos: Description.

#### Prospect
Patrón: FICHA. Campos: Company [obligatorio]; Company Name; Industry; Market Segment.

#### Sales Stage
Patrón: FICHA. Campos: Stage Name.

### erpnext / Comunicación

#### Communication Medium
Patrón: FICHA. Campos: Communication Medium Type [obligatorio]; Catch All; Provider; Disabled.

### erpnext / EDI

#### Code List
Patrón: FICHA. Campos: Title; Publisher; Version; Description.

#### Common Code
Patrón: FICHA. Campos: Code List [obligatorio]; Title [obligatorio]; Common Code [obligatorio]; Applies To.

### erpnext / Integraciones del ERP

#### Plaid Settings
Patrón: AJUSTE. Campos: Enabled; Synchronize all accounts every hour; Plaid Client ID; Plaid Environment.

### erpnext / Mantenimiento

#### Maintenance Schedule / Programa de mantenimiento
Patrón: CONFIRMA. Campos: Series [obligatorio]; Transaction Date [obligatorio]; Items [obligatorio]; Company [obligatorio].

#### Maintenance Visit / Visita de mantenimiento
Patrón: CONFIRMA. Campos: Series [obligatorio]; Customer [obligatorio]; Maintenance Date [obligatorio]; Completion Status [obligatorio].

### erpnext / Fabricación

#### BOM / Lista de materiales
Patrón: CONFIRMA. Campos: Item to Manufacture [obligatorio]; Quantity (Output Qty) [obligatorio]; Company [obligatorio]; Conversion Rate [obligatorio].

#### BOM Creator
Patrón: CONFIRMA. Campos: Finished Good [obligatorio]; Company [obligatorio]; Finished Good Quantity [obligatorio]; Rate Of Materials Based On [obligatorio].

#### BOM Update Log
Patrón: CONSULTA. Campos: Current BOM; New BOM; Update Type; Status.

#### BOM Update Tool
Patrón: CONSULTA. Campos: Current BOM [obligatorio]; New BOM [obligatorio].

#### Blanket Order
Patrón: CONFIRMA. Campos: Series [obligatorio]; Order Type [obligatorio]; From Date [obligatorio]; To Date [obligatorio].

#### Downtime Entry
Patrón: FICHA. Campos: Workstation / Machine [obligatorio]; From Time [obligatorio]; To Time [obligatorio]; Operator [obligatorio].

#### Job Card / Ficha de operación
Patrón: CONFIRMA. Campos: Work Order [obligatorio]; Workstation [obligatorio]; Operation [obligatorio]; Company [obligatorio].

#### Manufacturing Settings
Patrón: AJUSTE. Campos: Allow Overtime; Allow Production on Holidays; Capacity Planning For (Days); Time Between Operations (Mins).

#### Master Production Schedule
Patrón: FICHA. Campos: Company [obligatorio]; Posting Date [obligatorio]; Naming Series [obligatorio]; From Date [obligatorio].

#### Operation
Patrón: FICHA. Campos: Default Workstation; Description; Batch Size; Create Job Card based on Batch Size.

#### Plant Floor
Patrón: FICHA. Campos: Floor Name; Warehouse; Company.

#### Production Plan / Plan de producción
Patrón: CONFIRMA. Campos: Naming Series [obligatorio]; Company [obligatorio]; Posting Date [obligatorio]; Assembly Items [obligatorio].

#### Routing
Patrón: FICHA. Campos: Routing Name; Disabled; BOM Operation.

#### Sales Forecast
Patrón: CONFIRMA. Campos: Naming Series [obligatorio]; Company [obligatorio]; Select Items [obligatorio]; Parent Warehouse [obligatorio].

#### Work Order / Orden de fabricación
Patrón: CONFIRMA. Campos: Series [obligatorio]; Item To Manufacture [obligatorio]; BOM No [obligatorio]; Company [obligatorio].

#### Workstation / Puesto o recurso de producción
Patrón: FICHA. Campos: Workstation Name [obligatorio]; Job Capacity [obligatorio]; Description; Working Hours.

#### Workstation Operating Component
Patrón: FICHA. Campos: Component Name [obligatorio]; Component Expense Account.

#### Workstation Type
Patrón: FICHA. Campos: Workstation Type [obligatorio]; Description; Operating Components Cost.

### erpnext / Proyectos

#### Activity Cost
Patrón: FICHA. Campos: Activity Type [obligatorio]; Employee; Billing Rate; Costing Rate.

#### Activity Type
Patrón: FICHA. Campos: Activity Type [obligatorio]; Default Costing Rate; Default Billing Rate; Disabled.

#### Project / Proyecto
Patrón: FICHA. Campos: Project Name [obligatorio]; Company [obligatorio]; Series [obligatorio]; Overview Dashboard.

#### Project Template / Plantilla de proyecto
Patrón: FICHA. Campos: Tasks [obligatorio]; Project Type; Disabled.

#### Project Type
Patrón: FICHA. Campos: Project Type [obligatorio]; Description.

#### Project Update
Patrón: CONFIRMA. Campos: Project [obligatorio]; Users.

#### Projects Settings
Patrón: AJUSTE. Campos: Ignore User Time Overlap; Ignore Employee Time Overlap; Fetch Timesheet in Sales Invoice.

#### Task / Tarea
Patrón: FICHA. Campos: Subject [obligatorio]; Project; Issue; Type.

#### Task Type
Patrón: FICHA. Campos: Weight; Description.

#### Timesheet / Registro de horas
Patrón: CONFIRMA. Campos: Series [obligatorio]; Time Sheets [obligatorio]; Title; Company.

### erpnext / Calidad

#### Non Conformance / No conformidad
Patrón: FICHA. Campos: Subject [obligatorio]; Procedure [obligatorio]; Status [obligatorio]; Details.

#### Quality Action / Acción de calidad
Patrón: FICHA. Campos: Corrective/Preventive [obligatorio]; Goal; Procedure; Resolutions.

#### Quality Feedback
Patrón: FICHA. Campos: Template [obligatorio]; Type [obligatorio]; Feedback By [obligatorio]; Parameters.

#### Quality Feedback Template
Patrón: FICHA. Campos: Template Name [obligatorio]; Parameters [obligatorio].

#### Quality Goal
Patrón: FICHA. Campos: Goal [obligatorio]; Monitoring Frequency; Procedure; Date.

#### Quality Meeting
Patrón: FICHA. Campos: Status; Minutes; Agenda.

#### Quality Procedure
Patrón: FICHA. Campos: Quality Procedure [obligatorio]; Parent Procedure; Processes; Process Owner.

#### Quality Review
Patrón: FICHA. Campos: Goal [obligatorio]; Additional Information; Reviews.

### erpnext / Herramientas regionales

#### Import Supplier Invoice
Patrón: CONSULTA. Campos: Company [obligatorio]; Item Code [obligatorio]; Supplier Group [obligatorio]; Tax Account [obligatorio].

#### Lower Deduction Certificate
Patrón: FICHA. Campos: Certificate No [obligatorio]; Supplier [obligatorio]; PAN No [obligatorio]; Valid Up To [obligatorio].

#### South Africa VAT Settings
Patrón: FICHA. Campos: Company [obligatorio]; VAT Accounts [obligatorio].

#### UAE VAT Settings
Patrón: CONSULTA. Campos: Company [obligatorio]; UAE VAT Accounts [obligatorio].

### erpnext / Ventas

#### Customer / Cliente
Patrón: FICHA. Campos: Customer Name [obligatorio]; Customer Type [obligatorio]; Series; Alias.

#### Delivery Schedule Item
Patrón: CONSULTA. Campos: Item Code; Qty; Conversion Factor; Stock Qty.

#### Industry Type
Patrón: FICHA. Campos: Industry [obligatorio].

#### Installation Note
Patrón: CONFIRMA. Campos: Series [obligatorio]; Customer [obligatorio]; Territory [obligatorio]; Installation Date [obligatorio].

#### Party Specific Item
Patrón: FICHA. Campos: Party Type [obligatorio]; Party Name [obligatorio]; Restrict Items Based On [obligatorio]; Based On Value [obligatorio].

#### Product Bundle / Paquete de productos
Patrón: FICHA. Campos: Parent Item [obligatorio]; Items [obligatorio]; Description; Disabled.

#### Proforma Invoice
Patrón: CONFIRMA. Campos: Series [obligatorio]; Date [obligatorio]; Items [obligatorio].

#### Quotation / Cotización
Patrón: CONFIRMA. Campos: Series [obligatorio]; Quotation To [obligatorio]; Company [obligatorio]; Date [obligatorio].

#### SMS Center
Patrón: CONSULTA. Campos: Message [obligatorio]; Send To; Customer; Supplier.

#### Sales Order / Pedido de venta
Patrón: CONFIRMA. Campos: Series [obligatorio]; Customer [obligatorio]; Order Type [obligatorio]; Company [obligatorio].

#### Sales Partner Type
Patrón: FICHA. Campos: Sales Partner Type [obligatorio].

#### Selling Settings
Patrón: AJUSTE. Campos: How often should sales data be updated in Company/Project? [obligatorio]; Customer Naming By; Default Customer Group; Default Territory.

### erpnext / Configuración de empresa

#### Authorization Control
Patrón: CONSULTA. Campos: Sin campos visibles de captura en la definición exportada; consulta el formulario y su acceso autorizado..

#### Authorization Rule
Patrón: FICHA. Campos: Transaction [obligatorio]; Based On [obligatorio]; Customer / Item / Item Group; Company.

#### Branch
Patrón: FICHA. Campos: Branch [obligatorio].

#### Brand
Patrón: FICHA. Campos: Brand Name [obligatorio]; Description; Brand Defaults.

#### Company / Empresa
Patrón: FICHA. Campos: Company [obligatorio]; Abbr [obligatorio]; Default Currency [obligatorio]; Country [obligatorio].

#### Currency Exchange / Tipo de cambio
Patrón: FICHA. Campos: Date [obligatorio]; From Currency [obligatorio]; To Currency [obligatorio]; Exchange Rate [obligatorio].

#### Customer Group / Grupo de clientes
Patrón: FICHA. Campos: Customer Group Name [obligatorio]; Parent Customer Group; Is Group; Default Price List.

#### Department / Departamento
Patrón: FICHA. Campos: Department [obligatorio]; Company [obligatorio]; Parent Department; Is Group.

#### Designation / Puesto de trabajo
Patrón: FICHA. Campos: Designation [obligatorio]; Description.

#### Driver
Patrón: FICHA. Campos: Full Name [obligatorio]; Status [obligatorio]; Series; Transporter.

#### Email Digest
Patrón: FICHA. Campos: For Company [obligatorio]; How frequently? [obligatorio]; Recipients [obligatorio]; Enabled.

#### Employee / Empleado
Patrón: FICHA. Campos: First Name [obligatorio]; Company [obligatorio]; Status [obligatorio]; Gender [obligatorio].

#### Employee Group
Patrón: FICHA. Campos: Name [obligatorio]; Employee.

#### Global Defaults
Patrón: CONSULTA. Campos: Default Currency [obligatorio]; Default Company; Country; Default Distance Unit.

#### Holiday List / Calendario de feriados
Patrón: FICHA. Campos: Holiday List Name [obligatorio]; From Date [obligatorio]; To Date [obligatorio]; Weekly Off.

#### Incoterm
Patrón: FICHA. Campos: Code [obligatorio]; Title [obligatorio]; Description.

#### Item Group / Grupo de artículos
Patrón: FICHA. Campos: Item Group Name [obligatorio]; Parent Item Group; Is Group; Item Group Defaults.

#### Party Type
Patrón: FICHA. Campos: Party Type [obligatorio]; Account Type [obligatorio].

#### Quotation Lost Reason
Patrón: FICHA. Campos: Quotation Lost Reason [obligatorio].

#### Sales Partner
Patrón: FICHA. Campos: Sales Partner Name [obligatorio]; Territory [obligatorio]; Commission Rate [obligatorio]; Partner Type.

#### Sales Person
Patrón: FICHA. Campos: Sales Person Name [obligatorio]; Is Group [obligatorio]; Parent Sales Person; Commission Rate.

#### Supplier Group
Patrón: FICHA. Campos: Supplier Group Name [obligatorio]; Parent Supplier Group; Is Group; Default Payment Terms Template.

#### Terms and Conditions
Patrón: FICHA. Campos: Title [obligatorio]; Disabled; Terms and Conditions; Selling.

#### Territory / Territorio
Patrón: FICHA. Campos: Territory Name [obligatorio]; Parent Territory; Is Group; Territory Manager.

#### Transaction Deletion Record
Patrón: ESPECIAL. Campos: Company [obligatorio]; DocTypes To Delete; Excluded DocTypes; Error Log.

#### UOM / Unidad de medida
Patrón: FICHA. Campos: UOM Name [obligatorio]; Must be Whole Number; Enabled; Symbol.

#### UOM Conversion Factor
Patrón: FICHA. Campos: Category [obligatorio]; From [obligatorio]; To [obligatorio]; Value [obligatorio].

#### Vehicle
Patrón: FICHA. Campos: License Plate [obligatorio]; Make [obligatorio]; Model [obligatorio]; Odometer Value (Last) [obligatorio].

### erpnext / Inventario

#### Batch / Lote
Patrón: FICHA. Campos: Batch ID [obligatorio]; Item [obligatorio]; Disabled; Manufacturing Date.

#### Bin
Patrón: CONSULTA. Campos: Warehouse [obligatorio]; Item Code [obligatorio]; Reserved Qty; Actual Qty.

#### Customs Tariff Number
Patrón: FICHA. Campos: Tariff Number [obligatorio]; Description.

#### Delivery Note / Nota de entrega
Patrón: CONFIRMA. Campos: Series [obligatorio]; Customer [obligatorio]; Company [obligatorio]; Date [obligatorio].

#### Delivery Settings
Patrón: AJUSTE. Campos: Dispatch Notification Template; Dispatch Notification Attachment; Send with Attachment; Delay between Delivery Stops.

#### Delivery Trip / Recorrido de entrega
Patrón: CONFIRMA. Campos: Company [obligatorio]; Vehicle [obligatorio]; Departure Time [obligatorio]; Delivery Stop [obligatorio].

#### Inventory Dimension
Patrón: FICHA. Campos: Reference Document [obligatorio]; Dimension Name [obligatorio]; Apply to Document; Conditional Rule.

#### Item / Artículo
Patrón: FICHA. Campos: Item Code [obligatorio]; Item Group [obligatorio]; Default Unit of Measure [obligatorio]; Series.

#### Item Alternative
Patrón: FICHA. Campos: Item Code [obligatorio]; Alternative Item Code [obligatorio]; Two-way; Item Name.

#### Item Attribute / Atributo de artículo
Patrón: FICHA. Campos: Attribute Name [obligatorio]; Numeric Values; From Range; Increment.

#### Item Lead Time
Patrón: FICHA. Campos: Item Code; Buffer Time; No of Shift; Manufacturing Time.

#### Item Manufacturer
Patrón: FICHA. Campos: Manufacturer [obligatorio]; Manufacturer Part Number [obligatorio]; Item Code [obligatorio]; Is Default.

#### Item Price / Precio de artículo
Patrón: FICHA. Campos: Item Code [obligatorio]; UOM [obligatorio]; Price List [obligatorio]; Rate [obligatorio].

#### Item Standard Cost
Patrón: CONFIRMA. Campos: Series [obligatorio]; Item [obligatorio]; Company [obligatorio]; Standard Valuation Rate [obligatorio].

#### Item Variant Settings
Patrón: AJUSTE. Campos: Do not update variants on save; Allow Rename Attribute Value; Fields; Allow Variant UOM to be different from Template UOM.

#### Landed Cost Voucher / Comprobante de costos adicionales
Patrón: CONFIRMA. Campos: Series [obligatorio]; Company [obligatorio]; Vouchers [obligatorio]; Receipt Items [obligatorio].

#### Manufacturer
Patrón: FICHA. Campos: Short Name [obligatorio]; Full Name; Website; Country.

#### Material Request / Solicitud de materiales
Patrón: CONFIRMA. Campos: Series [obligatorio]; Purpose [obligatorio]; Company [obligatorio]; Items [obligatorio].

#### Packing Slip
Patrón: CONFIRMA. Campos: Delivery Note [obligatorio]; Series [obligatorio]; From Package No. [obligatorio]; Items [obligatorio].

#### Pick List / Lista de preparación
Patrón: CONFIRMA. Campos: Company [obligatorio]; Series [obligatorio]; Warehouse; Customer.

#### Price List / Lista de precios
Patrón: FICHA. Campos: Price List Name [obligatorio]; Currency [obligatorio]; Enabled; Buying.

#### Purchase Receipt / Recepción de compra
Patrón: CONFIRMA. Campos: Series [obligatorio]; Supplier [obligatorio]; Date [obligatorio]; Posting Time [obligatorio].

#### Putaway Rule
Patrón: FICHA. Campos: Item [obligatorio]; Warehouse [obligatorio]; Capacity [obligatorio]; Company [obligatorio].

#### Quality Inspection / Inspección de calidad
Patrón: CONFIRMA. Campos: Series [obligatorio]; Report Date [obligatorio]; Inspection Type [obligatorio]; Reference Type [obligatorio].

#### Quality Inspection Parameter
Patrón: FICHA. Campos: Parameter [obligatorio]; Description; Parameter Group.

#### Quality Inspection Parameter Group
Patrón: FICHA. Campos: Parameter Group Name [obligatorio].

#### Quality Inspection Template
Patrón: FICHA. Campos: Quality Inspection Template Name [obligatorio]; Item Quality Inspection Parameter [obligatorio].

#### Quick Stock Balance
Patrón: AJUSTE. Campos: Warehouse [obligatorio]; Item Code [obligatorio]; Date [obligatorio]; Item Barcode.

#### Repost Item Valuation
Patrón: ESPECIAL. Campos: Posting Date [obligatorio]; Based On [obligatorio]; Item Code; Warehouse.

#### Serial No / Número de serie
Patrón: FICHA. Campos: Serial No [obligatorio]; Item Code [obligatorio]; Company [obligatorio]; Warranty Expiry Date.

#### Serial and Batch Bundle
Patrón: CONFIRMA. Campos: Company [obligatorio]; Item Code [obligatorio]; Voucher Type [obligatorio]; Type of Transaction [obligatorio].

#### Shipment
Patrón: CONFIRMA. Campos: Address [obligatorio]; Address [obligatorio]; Value of Goods [obligatorio]; Pickup Date [obligatorio].

#### Shipment Parcel Template
Patrón: FICHA. Campos: Length (cm) [obligatorio]; Width (cm) [obligatorio]; Height (cm) [obligatorio]; Weight (kg) [obligatorio].

#### Stock Closing Balance
Patrón: CONSULTA. Campos: Item Code; Warehouse; Posting Date; Posting Time.

#### Stock Closing Entry
Patrón: ESPECIAL. Campos: Company [obligatorio]; To Date [obligatorio]; Naming Series.

#### Stock Entry / Movimiento de inventario
Patrón: CONFIRMA. Campos: Series [obligatorio]; Stock Entry Type [obligatorio]; Company [obligatorio]; Items [obligatorio].

#### Stock Entry Type
Patrón: FICHA. Campos: Purpose [obligatorio]; Add to Transit.

#### Stock Ledger Entry / Movimiento del libro de inventario
Patrón: CONSULTA. Campos: Project; Is Cancelled; Dependant SLE Voucher Detail No; Serial and Batch Bundle.

#### Stock Reconciliation / Conciliación de inventario
Patrón: ESPECIAL. Campos: Series [obligatorio]; Company [obligatorio]; Purpose [obligatorio]; Posting Date [obligatorio].

#### Stock Reposting Settings
Patrón: AJUSTE. Campos: Start Time; End Time; Limits don't apply on; Limit timeslot for Stock Reposting.

#### Stock Reservation Entry / Reserva de existencias
Patrón: CONFIRMA. Campos: Consumed Qty; Transferred Qty.

#### Stock Settings / Configuración de inventario
Patrón: AJUSTE. Campos: Item Naming By; Default Item Group; Default Stock UOM; Default Valuation Method.

#### UOM Category
Patrón: FICHA. Campos: Category Name [obligatorio].

#### Warehouse / Almacén
Patrón: FICHA. Campos: Warehouse Name [obligatorio]; Company [obligatorio]; Is Group Warehouse; Account.

#### Warehouse Type
Patrón: FICHA. Campos: Description.

### erpnext / Subcontratación

#### Subcontracting BOM
Patrón: FICHA. Campos: Finished Good [obligatorio]; Finished Good Qty [obligatorio]; Finished Good BOM [obligatorio]; Service Item [obligatorio].

#### Subcontracting Inward Order
Patrón: CONFIRMA. Campos: Series [obligatorio]; Subcontracting Sales Order [obligatorio]; Company [obligatorio]; Date [obligatorio].

#### Subcontracting Order / Orden de subcontratación
Patrón: CONFIRMA. Campos: Series [obligatorio]; Subcontracting Purchase Order [obligatorio]; Job Worker [obligatorio]; Job Worker Warehouse [obligatorio].

#### Subcontracting Receipt / Recepción de subcontratación
Patrón: CONFIRMA. Campos: Series [obligatorio]; Job Worker [obligatorio]; Date [obligatorio]; Posting Time [obligatorio].

### erpnext / Soporte

#### Issue / Incidencia de soporte
Patrón: FICHA. Campos: Subject [obligatorio]; Series; Customer; Raised By (Email).

#### Issue Priority
Patrón: FICHA. Campos: Description.

#### Issue Type
Patrón: FICHA. Campos: Description.

#### Service Level Agreement
Patrón: FICHA. Campos: Service Level Name [obligatorio]; Holiday List [obligatorio]; Working Hours [obligatorio]; Priorities [obligatorio].

#### Support Settings
Patrón: AJUSTE. Campos: Close Issue After Days; Get Started Sections; Show Latest Forum Posts; Forum URL.

#### Warranty Claim / Reclamación de garantía
Patrón: FICHA. Campos: Series [obligatorio]; Status [obligatorio]; Issue Date [obligatorio]; Customer [obligatorio].

### erpnext / Telefonía

#### Call Log
Patrón: CONSULTA. Campos: Links; Summary; Type Of Call.

#### Incoming Call Settings
Patrón: FICHA. Campos: Call Handling Schedule [obligatorio]; Call Routing; Greeting Message; Agent Busy Message.

#### Telephony Call Type
Patrón: CONFIRMA. Campos: Call Type [obligatorio].

#### Voice Call Settings
Patrón: FICHA. Campos: User [obligatorio]; Greeting Message; Agent Busy Message; Agent Unavailable Message.

### erpnext / Utilidades

#### Rename Tool
Patrón: AJUSTE. Campos: Select DocType; File to Rename.

#### Video
Patrón: FICHA. Campos: Title [obligatorio]; Provider [obligatorio]; URL [obligatorio]; Description [obligatorio].

#### Video Settings
Patrón: AJUSTE. Campos: Enable YouTube Tracking; API Key; Frequency.

### frappe / Automatización

#### Assignment Rule
Patrón: FICHA. Campos: Document Type [obligatorio]; Description [obligatorio]; Assign Condition [obligatorio]; Rule [obligatorio].

#### Auto Repeat / Repetición automática
Patrón: FICHA. Campos: Reference Document Type [obligatorio]; Reference Document [obligatorio]; Start Date [obligatorio]; Frequency [obligatorio].

#### Automation Event Subscription
Patrón: CONSULTA. Campos: Event Name [obligatorio]; Correlation Key [obligatorio]; Status [obligatorio]; Expires At [obligatorio].

#### Automation Flow
Patrón: ESPECIAL. Campos: Title [obligatorio]; Trigger Type [obligatorio]; Document Type; Enabled.

#### Automation Run
Patrón: ESPECIAL. Campos: Automation Flow; Status; Reference Document Type; Reference Name.

#### Automation Settings
Patrón: AJUSTE. Campos: Disable Automations; Maximum Recursion Depth; Failure Threshold; Stale Running Minutes.

#### Automation Trigger Queue
Patrón: ESPECIAL. Campos: Automation Flow [obligatorio]; Reference Document Type; Reference Name; Status.

#### Milestone
Patrón: FICHA. Campos: Milestone Tracker.

#### Milestone Tracker
Patrón: FICHA. Campos: Document Type to Track [obligatorio]; Field to Track [obligatorio]; Disabled.

#### Reminder
Patrón: FICHA. Campos: Remind At [obligatorio]; Description [obligatorio].

### frappe / Contactos

#### Address / Dirección
Patrón: FICHA. Campos: Address Type [obligatorio]; Address Line 1 [obligatorio]; City/Town [obligatorio]; Country [obligatorio].

#### Address Template
Patrón: FICHA. Campos: Country [obligatorio]; Is Default; Template.

#### Contact / Contacto
Patrón: FICHA. Campos: First Name; Last Name; User Id; Status.

#### Gender
Patrón: FICHA. Campos: Gender.

#### Salutation
Patrón: FICHA. Campos: Salutation.

### frappe / Núcleo y administración

#### API Request Log
Patrón: CONSULTA. Campos: Path; User; Method.

#### Access Log
Patrón: CONSULTA. Campos: Export From; User; Timestamp; Reference Document.

#### Activity Log
Patrón: CONSULTA. Campos: Subject [obligatorio]; Message; Date; Operation.

#### Attachment Queue
Patrón: ESPECIAL. Campos: Source File [obligatorio]; Target Document Type [obligatorio].

#### Audit Trail
Patrón: AJUSTE. Campos: DocType [obligatorio]; Document [obligatorio]; Start Date; End Date.

#### Comment
Patrón: FICHA. Campos: Comment Type [obligatorio]; Comment Email; Subject; Comment By.

#### Communication
Patrón: FICHA. Campos: Subject [obligatorio]; Status [obligatorio]; Sent or Received [obligatorio]; Type.

#### Custom DocPerm
Patrón: CONSULTA. Campos: Role [obligatorio]; If user is the owner; Level; Read.

#### Custom Icon
Patrón: FICHA. Campos: Icon Name [obligatorio]; SVG.

#### Custom Role
Patrón: CONSULTA. Campos: Page; Report; Role; Reference Document Type.

#### Data Export
Patrón: AJUSTE. Campos: Select Doctype [obligatorio]; File Type [obligatorio]; Export without main header.

#### Data Import
Patrón: ESPECIAL. Campos: Document Type [obligatorio]; Import Type [obligatorio]; Import File; Submit After Import.

#### Data Import Log
Patrón: CONSULTA. Campos: Data Import; Reference Name; Exception; Row Indexes.

#### Deleted Document
Patrón: CONSULTA. Campos: New Name.

#### DocShare
Patrón: CONSULTA. Campos: Document Type [obligatorio]; Document Name [obligatorio]; User; Read.

#### DocType
Patrón: ESPECIAL. Campos: Module [obligatorio]; Is Submittable; Is Child Table; Is Single.

#### DocType Settings Map
Patrón: ESPECIAL. Campos: Applies to DocType [obligatorio]; Is Standard; Module; Is Active.

#### Document Naming Rule
Patrón: FICHA. Campos: Document Type [obligatorio]; Prefix [obligatorio]; Digits [obligatorio]; Disabled.

#### Document Naming Settings
Patrón: AJUSTE. Campos: Default Amendment Naming [obligatorio]; User must always select; Prefix; Current Value.

#### Document Share Key
Patrón: CONSULTA. Campos: Reference Document Type; Reference Document Name; Key; Expires On.

#### Domain
Patrón: FICHA. Campos: Domain [obligatorio].

#### Domain Settings
Patrón: AJUSTE. Campos: Sin campos visibles de captura en la definición exportada; consulta el formulario y su acceso autorizado..

#### DuckDB Sync
Patrón: ESPECIAL. Campos: Doctype [obligatorio]; DB Tables; Filename.

#### Error Log
Patrón: CONSULTA. Campos: Title; Error; Reference DocType; Reference Name.

#### File / Archivo adjunto
Patrón: FICHA. Campos: Is Private.

#### Installed Applications
Patrón: AJUSTE. Campos: Installed Applications.

#### Language
Patrón: FICHA. Campos: Language Code [obligatorio]; Language Name [obligatorio]; Flag; Based On.

#### Log Settings
Patrón: AJUSTE. Campos: Logs to Clear.

#### Module Def
Patrón: FICHA. Campos: Module Name [obligatorio]; App Name; Restrict To Domain; Custom.

#### Module Profile
Patrón: FICHA. Campos: Module Profile Name [obligatorio].

#### Navbar Settings
Patrón: AJUSTE. Campos: Application Logo; Settings Dropdown; Help Dropdown; Announcement Widget.

#### Package
Patrón: ESPECIAL. Campos: Package Name [obligatorio]; Readme; License Type; License.

#### Package Import
Patrón: ESPECIAL. Campos: Attach Package; Activate; Force.

#### Package Release
Patrón: ESPECIAL. Campos: Package [obligatorio]; Major; Minor; Patch.

#### Page
Patrón: FICHA. Campos: Page Name [obligatorio]; Module [obligatorio]; Standard [obligatorio]; System Page.

#### Patch Log
Patrón: CONSULTA. Campos: Patch; Skipped; Traceback.

#### Permission Inspector
Patrón: AJUSTE. Campos: DocType [obligatorio]; User [obligatorio]; Document; Permission Type.

#### Permission Log
Patrón: CONSULTA. Campos: Changed by; Changed at; For DocType [obligatorio]; For Document [obligatorio].

#### Permission Type
Patrón: CONSULTA. Campos: Permission Type [obligatorio]; Applies To (DocType) [obligatorio].

#### Prepared Report
Patrón: CONSULTA. Campos: Report Name [obligatorio]; Finished At; Error Message; Job ID.

#### RQ Job
Patrón: CONSULTA. Campos: Queue; Status; Job ID; Exception.

#### RQ Worker
Patrón: CONSULTA. Campos: Worker Name; Status; Current Job ID; PID.

#### Recorder
Patrón: CONSULTA. Campos: Path; CMD; Duration; Time.

#### Report
Patrón: FICHA. Campos: Report Name [obligatorio]; Ref DocType [obligatorio]; Is Standard [obligatorio]; Report Type [obligatorio].

#### Role / Rol de acceso
Patrón: FICHA. Campos: Role Name [obligatorio]; Home Page; Restrict To Domain; Disabled.

#### Role Permission for Page and Report
Patrón: AJUSTE. Campos: Set Role For [obligatorio]; Page; Report; Enable Prepared Report.

#### Role Profile
Patrón: FICHA. Campos: Role Name [obligatorio].

#### SMS Log
Patrón: CONSULTA. Campos: Sender Name; Sent On; Message; No of Requested SMS.

#### SMS Settings
Patrón: AJUSTE. Campos: SMS Gateway URL [obligatorio]; Message Parameter [obligatorio]; Receiver Parameter [obligatorio]; Static Parameters.

#### Scheduled Job Log
Patrón: CONSULTA. Campos: Status [obligatorio]; Details; Scheduled Job [obligatorio]; Debug Log.

#### Scheduled Job Type
Patrón: FICHA. Campos: Stopped; Create Log.

#### Scheduler Event
Patrón: FICHA. Campos: Scheduled Against [obligatorio]; Method.

#### Security Settings
Patrón: AJUSTE. Campos: Expires; Contact; Preferred Language; Policy.

#### Server Script
Patrón: ESPECIAL. Campos: Script Type [obligatorio]; Script [obligatorio]; Reference Document Type; DocType Event.

#### Session Default Settings
Patrón: AJUSTE. Campos: Session Defaults.

#### Submission Queue
Patrón: CONSULTA. Campos: Job Id; Reference DocType; Reference Docname; Enqueued By.

#### Success Action
Patrón: FICHA. Campos: Reference Document Type [obligatorio]; First Success Message [obligatorio]; Message [obligatorio]; Action Timeout (Seconds).

#### System Settings / Configuración del sistema
Patrón: AJUSTE. Campos: Language [obligatorio]; Date Format [obligatorio]; Time Format [obligatorio]; Number Format [obligatorio].

#### Translation
Patrón: FICHA. Campos: Language [obligatorio]; Source Text [obligatorio]; Translated Text [obligatorio]; Context.

#### User / Usuario
Patrón: FICHA. Campos: Email [obligatorio]; First Name [obligatorio]; Middle Name; Last Name.

#### User Group
Patrón: FICHA. Campos: User Group Members [obligatorio].

#### User Invitation
Patrón: FICHA. Campos: Email [obligatorio]; App Name [obligatorio]; Redirect To Path [obligatorio]; Roles [obligatorio].

#### User Permission
Patrón: ESPECIAL. Campos: User [obligatorio]; Allow [obligatorio]; For Value [obligatorio]; Is Default.

#### User Type
Patrón: FICHA. Campos: Is Standard; Document Types; Role; Apply User Permission On.

#### Version
Patrón: CONSULTA. Campos: DocType [obligatorio]; Document Name [obligatorio].

#### View Log
Patrón: CONSULTA. Campos: Viewed By; Reference Document Type; Reference name.

### frappe / Personalización

#### Client Script
Patrón: ESPECIAL. Campos: DocType [obligatorio]; Script; Enabled; Apply To.

#### Custom Field
Patrón: ESPECIAL. Campos: DocType [obligatorio]; Field Type [obligatorio]; Label; Insert After.

#### Customize Form
Patrón: AJUSTE. Campos: Fields [obligatorio]; Naming Rule; Enter Form Type; Change Label (via Custom Translation).

#### DocType Layout
Patrón: ESPECIAL. Campos: Document Type [obligatorio]; Fields [obligatorio]; Route [obligatorio]; Client Script.

#### Property Setter
Patrón: ESPECIAL. Campos: Applied On [obligatorio]; DocType [obligatorio]; Property [obligatorio]; Set Value.

### frappe / Escritorio y organización

#### Bulk Update
Patrón: AJUSTE. Campos: Document Type [obligatorio]; Field [obligatorio]; Update Value [obligatorio]; Condition.

#### Calendar View
Patrón: FICHA. Campos: Reference Document Type [obligatorio]; Subject Field [obligatorio]; Start Date Field [obligatorio]; End Date Field [obligatorio].

#### Console Log
Patrón: CONSULTA. Campos: Script; Committed.

#### Custom HTML Block
Patrón: FICHA. Campos: Roles.

#### Custom Sidebar
Patrón: FICHA. Campos: Sidebar; Module; User; Label.

#### Custom Workspace
Patrón: FICHA. Campos: Workspace [obligatorio]; Visibility; Added Roles; Removed Roles.

#### Dashboard
Patrón: FICHA. Campos: Dashboard Name [obligatorio]; Is Default; Charts; Chart Options.

#### Dashboard Chart
Patrón: FICHA. Campos: Chart Name [obligatorio]; Filters JSON [obligatorio]; Chart Type; Chart Source.

#### Dashboard Chart Source
Patrón: FICHA. Campos: Source Name [obligatorio]; Module [obligatorio]; Timeseries.

#### Dashboard Settings
Patrón: CONSULTA. Campos: User; Chart Configuration.

#### Desktop Icon
Patrón: CONSULTA. Campos: Label; Standard; Link; Idx.

#### Desktop Layout
Patrón: FICHA. Campos: User; Layout.

#### Desktop Settings
Patrón: AJUSTE. Campos: Icon Style; Desktop Page.

#### Dock
Patrón: FICHA. Campos: App [obligatorio]; User; Standard; Mount On.

#### Event / Evento
Patrón: CONSULTA. Campos: Subject [obligatorio]; Event Type [obligatorio]; Starts on [obligatorio]; Event Category.

#### Form Tour
Patrón: FICHA. Campos: Steps [obligatorio]; Title [obligatorio]; Reference Document; Save on Completion.

#### Global Search Settings
Patrón: AJUSTE. Campos: Search Priorities.

#### Kanban Board
Patrón: CONSULTA. Campos: Kanban Board Name [obligatorio]; Reference Document Type [obligatorio]; Field Name [obligatorio]; Columns.

#### List Filter
Patrón: CONSULTA. Campos: Filter Name; Reference Document Type; For User; Filters.

#### List View Settings
Patrón: CONSULTA. Campos: Disable Count; Disable Sidebar Stats; Disable Auto Refresh; Disable Comment Count.

#### Module Onboarding
Patrón: CONSULTA. Campos: Title [obligatorio]; Module [obligatorio]; Steps [obligatorio]; Allow Roles [obligatorio].

#### Note / Nota
Patrón: FICHA. Campos: Title [obligatorio]; Public; Notify users with a popup when they log in; Notify Users On Every Login.

#### Notification Log
Patrón: CONSULTA. Campos: Type; Title; Description; Document Type.

#### Notification Settings
Patrón: CONSULTA. Campos: Enable System Notification; Open Documents; Enable Email Notifications; Event Reminders.

#### Notification Type
Patrón: FICHA. Campos: Type Name [obligatorio]; Enabled.

#### Number Card
Patrón: FICHA. Campos: Label [obligatorio]; Document Type; Function; Aggregate Function Based On.

#### Onboarding Step
Patrón: CONSULTA. Campos: Title [obligatorio]; Action [obligatorio]; Is Complete; Reference Document.

#### Route History
Patrón: CONSULTA. Campos: Route; User.

#### Sidebar
Patrón: FICHA. Campos: Title [obligatorio]; Module; Header Icon; App.

#### Sidebar Item Group
Patrón: FICHA. Campos: Sidebar; Links; App.

#### Sidebar Item Type
Patrón: CONSULTA. Campos: Type Name [obligatorio]; Module [obligatorio]; Permission Rule [obligatorio]; Target DocType.

#### System Console
Patrón: AJUSTE. Campos: Console; Commit; Show Processlist; Type.

#### System Health Report
Patrón: CONSULTA. Campos: Background Workers; Total Background Workers; Scheduler Status; Queue Status.

#### Tag
Patrón: FICHA. Campos: Description.

#### Tag Link
Patrón: CONSULTA. Campos: Document Title; Document Tag; Document Type; Document Name.

#### ToDo / Pendiente asignado
Patrón: FICHA. Campos: Description [obligatorio]; Status; Priority; Color.

#### Workspace
Patrón: FICHA. Campos: Name [obligatorio]; Module [obligatorio]; Title [obligatorio]; Type [obligatorio].

#### Workspace Sidebar
Patrón: CONSULTA. Campos: Title; Items; Header Icon; App.

### frappe / Correo

#### Auto Email Report
Patrón: FICHA. Campos: Report [obligatorio]; Based on Permissions For User [obligatorio]; Email To [obligatorio]; Frequency [obligatorio].

#### Document Follow
Patrón: CONSULTA. Campos: Doctype [obligatorio]; Document Name [obligatorio]; User [obligatorio].

#### Email Account
Patrón: FICHA. Campos: Email Address [obligatorio]; Use different Email ID; Alternative Email ID; Awaiting password.

#### Email Domain
Patrón: FICHA. Campos: Domain Name [obligatorio]; Incoming Server [obligatorio]; Outgoing Server [obligatorio]; Use IMAP.

#### Email Flag Queue
Patrón: CONSULTA. Campos: Communication; Action.

#### Email Group
Patrón: FICHA. Campos: Title [obligatorio]; Confirmation Email Template; Welcome Email Template; Welcome URL.

#### Email Group Member
Patrón: FICHA. Campos: Email Group [obligatorio]; Email [obligatorio]; Unsubscribed.

#### Email Queue
Patrón: CONSULTA. Campos: Sender; Recipient; Show as cc; Message.

#### Email Rule
Patrón: CONSULTA. Campos: Email ID; Is Spam.

#### Email Template
Patrón: FICHA. Campos: Subject [obligatorio]; Reference DocType; Response; Use HTML.

#### Email Unsubscribe
Patrón: FICHA. Campos: Email [obligatorio]; Reference Document Type; Reference Name; Global Unsubscribe.

#### Notification / Notificación
Patrón: FICHA. Campos: Channel [obligatorio]; Document Type [obligatorio]; Send Alert On [obligatorio]; Enabled.

#### Unhandled Email
Patrón: CONSULTA. Campos: Email Account; UID; Reason; Message-id.

### frappe / Herramientas Flow

#### Flow Agent
Patrón: ESPECIAL. Campos: Title [obligatorio]; Model [obligatorio]; Instructions [obligatorio]; Description.

#### Flow Agent Memory
Patrón: ESPECIAL. Campos: Agent [obligatorio]; Scope [obligatorio]; Content [obligatorio]; User.

#### Flow Knowledge Base
Patrón: ESPECIAL. Campos: Title [obligatorio]; Enabled; Description.

#### Flow Knowledge Chunk
Patrón: CONSULTA. Campos: Knowledge Base [obligatorio]; Source [obligatorio]; Chunk Index; Reference DocType.

#### Flow Knowledge Settings
Patrón: AJUSTE. Campos: Embedding Model; Search Type; Chunk Size; Chunk Overlap.

#### Flow Knowledge Source
Patrón: ESPECIAL. Campos: Title [obligatorio]; Knowledge Base [obligatorio]; Source Type [obligatorio]; Content.

#### Flow Model
Patrón: ESPECIAL. Campos: Title [obligatorio]; Model ID [obligatorio]; Enabled; Embedding model.

#### Flow Provider
Patrón: ESPECIAL. Campos: Provider [obligatorio]; Enabled; Base URL.

#### Flow Run
Patrón: CONSULTA. Campos: Session [obligatorio]; Source [obligatorio]; Status [obligatorio]; Trigger.

#### Flow Session
Patrón: ESPECIAL. Campos: Agent [obligatorio]; Title; Model.

#### Flow Settings
Patrón: AJUSTE. Campos: Helper Model; Search Provider; Guest Messages per Hour.

#### Flow Skill
Patrón: ESPECIAL. Campos: Title [obligatorio]; Description [obligatorio]; Instructions [obligatorio]; Enabled.

#### Flow Tool
Patrón: ESPECIAL. Campos: Title [obligatorio]; Function Name [obligatorio]; Type [obligatorio]; Description (LLM-facing) [obligatorio].

#### Flow Trigger
Patrón: ESPECIAL. Campos: Title [obligatorio]; Agent [obligatorio]; Event [obligatorio]; Prompt Template [obligatorio].

### frappe / Datos geográficos y moneda

#### Country / País
Patrón: FICHA. Campos: Country Name [obligatorio]; Code [obligatorio]; Date Format; Time format.

#### Currency / Moneda
Patrón: FICHA. Campos: Currency Name [obligatorio]; Enabled; Fraction; Fraction Units.

### frappe / Integraciones

#### Connected App
Patrón: ESPECIAL. Campos: Provider Name [obligatorio]; OpenID Configuration; Client Id; Scopes.

#### Geolocation Settings
Patrón: AJUSTE. Campos: Provider; Enable Address Autocompletion; Base URL.

#### Google Calendar
Patrón: FICHA. Campos: User [obligatorio]; Calendar Name [obligatorio]; Enable; Pull from Google Calendar.

#### Google Contacts
Patrón: FICHA. Campos: Email Address [obligatorio]; Enable; Pull from Google Contacts; Push to Google Contacts.

#### Google Settings
Patrón: AJUSTE. Campos: Enable; Client ID; API Key; App ID.

#### Integration Request
Patrón: CONSULTA. Campos: Service; Status; Request Data; Output.

#### LDAP Settings
Patrón: CONSULTA. Campos: LDAP Server Url [obligatorio]; Base Distinguished Name (DN) [obligatorio]; LDAP Search String [obligatorio]; LDAP Email Field [obligatorio].

#### OAuth Authorization Code
Patrón: CONSULTA. Campos: OAuth Client; User; Scopes; Authorization Code.

#### OAuth Bearer Token
Patrón: CONSULTA. Campos: OAuth Client; User; Scopes; Access Token.

#### OAuth Client
Patrón: ESPECIAL. Campos: App Name (Client Name) [obligatorio]; Scopes [obligatorio]; Default Redirect URI [obligatorio]; Skip Authorization.

#### OAuth Provider Settings
Patrón: AJUSTE. Campos: Skip Authorization.

#### OAuth Settings
Patrón: AJUSTE. Campos: Resource Name; Resource Documentation; Resource Policy URI; Resource TOS URI.

#### Push Notification Settings
Patrón: AJUSTE. Campos: Enable Push Notification Relay; API Key.

#### Slack Webhook URL
Patrón: ESPECIAL. Campos: Name [obligatorio]; Webhook URL [obligatorio]; Show link to document.

#### Social Login Key
Patrón: FICHA. Campos: Provider Name [obligatorio]; Enable Social Login; Social Login Provider; Client ID.

#### Token Cache
Patrón: CONSULTA. Campos: User; Connected App; Expires In; State.

#### Webhook
Patrón: ESPECIAL. Campos: DocType [obligatorio]; Request URL [obligatorio]; Request Method [obligatorio]; Doc Event.

#### Webhook Request Log
Patrón: CONSULTA. Campos: Webhook.

### frappe / Impresión

#### Letter Head / Membrete
Patrón: FICHA. Campos: Letter Head Name [obligatorio]; Letter Head Based On; Disabled; Default Letter Head.

#### Network Printer Settings
Patrón: FICHA. Campos: Server IP [obligatorio]; Port [obligatorio]; Printer Name [obligatorio].

#### Print Format / Formato de impresión
Patrón: FICHA. Campos: Standard [obligatorio]; DocType; Module; Disabled.

#### Print Format Field Template
Patrón: FICHA. Campos: Document Type; Default Template For Field; Template; Module.

#### Print Format Snippet
Patrón: FICHA. Campos: Snippet Type [obligatorio]; Content [obligatorio]; Document Type; Module.

#### Print Heading
Patrón: FICHA. Campos: Print Heading [obligatorio]; Description.

#### Print Settings / Configuración de impresión
Patrón: AJUSTE. Campos: Send Print as PDF; Repeat Header and Footer; Print the PDF; PDF Page Size.

#### Print Style
Patrón: FICHA. Campos: Print Style Name [obligatorio]; CSS [obligatorio]; Disabled; Standard.

### frappe / Herramientas de construcción

#### Studio App
Patrón: ESPECIAL. Campos: App Title [obligatorio]; Route; App Home; Favicon.

#### Studio App File
Patrón: ESPECIAL. Campos: Studio App [obligatorio]; File Path [obligatorio]; Content.

#### Studio Component
Patrón: ESPECIAL. Campos: Component Name; Block; Is Disabled; Script.

#### Studio Page
Patrón: ESPECIAL. Campos: Page Name; Title; Tab Title; Route.

### frappe / Sitio web

#### About Us Settings
Patrón: AJUSTE. Campos: Company Introduction; Org History Heading; Org History; Team Members Heading.

#### Color
Patrón: FICHA. Campos: Color [obligatorio].

#### Contact Us Settings
Patrón: AJUSTE. Campos: Forward To Email Address; Heading; Introduction; Query Options.

#### Discussion Reply
Patrón: FICHA. Campos: Reply; Topic.

#### Discussion Topic
Patrón: FICHA. Campos: Title; Reference Doctype; Reference Docname.

#### Help Article
Patrón: FICHA. Campos: Title [obligatorio]; Category [obligatorio]; Content [obligatorio]; Published.

#### Help Category
Patrón: FICHA. Campos: Category Name [obligatorio]; Category Description; Published; Route.

#### Personal Data Deletion Request
Patrón: ESPECIAL. Campos: Email [obligatorio]; Deletion Steps.

#### Personal Data Download Request
Patrón: FICHA. Campos: User [obligatorio]; User Name; Amended From.

#### Portal Settings
Patrón: AJUSTE. Campos: Default Role at Time of Signup; Hide Standard Menu; Portal Menu; Custom Menu Items.

#### UTM Campaign
Patrón: FICHA. Campos: Campaign Description (Optional); Slug.

#### UTM Medium
Patrón: FICHA. Campos: Description; Slug.

#### UTM Source
Patrón: FICHA. Campos: Description; Slug.

#### Web Form / Formulario web
Patrón: FICHA. Campos: Title [obligatorio]; Select DocType [obligatorio]; Route; Module.

#### Web Form Request
Patrón: FICHA. Campos: Web Form [obligatorio]; Expires On; Web Form Values; Doc Values.

#### Web Page / Página web
Patrón: FICHA. Campos: Title [obligatorio]; Route; Slideshow; Published.

#### Web Page View
Patrón: CONSULTA. Campos: Path; Referrer; Browser; Browser Version.

#### Web Template
Patrón: FICHA. Campos: Template; Fields; Standard; Type.

#### Website Route Meta
Patrón: FICHA. Campos: Meta Tags [obligatorio].

#### Website Script
Patrón: AJUSTE. Campos: Javascript.

#### Website Settings / Configuración del sitio web
Patrón: AJUSTE. Campos: Home Page; Title Prefix; Website Theme; Brand Image.

#### Website Sidebar
Patrón: FICHA. Campos: Title [obligatorio]; Sidebar Items [obligatorio].

#### Website Slideshow
Patrón: FICHA. Campos: Slideshow Name [obligatorio]; Slideshow Items; Header.

#### Website Theme
Patrón: FICHA. Campos: Theme [obligatorio]; Module [obligatorio]; Custom?; JavaScript.

### frappe / Aprobaciones

#### Workflow / Flujo de aprobación
Patrón: FICHA. Campos: Workflow Name [obligatorio]; Document Type [obligatorio]; Workflow State Field [obligatorio]; Is Active.

#### Workflow Action
Patrón: CONSULTA. Campos: Status; Reference Name; Reference Document Type.

#### Workflow Action Master
Patrón: FICHA. Campos: Workflow Action Name [obligatorio].

#### Workflow State
Patrón: FICHA. Campos: State [obligatorio]; Style.

#### Workflow Transition Tasks
Patrón: FICHA. Campos: Tasks.

### hrms / Recursos humanos

#### Appointment Letter
Patrón: FICHA. Campos: Job Offer [obligatorio]; Applicant Name [obligatorio]; Company [obligatorio]; Date of Joining [obligatorio].

#### Appointment Letter Template
Patrón: FICHA. Campos: Template Name [obligatorio]; Letter Body [obligatorio]; Default.

#### Appraisal / Evaluación del desempeño
Patrón: CONFIRMA. Campos: Series [obligatorio]; Employee [obligatorio]; Company [obligatorio]; Appraisal Cycle [obligatorio].

#### Appraisal Cycle
Patrón: FICHA. Campos: Start Date [obligatorio]; End Date [obligatorio]; Company [obligatorio]; Cycle Name [obligatorio].

#### Appraisal Template
Patrón: FICHA. Campos: KRAs [obligatorio]; Appraisal Template Title [obligatorio]; Rating Criteria.

#### Asset Request
Patrón: CONFIRMA. Campos: Request Type [obligatorio]; Employee [obligatorio]; Status [obligatorio]; Asset Category.

#### Attendance / Asistencia
Patrón: CONFIRMA. Campos: Series [obligatorio]; Employee [obligatorio]; Status [obligatorio]; Attendance Date [obligatorio].

#### Attendance Request / Solicitud de asistencia
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Company [obligatorio]; From Date [obligatorio]; To Date [obligatorio].

#### Bank Details Change Request
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Status [obligatorio]; Bank Name [obligatorio]; Bank A/C No. [obligatorio].

#### Compensatory Leave Request
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Work From Date [obligatorio]; Work End Date [obligatorio]; Reason [obligatorio].

#### Employee Advance / Anticipo de empleado
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Posting Date [obligatorio]; Purpose [obligatorio]; Advance Amount [obligatorio].

#### Employee Attendance Tool
Patrón: AJUSTE. Campos: Date; Department; Branch; Company.

#### Employee Checkin / Marcación de empleado
Patrón: FICHA. Campos: Employee [obligatorio]; Time [obligatorio]; Log Type; Location / Device ID.

#### Employee Document Type
Patrón: FICHA. Campos: Document Type [obligatorio]; Required from Every Employee; Has a Number; Has an Expiry Date.

#### Employee Feedback Criteria
Patrón: FICHA. Campos: Criteria [obligatorio].

#### Employee Grade
Patrón: FICHA. Campos: Default Salary Structure; Default Base Pay.

#### Employee Grievance
Patrón: CONFIRMA. Campos: Grievance Type [obligatorio]; Date  [obligatorio]; Status [obligatorio]; Description [obligatorio].

#### Employee Health Insurance
Patrón: FICHA. Campos: Health Insurance Name [obligatorio].

#### Employee Onboarding / Incorporación de empleado
Patrón: CONFIRMA. Campos: Job Offer [obligatorio]; Employee Name [obligatorio]; Date of Joining [obligatorio]; Company [obligatorio].

#### Employee Onboarding Template
Patrón: FICHA. Campos: Title [obligatorio]; Company; Department; Designation.

#### Employee Performance Feedback
Patrón: CONFIRMA. Campos: Added On [obligatorio]; For Employee [obligatorio]; Appraisal [obligatorio]; Reviewer [obligatorio].

#### Employee Promotion
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Promotion Date [obligatorio]; Company; Current CTC.

#### Employee Referral
Patrón: CONFIRMA. Campos: First Name  [obligatorio]; Last Name [obligatorio]; Date [obligatorio]; For Designation  [obligatorio].

#### Employee Separation / Salida de empleado
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Company [obligatorio]; Separation Begins On [obligatorio]; Notify users by email.

#### Employee Separation Template
Patrón: FICHA. Campos: Title [obligatorio]; Company; Department; Designation.

#### Employee Skill Map
Patrón: FICHA. Campos: Employee; Employee Name; Designation; Employee Skills.

#### Employee Transfer
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Transfer Date [obligatorio]; Employee Transfer Detail [obligatorio]; Company.

#### Employment Type
Patrón: FICHA. Campos: Employment Type [obligatorio].

#### Exit Interview
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Company [obligatorio]; Status [obligatorio]; Date.

#### Expense Claim / Rendición de gastos
Patrón: CONFIRMA. Campos: Series [obligatorio]; From Employee [obligatorio]; Expenses [obligatorio]; Posting Date [obligatorio].

#### Expense Claim Type
Patrón: FICHA. Campos: Expense Claim Type [obligatorio]; Description; Accounts; Deferred Expense Account.

#### Full and Final Statement
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Transaction Date [obligatorio].

#### Goal
Patrón: FICHA. Campos: Employee [obligatorio]; Start Date [obligatorio]; Goal [obligatorio]; Progress.

#### Grievance Type
Patrón: FICHA. Campos: Description.

#### HR Settings
Patrón: AJUSTE. Campos: Retirement Age (In Years); Employee Naming By; Expense Approver Mandatory In Expense Claim; Leave Approver Mandatory In Leave Application.

#### HR Telemetry Milestone
Patrón: CONSULTA. Campos: Event [obligatorio].

#### Holiday List Assignment
Patrón: CONFIRMA. Campos: Holiday List [obligatorio]; Naming Series [obligatorio]; Assigned To [obligatorio]; Applicable For [obligatorio].

#### Interest
Patrón: FICHA. Campos: Interest [obligatorio].

#### Interview
Patrón: CONFIRMA. Campos: Job Applicant [obligatorio]; Status [obligatorio]; Scheduled On [obligatorio]; From Time [obligatorio].

#### Interview Feedback
Patrón: CONFIRMA. Campos: Interview [obligatorio]; Interviewer [obligatorio]; Result [obligatorio].

#### Interview Type
Patrón: FICHA. Campos: Expected Skillset [obligatorio]; Designation; Expected Average Rating; Interviewers.

#### Job Applicant / Candidato
Patrón: FICHA. Campos: Full Name [obligatorio]; Email Address [obligatorio]; Status [obligatorio]; Job Opening.

#### Job Applicant Source
Patrón: FICHA. Campos: Source Name [obligatorio]; Details.

#### Job Offer / Oferta de empleo
Patrón: CONFIRMA. Campos: Applicant Name [obligatorio]; Applicant Email Address [obligatorio]; Company [obligatorio]; Offer Date [obligatorio].

#### Job Offer Term Template
Patrón: FICHA. Campos: Title; Offer Terms.

#### Job Opening / Vacante
Patrón: FICHA. Campos: Job Title [obligatorio]; Company [obligatorio]; Designation [obligatorio]; Department.

#### Job Opening Template
Patrón: FICHA. Campos: Template Title [obligatorio]; Department; Employment Type; Location.

#### Job Requisition
Patrón: FICHA. Campos: Designation [obligatorio]; No of. Positions [obligatorio]; Expected Compensation [obligatorio]; Status [obligatorio].

#### KRA
Patrón: FICHA. Campos: Title [obligatorio]; Description.

#### Leave Adjustment
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Leave Type [obligatorio]; Series [obligatorio]; Posting Date [obligatorio].

#### Leave Allocation / Asignación de permisos
Patrón: CONFIRMA. Campos: Series [obligatorio]; Employee [obligatorio]; Leave Type [obligatorio]; From Date [obligatorio].

#### Leave Application / Solicitud de permiso
Patrón: CONFIRMA. Campos: Series [obligatorio]; Employee [obligatorio]; Leave Type [obligatorio]; From Date [obligatorio].

#### Leave Block List
Patrón: FICHA. Campos: Leave Block List Name [obligatorio]; Company [obligatorio]; Leave Block List Dates [obligatorio]; Applies to Company.

#### Leave Control Panel
Patrón: AJUSTE. Campos: Company; Employment Type; Branch; Department.

#### Leave Encashment
Patrón: CONFIRMA. Campos: Leave Period [obligatorio]; Employee [obligatorio]; Leave Type [obligatorio]; Company [obligatorio].

#### Leave Ledger Entry
Patrón: CONSULTA. Campos: Employee; Employee Name; Leave Type; Transaction Type.

#### Leave Period
Patrón: FICHA. Campos: From Date [obligatorio]; To Date [obligatorio]; Company [obligatorio]; Is Active.

#### Leave Policy
Patrón: CONFIRMA. Campos: Leave Policy Details [obligatorio]; Leave Policy Name [obligatorio].

#### Leave Policy Assignment
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Leave Policy [obligatorio]; Effective From [obligatorio]; Effective To [obligatorio].

#### Leave Type / Tipo de permiso
Patrón: FICHA. Campos: Leave Type Name [obligatorio]; Maximum Leave Allocation Allowed per Leave Period; Allow Leave Application After (Calendar Days); Maximum Consecutive Leaves Allowed.

#### Offer Term
Patrón: FICHA. Campos: Offer Term [obligatorio].

#### Overtime Slip
Patrón: CONFIRMA. Campos: Posting Date [obligatorio]; Employee [obligatorio]; Company [obligatorio]; Overtime Details [obligatorio].

#### Overtime Type
Patrón: FICHA. Campos: Overtime Salary Component [obligatorio]; Standard Multiplier [obligatorio]; Apply for Weekend [obligatorio]; Applicable Salary Components.

#### PWA Notification
Patrón: CONSULTA. Campos: From User; To User; Message; Seen.

#### Purpose of Travel
Patrón: FICHA. Campos: Purpose of Travel.

#### Shift Assignment / Asignación de turno
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Shift Type [obligatorio]; Company [obligatorio]; Start Date [obligatorio].

#### Shift Assignment Tool
Patrón: AJUSTE. Campos: Action [obligatorio]; Company [obligatorio]; Shift Type; Status.

#### Shift Location
Patrón: FICHA. Campos: Location Name [obligatorio]; Checkin Radius; Longitude; Geolocation.

#### Shift Request
Patrón: CONFIRMA. Campos: Shift Type [obligatorio]; Employee [obligatorio]; Company [obligatorio]; From Date [obligatorio].

#### Shift Schedule
Patrón: CONFIRMA. Campos: Frequency [obligatorio]; Repeat On Days [obligatorio]; Shift Type [obligatorio].

#### Shift Schedule Assignment
Patrón: FICHA. Campos: Employee [obligatorio]; Shift Schedule [obligatorio]; Enabled; Create Shifts After.

#### Shift Type / Tipo de turno
Patrón: FICHA. Campos: Start Time [obligatorio]; End Time [obligatorio]; Holiday List; Determine Check-in and Check-out.

#### Skill
Patrón: FICHA. Campos: Skill Name; Description.

#### Staffing Plan
Patrón: CONFIRMA. Campos: Company [obligatorio]; From Date [obligatorio]; To Date [obligatorio]; Staffing Details [obligatorio].

#### Training Event / Evento de formación
Patrón: CONFIRMA. Campos: Event Name [obligatorio]; Event Status [obligatorio]; Type [obligatorio]; Location [obligatorio].

#### Training Feedback
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Training Event [obligatorio]; Feedback [obligatorio]; Employee Name.

#### Training Program
Patrón: FICHA. Campos: Training Program [obligatorio]; Company [obligatorio]; Description [obligatorio]; Status.

#### Training Result
Patrón: CONFIRMA. Campos: Training Event [obligatorio]; Employees.

#### Travel Request / Solicitud de viaje
Patrón: CONFIRMA. Campos: Travel Type [obligatorio]; Purpose of Travel [obligatorio]; Employee [obligatorio]; Travel Funding.

#### Vehicle Log
Patrón: CONSULTA. Campos: Series [obligatorio]; License Plate [obligatorio]; Employee [obligatorio]; Date [obligatorio].

#### Vehicle Service Item
Patrón: FICHA. Campos: Service Item [obligatorio].

### hrms / Nómina

#### Additional Salary
Patrón: CONFIRMA. Campos: Series [obligatorio]; Employee [obligatorio]; Salary Component [obligatorio]; Amount [obligatorio].

#### Arrear
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Company [obligatorio]; Payroll Period [obligatorio]; Payroll Date [obligatorio].

#### Bulk Salary Structure Assignment
Patrón: AJUSTE. Campos: Salary Structure [obligatorio]; From Date [obligatorio]; Income Tax Slab; Payroll Payable Account.

#### Employee Benefit Application
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Date [obligatorio]; Payroll Period [obligatorio]; Flexible Benefits [obligatorio].

#### Employee Benefit Claim
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Claim Benefit For [obligatorio]; Claimed Amount [obligatorio]; Company [obligatorio].

#### Employee Benefit Ledger
Patrón: CONSULTA. Campos: Employee; Employee Name; Company; Transaction Type.

#### Employee Incentive
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Incentive Amount [obligatorio]; Payroll Date [obligatorio]; Salary Component [obligatorio].

#### Employee Other Income
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Payroll Period [obligatorio]; Company [obligatorio]; Amount [obligatorio].

#### Employee Tax Exemption Category
Patrón: ESPECIAL. Campos: Max Exemption Amount; Is Active; Description.

#### Employee Tax Exemption Declaration
Patrón: ESPECIAL. Campos: Employee [obligatorio]; Payroll Period [obligatorio]; Currency [obligatorio]; Company.

#### Employee Tax Exemption Proof Submission
Patrón: ESPECIAL. Campos: Employee [obligatorio]; Submission Date [obligatorio]; Payroll Period [obligatorio]; Currency [obligatorio].

#### Employee Tax Exemption Sub Category
Patrón: ESPECIAL. Campos: Tax Exemption Category [obligatorio]; Max Exemption Amount; Is Active; Description.

#### Gratuity
Patrón: ESPECIAL. Campos: Employee [obligatorio]; Posting date [obligatorio]; Gratuity Rule [obligatorio]; Current Work Experience.

#### Gratuity Rule
Patrón: ESPECIAL. Campos: Calculate Gratuity Amount Based On [obligatorio]; Applicable Earnings Component [obligatorio]; Current Work Experience [obligatorio]; Disable.

#### Income Tax Slab
Patrón: ESPECIAL. Campos: Effective from [obligatorio]; Taxable Salary Slabs [obligatorio]; Currency [obligatorio]; Allow Tax Exemption.

#### Payroll Correction
Patrón: ESPECIAL. Campos: Employee [obligatorio]; Company [obligatorio]; Payroll Period [obligatorio]; Select Month for LWP Reversal [obligatorio].

#### Payroll Entry / Proceso de nómina
Patrón: CONFIRMA. Campos: Posting Date [obligatorio]; Company [obligatorio]; Start Date [obligatorio]; End Date [obligatorio].

#### Payroll Period / Período de nómina
Patrón: FICHA. Campos: Company [obligatorio]; Start Date [obligatorio]; End Date [obligatorio]; Payroll Periods.

#### Payroll Settings
Patrón: AJUSTE. Campos: Calculate Payroll Working Days Based On; Max working hours against Timesheet; Include holidays in Total no. of Working Days; Disable Rounded Total.

#### Retention Bonus
Patrón: CONFIRMA. Campos: Company [obligatorio]; Employee [obligatorio]; Bonus Payment Date [obligatorio]; Bonus Amount [obligatorio].

#### Salary Component / Concepto salarial
Patrón: FICHA. Campos: Name [obligatorio]; Abbr [obligatorio]; Type [obligatorio]; Is Tax Applicable.

#### Salary Slip / Recibo de salario
Patrón: CONFIRMA. Campos: Posting Date [obligatorio]; Employee [obligatorio]; Employee Name [obligatorio]; Company [obligatorio].

#### Salary Structure / Estructura salarial
Patrón: CONFIRMA. Campos: Company [obligatorio]; Is Active [obligatorio]; Currency [obligatorio]; Letter Head.

#### Salary Structure Assignment / Asignación de estructura salarial
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Salary Structure [obligatorio]; From Date [obligatorio]; Company [obligatorio].

#### Salary Withholding
Patrón: CONFIRMA. Campos: Employee [obligatorio]; Number of Withholding Cycles [obligatorio]; Posting Date [obligatorio]; From Date [obligatorio].

## Anexo C Todos los reportes

Se incluyen los 228 reportes registrados por nombre exacto. Uso común: buscar, completar los filtros obligatorios que muestre el reporte, ejecutar o actualizar y contrastar con el documento de origen. Revisa el apartado 39. El tipo de implementación no demuestra compatibilidad SQLite ni permiso de acceso.

### Accounts
- Account Balance | Referencia: Bank Account | Script Report
- Accounts Payable | Referencia: Purchase Invoice | Script Report
- Accounts Payable Summary | Referencia: Purchase Invoice | Script Report
- Accounts Receivable | Referencia: Sales Invoice | Script Report
- Accounts Receivable Summary | Referencia: Sales Invoice | Script Report
- Asset Depreciation Ledger | Referencia: Asset | Script Report
- Asset Depreciations and Balances | Referencia: Asset | Script Report
- Balance Sheet | Referencia: GL Entry | Script Report
- Bank Clearance Summary | Referencia: Journal Entry | Script Report
- Bank Reconciliation Statement | Referencia: Journal Entry | Script Report
- Billed Items To Be Received | Referencia: Purchase Invoice | Script Report
- Budget Variance Report | Referencia: Cost Center | Script Report
- Calculated Discount Mismatch | Referencia: Sales Invoice | Script Report
- Cash Flow | Referencia: GL Entry | Script Report
- Cheques and Deposits Incorrectly cleared | Referencia: Payment Entry | Script Report
- Consolidated Accounts Payable | Referencia: Purchase Invoice | Script Report
- Consolidated Accounts Payable Summary | Referencia: Purchase Invoice | Script Report
- Consolidated Accounts Receivable | Referencia: Sales Invoice | Script Report
- Consolidated Accounts Receivable Summary | Referencia: Sales Invoice | Script Report
- Consolidated Financial Statement | Referencia: Account | Script Report
- Consolidated Trial Balance | Referencia: GL Entry | Script Report
- Custom Financial Statement | Referencia: GL Entry | Script Report
- Customer Ledger Summary | Referencia: Sales Invoice | Script Report
- Day Book | Referencia: GL Entry | Script Report
- Deferred Revenue and Expense | Referencia: GL Entry | Script Report
- Delivered Items To Be Billed | Referencia: Sales Invoice | Script Report
- Dimension-wise Accounts Balance Report | Referencia: GL Entry | Script Report
- Financial Ratios | Referencia: Account | Script Report
- General Ledger | Referencia: GL Entry | Script Report
- General and Payment Ledger Comparison | Referencia: GL Entry | Script Report
- Gross Profit | Referencia: Sales Invoice | Script Report
- Gross and Net Profit Report | Referencia: GL Entry | Script Report
- Inactive Sales Items | Referencia: Sales Invoice | Script Report
- Invalid Ledger Entries | Referencia: GL Entry | Script Report
- Item-wise Purchase Register | Referencia: Purchase Invoice | Script Report
- Item-wise Sales Register | Referencia: Sales Invoice | Script Report
- POS Register | Referencia: POS Invoice | Script Report
- Payment Ledger | Referencia: Payment Ledger Entry | Script Report
- Payment Period Based On Invoice Date | Referencia: Journal Entry | Script Report
- Profit and Loss Statement | Referencia: GL Entry | Script Report
- Profitability Analysis | Referencia: GL Entry | Script Report
- Purchase Invoice Trends | Referencia: Purchase Invoice | Script Report
- Purchase Register | Referencia: Purchase Invoice | Script Report
- Received Items To Be Billed | Referencia: Purchase Invoice | Script Report
- Sales Invoice Trends | Referencia: Sales Invoice | Script Report
- Sales Partners Commission | Referencia: Sales Invoice | Script Report
- Sales Payment Summary | Referencia: Sales Invoice | Script Report
- Sales Register | Referencia: Sales Invoice | Script Report
- Share Balance | Referencia: Share Transfer | Script Report
- Share Ledger | Referencia: Share Transfer | Script Report
- Supplier Ledger Summary | Referencia: Purchase Invoice | Script Report
- TDS Computation Summary | Referencia: Purchase Invoice | Script Report
- Tax Withholding Details | Referencia: Purchase Invoice | Script Report
- Trial Balance | Referencia: GL Entry | Script Report
- Trial Balance (Simple) | Referencia: GL Entry | Query Report
- Trial Balance for Party | Referencia: GL Entry | Script Report
- Voucher-wise Balance | Referencia: GL Entry | Script Report
### Assets
- Asset Activity | Referencia: Asset Activity | Report Builder
- Asset Maintenance | Referencia: Asset Maintenance | Report Builder
- Fixed Asset Register | Referencia: Asset | Script Report
### Buying
- Item-wise Purchase History | Referencia: Purchase Order | Script Report
- Procurement Tracker | Referencia: Purchase Order | Script Report
- Purchase Analytics | Referencia: Purchase Order | Script Report
- Purchase Order Analysis | Referencia: Purchase Order | Script Report
- Purchase Order Trends | Referencia: Purchase Order | Script Report
- Requested Items to Order and Receive | Referencia: Material Request | Script Report
- Subcontract Order Summary | Referencia: Subcontracting Order | Script Report
- Subcontracted Item To Be Received | Referencia: Subcontracting Order | Script Report
- Subcontracted Raw Materials To Be Transferred | Referencia: Subcontracting Order | Script Report
- Supplier Quotation Comparison | Referencia: Supplier Quotation | Script Report
### CRM
- Campaign Efficiency | Referencia: Lead | Script Report
- First Response Time for Opportunity | Referencia: Opportunity | Script Report
- Lead Conversion Time | Referencia: Opportunity | Script Report
- Lead Details | Referencia: Lead | Script Report
- Lead Owner Efficiency | Referencia: Lead | Script Report
- Lost Opportunity | Referencia: Opportunity | Script Report
- Opportunity Summary by Sales Stage | Referencia: Opportunity | Script Report
- Prospects Engaged But Not Converted | Referencia: Lead | Script Report
- Sales Pipeline Analytics | Referencia: Opportunity | Script Report
### Contacts
- Addresses And Contacts | Referencia: Address | Script Report
### Core
- Database Storage Usage By Tables | Referencia: Error Log | Script Report
- Document Share Report | Referencia: DocShare | Report Builder
- Permitted Documents For User | Referencia: User | Script Report
- Prepared Report Analytics | Referencia: Prepared Report | Script Report
- User Doctype Permissions | Referencia: User | Script Report
### Custom
- Audit System Hooks | Referencia: Property Setter | Script Report
### Desk
- ToDo | Referencia: ToDo | Script Report
### HR
- Appraisal Overview | Referencia: Appraisal | Script Report
- Employee Advance Summary | Referencia: Employee Advance | Script Report
- Employee Analytics | Referencia: Employee | Script Report
- Employee Birthday | Referencia: Employee | Script Report
- Employee Exits | Referencia: Exit Interview | Script Report
- Employee Hours Utilization Based On Timesheet | Referencia: Timesheet | Script Report
- Employee Information | Referencia: Employee | Report Builder
- Employee Leave Balance | Referencia: Employee | Script Report
- Employee Leave Balance Summary | Referencia: Employee | Script Report
- Employees working on a holiday | Referencia: Attendance | Script Report
- Leave Ledger | Referencia: Leave Ledger Entry | Script Report
- Monthly Attendance Sheet | Referencia: Attendance | Script Report
- Project Profitability | Referencia: Timesheet | Script Report
- Recruitment Analytics | Referencia: Staffing Plan | Script Report
- Shift Attendance | Referencia: Attendance | Script Report
- Unpaid Expense Claim | Referencia: Expense Claim | Script Report
- Vehicle Expenses | Referencia: Vehicle | Script Report
### Maintenance
- Maintenance Schedules | Referencia: Maintenance Schedule | Query Report
### Manufacturing
- BOM Explorer | Referencia: BOM | Script Report
- BOM Operations Time | Referencia: BOM | Script Report
- BOM Stock Analysis | Referencia: BOM | Script Report
- BOM Variance Report | Referencia: Stock Entry | Script Report
- Completed Work Orders | Referencia: Work Order | Query Report
- Cost of Poor Quality Report | Referencia: Job Card | Script Report
- Downtime Analysis | Referencia: Downtime Entry | Script Report
- Exponential Smoothing Forecasting | Referencia: Sales Order | Script Report
- Issued Items Against Work Order | Referencia: Work Order | Query Report
- Job Card Summary | Referencia: Job Card | Script Report
- Material Requirements Planning Report | Referencia: Master Production Schedule | Script Report
- Open Work Orders | Referencia: Work Order | Query Report
- Process Loss Report | Referencia: Work Order | Script Report
- Production Analytics | Referencia: Work Order | Script Report
- Production Plan Summary | Referencia: Production Plan | Script Report
- Production Planning Report | Referencia: Work Order | Script Report
- Quality Inspection Summary | Referencia: Quality Inspection | Script Report
- Work Order Consumed Materials | Referencia: Work Order | Script Report
- Work Order Stock Report | Referencia: Work Order | Script Report
- Work Order Summary | Referencia: Work Order | Script Report
- Work Orders in Progress | Referencia: Work Order | Query Report
### Payroll
- Accrued Earnings Report | Referencia: Employee Benefit Ledger | Script Report
- Bank Remittance | Referencia: Payroll Entry | Script Report
- Employee CTC Break-up | Referencia: Salary Slip | Script Report
- Income Tax Computation | Referencia: Salary Slip | Script Report
- Income Tax Deductions | Referencia: Salary Slip | Script Report
- Salary Payments Based On Payment Mode | Referencia: Salary Slip | Script Report
- Salary Payments via ECS | Referencia: Salary Slip | Script Report
- Salary Register | Referencia: Salary Slip | Script Report
### Projects
- Daily Timesheet Summary | Referencia: Timesheet | Script Report
- Delayed Tasks Summary | Referencia: Task | Script Report
- Project Summary | Referencia: Project | Script Report
- Project wise Stock Tracking | Referencia: Project | Script Report
- Timesheet Billing Summary | Referencia: Timesheet | Script Report
### Quality Management
- Review | Referencia: Quality Action | Script Report
### Regional
- Electronic Invoice Register | Referencia: Sales Invoice | Script Report
- IRS 1099 | Referencia: Supplier | Script Report
- UAE VAT 201 | Referencia: GL Entry | Script Report
- VAT Audit Report | Referencia: GL Entry | Script Report
### Selling
- Address And Contacts | Referencia: Address | Script Report
- Available Stock for Packing Items | Referencia: Product Bundle | Script Report
- Customer Acquisition and Loyalty | Referencia: Customer | Script Report
- Customer Credit Balance | Referencia: Customer | Script Report
- Customer-wise Item Price | Referencia: Customer | Script Report
- Customers Without Any Sales Transactions | Referencia: Customer | Script Report
- Inactive Customers | Referencia: Sales Order | Script Report
- Item-wise Sales History | Referencia: Sales Order | Script Report
- Lost Quotations | Referencia: Quotation | Script Report
- Payment Terms Status for Sales Order | Referencia: Sales Order | Script Report
- Pending SO Items For Purchase Request | Referencia: Sales Order | Script Report
- Quotation Trends | Referencia: Quotation | Script Report
- Sales Analytics | Referencia: Sales Order | Script Report
- Sales Order Analysis | Referencia: Sales Order | Script Report
- Sales Order Trends | Referencia: Sales Order | Script Report
- Sales Partner Commission Summary | Referencia: Sales Order | Script Report
- Sales Partner Target Variance based on Item Group | Referencia: Sales Order | Script Report
- Sales Partner Transaction Summary | Referencia: Sales Order | Script Report
- Sales Person Commission Summary | Referencia: Sales Order | Script Report
- Sales Person Target Variance Based On Item Group | Referencia: Sales Order | Script Report
- Sales Person-wise Transaction Summary | Referencia: Sales Order | Script Report
- Territory Target Variance Based On Item Group | Referencia: Sales Order | Script Report
- Territory-wise Sales | Referencia: Opportunity | Script Report
### Stock
- Available Batch Report | Referencia: Stock Ledger Entry | Script Report
- Available Serial No | Referencia: Stock Ledger Entry | Script Report
- BOM Search | Referencia: BOM | Script Report
- Batch Item Expiry Status | Referencia: Stock Ledger Entry | Script Report
- Batch-Wise Balance History | Referencia: Stock Ledger Entry | Script Report
- COGS By Item Group | Referencia: GL Entry | Script Report
- Delayed Item Report | Referencia: Delivery Note | Script Report
- Delayed Order Report | Referencia: Delivery Note | Script Report
- Delivery Note Trends | Referencia: Delivery Note | Script Report
- FIFO Queue vs Qty After Transaction Comparison | Referencia: Stock Ledger Entry | Script Report
- Incorrect Balance Qty After Transaction | Referencia: Stock Ledger Entry | Script Report
- Incorrect Serial No Valuation | Referencia: Stock Ledger Entry | Script Report
- Incorrect Serial and Batch Bundle | Referencia: Serial and Batch Bundle | Script Report
- Incorrect Stock Value Report | Referencia: Stock Ledger Entry | Script Report
- Item Balance (Simple) | Referencia: Bin | Script Report
- Item Price Stock | Referencia: Item | Script Report
- Item Prices | Referencia: Stock Ledger Entry | Script Report
- Item Shortage Report | Referencia: Bin | Script Report
- Item Variant Details | Referencia: Item | Script Report
- Item Where Used | Referencia: Item | Script Report
- Item Wise Consumption | Referencia: Stock Ledger Entry | Script Report
- Item-wise Price List Rate | Referencia: Item Price | Report Builder
- Items To Be Requested | Referencia: Material Request | Script Report
- Itemwise Recommended Reorder Level | Referencia: Item | Script Report
- Landed Cost Report | Referencia: Landed Cost Voucher | Script Report
- Material Requests for which Supplier Quotations are not created | Referencia: Material Request | Query Report
- Negative Batch Report | Referencia: Serial and Batch Bundle | Script Report
- Product Bundle Balance | Referencia: Stock Ledger Entry | Script Report
- Purchase Receipt Trends | Referencia: Purchase Receipt | Script Report
- Requested Items To Be Transferred | Referencia: Stock Entry | Query Report
- Reserved Stock | Referencia: Stock Reservation Entry | Script Report
- Serial No Ledger | Referencia: Stock Ledger Entry | Script Report
- Serial No Service Contract Expiry | Referencia: Serial No | Report Builder
- Serial No Status | Referencia: Serial No | Report Builder
- Serial No Warranty Expiry | Referencia: Serial No | Report Builder
- Serial No and Batch Traceability | Referencia: Serial and Batch Bundle | Script Report
- Serial and Batch Summary | Referencia: Serial and Batch Bundle | Script Report
- Stock Ageing | Referencia: Item | Script Report
- Stock Analytics | Referencia: Stock Entry | Script Report
- Stock Balance | Referencia: Stock Ledger Entry | Script Report
- Stock Ledger | Referencia: Stock Ledger Entry | Script Report
- Stock Ledger Entries of Cancelled Vouchers | Referencia: Stock Ledger Entry | Script Report
- Stock Ledger Invariant Check | Referencia: Stock Ledger Entry | Script Report
- Stock Ledger Variance | Referencia: Stock Ledger Entry | Script Report
- Stock Projected Qty | Referencia: Item | Script Report
- Stock Qty vs Batch Qty | Referencia: Item | Script Report
- Stock Qty vs Serial No Count | Referencia: Item | Script Report
- Stock Valuation Comparison | Referencia: Stock Ledger Entry | Script Report
- Stock and Account Value Comparison | Referencia: Stock Ledger Entry | Script Report
- Total Stock Summary | Referencia: Stock Entry | Script Report
- Warehouse Wise Stock Balance | Referencia: Stock Ledger Entry | Script Report
- Warehouse wise Item Balance Age and Value | Referencia: Stock Ledger Entry | Script Report
### Subcontracting
- Subcontracted Items To Be Delivered | Referencia: Subcontracting Inward Order | Script Report
- Subcontracted Raw Materials To Be Received | Referencia: Subcontracting Inward Order | Script Report
- Subcontracting Inward Order Summary | Referencia: Subcontracting Inward Order | Script Report
### Support
- First Response Time for Issues | Referencia: Issue | Script Report
- Issue Analytics | Referencia: Issue | Script Report
- Issue Summary | Referencia: Issue | Script Report
- Support Hour Distribution | Referencia: Issue | Script Report
### Utilities
- YouTube Interactions | Referencia: Video | Script Report
### Website
- Website Analytics | Referencia: Web Page View | Script Report
## Anexo D Espacios de trabajo y páginas especiales

Los 33 espacios agrupan accesos; abrir uno no confirma documentos ni activa un módulo. Selecciona el espacio en la barra lateral. Si no aparece, revisa tu perfil y permisos con el administrador. Las 25 páginas especiales pueden ofrecer herramientas distintas de un formulario; abre su acceso en el módulo correspondiente.

- Espacio Accounting | Accounts
- Espacio Assets | Assets
- Espacio Buying | Buying
- Espacio CRM | CRM
- Espacio ERPNext Settings | Setup
- Espacio Financial Reports | Accounts
- Espacio Home | Setup
- Espacio Invoicing | Accounts
- Espacio Manufacturing | Manufacturing
- Espacio Payments | Accounts
- Espacio Projects | Projects
- Espacio Quality | Quality Management
- Espacio Selling | Selling
- Espacio Stock | Stock
- Espacio Support | Support
- Espacio Automation | Automation
- Espacio Build | Build
- Espacio Email | Email
- Espacio Flow | Flow
- Espacio Integrations | Integrations
- Espacio Printing | Printing
- Espacio System | System
- Espacio Users | Users
- Espacio Website | Website
- Espacio Expenses | Expenses
- Espacio HR Setup | HR Setup
- Espacio Leaves | Leaves
- Espacio Payroll | Payroll
- Espacio Performance | Performance
- Espacio Recruitment | Recruitment
- Espacio Shift & Attendance | Shift and Attendance
- Espacio Tax & Benefits | Tax and Benefits
- Espacio Tenure | Tenure
- Página component-explorer | Explorador de componentes para desarrollo. No corresponde a operación de ventas o contabilidad.
- Página dashboard-view | Consulta el panel y sus fuentes y filtros. Contrasta indicadores con reportes de origen.
- Página permission-manager | Administración de permisos; revisa roles y prueba el acceso con una cuenta de prueba. Apartado 34.
- Página backups | Página del framework. Para la copia Desktop validada utiliza Archivo > Crear copia de seguridad; no supone una restauración guiada.
- Página desktop | Abre la navegación de escritorio y selecciona el espacio de trabajo permitido.
- Página notifications | Consulta avisos y abre el documento relacionado; recibir un aviso no confirma una tarea.
- Página profile | Revisa el perfil de tu sesión y cambia únicamente los datos autorizados.
- Página search | Busca documentos u opciones por su nombre y revisa el resultado correcto antes de editar.
- Página setup-wizard | Asistente de preparación inicial. No repetir sobre el sitio preparado ni modificar país o empresa para practicar.
- Página workspace-restore | Herramienta administrativa de espacios de trabajo; no es una recuperación de la base de datos.
- Página employee-profile | Consulta el perfil del empleado según permisos. Usa solo datos ficticios en esta capacitación.
- Página organizational-chart | Revisa la jerarquía preparada de empleados; no altera por sí sola sus contratos ni permisos.
- Página bom-browser | Consulta la estructura de una BOM preparada. No confirma ni produce artículos por sí sola.
- Página bom-comparison-tool | Selecciona recetas compatibles y revisa diferencias de materiales u operaciones con producción.
- Página visual-plant-floor | Consulta o gestiona la vista de planta según la configuración y permisos. Requiere preparación del módulo de fabricación.
- Página print | Abre la impresión del documento desde su formulario y comprueba formato, destinatario e importes.
- Página print-format-builder | Encargado: prepara un formato de impresión y comprueba su resultado con documentos ficticios.
- Página print-format-builder-beta | Constructor alternativo de formatos. Requiere pruebas; no reemplaces un formato aprobado sin revisar.
- Página report-print | Abre desde el reporte correspondiente y revisa filtros, columnas y páginas antes de imprimir.
- Página point-of-sale | Sigue el apartado 15. Requiere perfil y apertura de caja preparados; comprueba artículos, medios de pago y comprobante antes de terminar.
- Página sales-funnel | Revisa el embudo comercial y sus criterios. No equivale a ventas contabilizadas.
- Página stock-balance | Consulta la herramienta de saldo con los filtros que muestre y contrasta el resultado con los movimientos.
- Página valuation-rate-breakdown | Herramienta de valoración para revisión especializada; identifica artículo y documento antes de interpretar sus costos.
- Página warehouse-capacity-summary | Consulta capacidades y ubicaciones cuando estén configuradas; no modifica por sí sola un conteo físico.
- Página workflow-builder | Administrador: diseña estados y transiciones y prueba con usuarios y documentos ficticios antes de activar.
## Anexo E Todas las tablas de filas

Estos 430 tipos de fila forman parte de otros documentos. No son 430 pantallas adicionales para operar. Para usarlos abre el documento padre, localiza su tabla, añade o modifica la fila, revisa sus columnas y guarda o confirma el padre según su flujo. El HTML permite consultar todos los campos de cada fila.

### erpnext / Accounts
- Accounting Dimension Detail | Se usa en: Accounting Dimension / Dimension Defaults.
- Advance Taxes and Charges | Se usa en: Payment Entry / Advance Taxes and Charges.
- Allowed Dimension | Se usa en: Accounting Dimension Filter / Applicable Dimension.
- Allowed To Transact With | Se usa en: Supplier / Allowed to transact with; Customer / Allowed to transact with.
- Applicable On Account | Se usa en: Accounting Dimension Filter / Applicable On Account.
- Bank Clearance Detail | Se usa en: Bank Clearance / Payment Entries.
- Bank Statement Import Log Column Map | Se usa en: Bank Statement Import Log / Column Mapping.
- Bank Transaction Mapping | Se usa en: Bank / Bank Transaction Mapping.
- Bank Transaction Payments | Se usa en: Bank Transaction / Payment Entries.
- Bank Transaction Rule Accounts | Se usa en: Bank Transaction Rule / Accounts.
- Bank Transaction Rule Description Conditions | Se usa en: Bank Transaction Rule / Description Rules.
- Budget Account | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Budget Distribution | Se usa en: Budget / Budget Distribution.
- Campaign Item | Se usa en: Promotional Scheme / Campaign.
- Cashier Closing Payments | Se usa en: Cashier Closing / Payments.
- Closed Document | Se usa en: Accounting Period / Closed Documents.
- Cost Center Allocation Percentage | Se usa en: Cost Center Allocation / Cost Center Allocation Percentages.
- Currency Exchange Settings Details | Se usa en: Currency Exchange Settings / Parameters.
- Currency Exchange Settings Result | Se usa en: Currency Exchange Settings / Result Key.
- Customer Group Item | Se usa en: Promotional Scheme / Customer Group.
- Customer Item | Se usa en: Promotional Scheme / Customer.
- Discounted Invoice | Se usa en: Invoice Discounting / Invoices.
- Dunning Letter Text | Se usa en: Dunning Type / dunning_letter_text.
- Exchange Rate Revaluation Account | Se usa en: Exchange Rate Revaluation / Exchange Rate Revaluation Account.
- Financial Report Row | Se usa en: Financial Report Template / Report Line Items.
- Fiscal Year Company | Se usa en: Fiscal Year / Companies.
- Item Tax Template Detail | Se usa en: Item Tax Template / Tax Rates.
- Item Wise Tax Detail | Se usa en: POS Invoice / Item Wise Tax Details; Purchase Invoice / Item Wise Tax Details; Sales Invoice / Item Wise Tax Details y otros.
- Journal Entry Account | Se usa en: Journal Entry / Accounting Entries.
- Journal Entry Template Account | Se usa en: Journal Entry Template / Accounting Entries.
- Ledger Health Monitor Company | Se usa en: Ledger Health Monitor / companies.
- Ledger Merge Accounts | Se usa en: Ledger Merge / Accounts to Merge.
- Loyalty Point Entry Redemption | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Loyalty Program Collection | Se usa en: Loyalty Program / Collection Rules.
- Mode of Payment Account | Se usa en: Mode of Payment / Accounts.
- Monthly Distribution Percentage | Se usa en: Monthly Distribution / Monthly Distribution Percentages.
- Opening Invoice Creation Tool Item | Se usa en: Opening Invoice Creation Tool / invoices.
- Overdue Payment | Se usa en: Dunning / Overdue Payments.
- POS Closing Entry Detail | Se usa en: POS Closing Entry / Payment Reconciliation.
- POS Closing Entry Taxes | Se usa en: POS Closing Entry / Taxes.
- POS Customer Group | Se usa en: POS Profile / Customer Groups.
- POS Field | Se usa en: POS Settings / POS Additional Fields.
- POS Invoice Item | Se usa en: POS Invoice / Items.
- POS Invoice Reference | Se usa en: POS Closing Entry / POS Transactions; POS Invoice Merge Log / POS Invoices.
- POS Item Group | Se usa en: POS Profile / Item Groups.
- POS Opening Entry Detail | Se usa en: POS Opening Entry / Opening Balance Details.
- POS Payment Method | Se usa en: POS Profile / Payment Methods.
- POS Profile User | Se usa en: POS Profile / Applicable for Users.
- POS Search Fields | Se usa en: POS Settings / POS Search Fields.
- PSOA Cost Center | Se usa en: Process Statement Of Accounts / Cost Center.
- PSOA Project | Se usa en: Process Statement Of Accounts / Project.
- Party Account | Se usa en: Supplier / Per-Company Accounts; Customer / Default Accounts; Customer Group / Accounts y otros.
- Payment Entry Deduction | Se usa en: Payment Entry / Payment Deductions or Loss.
- Payment Entry Reference | Se usa en: Payment Entry / Payment References.
- Payment Order Reference | Se usa en: Payment Order / Payment Order Reference.
- Payment Reconciliation Allocation | Se usa en: Payment Reconciliation / Allocation.
- Payment Reconciliation Invoice | Se usa en: Payment Reconciliation / Invoices.
- Payment Reconciliation Payment | Se usa en: Payment Reconciliation / Payments.
- Payment Reference | Se usa en: Payment Request / Payment Reference.
- Payment Schedule | Se usa en: POS Invoice / Payment Schedule; Purchase Invoice / Payment Schedule; Sales Invoice / Payment Schedule y otros.
- Payment Terms Template Detail | Se usa en: Payment Terms Template / Payment Terms.
- Pegged Currency Details | Se usa en: Pegged Currencies / pegged_currency_item.
- Pricing Rule Brand | Se usa en: Pricing Rule / Apply Rule On Brand; Promotional Scheme / Pricing Rule Brand.
- Pricing Rule Detail | Se usa en: POS Invoice / Pricing Rule Detail; Purchase Invoice / Pricing Rule Detail; Sales Invoice / Pricing Rule Detail y otros.
- Pricing Rule Item Code | Se usa en: Pricing Rule / Apply Rule On Item Code; Promotional Scheme / Pricing Rule Item Code.
- Pricing Rule Item Group | Se usa en: Pricing Rule / Apply Rule On Item Group; Promotional Scheme / Pricing Rule Item Group.
- Process Payment Reconciliation Log Allocations | Se usa en: Process Payment Reconciliation Log / Allocations.
- Process Period Closing Voucher Detail | Se usa en: Process Period Closing Voucher / Dates to Process; Process Period Closing Voucher / Opening Balances.
- Process Statement Of Accounts CC | Se usa en: Process Statement Of Accounts / CC To.
- Process Statement Of Accounts Customer | Se usa en: Process Statement Of Accounts / Customers.
- Promotional Scheme Price Discount | Se usa en: Promotional Scheme / Promotional Scheme Price Discount.
- Promotional Scheme Product Discount | Se usa en: Promotional Scheme / Promotional Scheme Product Discount.
- Purchase Invoice Advance | Se usa en: Purchase Invoice / Advances.
- Purchase Invoice Item | Se usa en: Purchase Invoice / Items.
- Purchase Taxes and Charges | Se usa en: Purchase Invoice / Purchase Taxes and Charges; Purchase Taxes and Charges Template / Purchase Taxes and Charges; Purchase Order / Purchase Taxes and Charges y otros.
- Repost Accounting Ledger Items | Se usa en: Repost Accounting Ledger / Vouchers.
- Repost Allowed Types | Se usa en: Accounts Settings / Allowed DocTypes.
- Repost Payment Ledger Items | Se usa en: Repost Payment Ledger / Selected Vouchers.
- Sales Invoice Advance | Se usa en: POS Invoice / Advances; Sales Invoice / Advances.
- Sales Invoice Item | Se usa en: Sales Invoice / Items.
- Sales Invoice Payment | Se usa en: POS Invoice / Sales Invoice Payment; Sales Invoice / Sales Invoice Payment.
- Sales Invoice Reference | Se usa en: POS Closing Entry / Sales Invoice Transactions.
- Sales Invoice Timesheet | Se usa en: POS Invoice / Time Sheets; Sales Invoice / Time Sheets.
- Sales Partner Item | Se usa en: Promotional Scheme / Sales Partner.
- Sales Taxes and Charges | Se usa en: POS Invoice / Sales Taxes and Charges; Sales Invoice / Sales Taxes and Charges; Sales Taxes and Charges Template / Sales Taxes and Charges y otros.
- Share Balance | Se usa en: Shareholder / Share Balance.
- Shipping Rule Condition | Se usa en: Shipping Rule / Shipping Rule Conditions.
- Shipping Rule Country | Se usa en: Shipping Rule / Valid for Countries.
- South Africa VAT Account | Se usa en: South Africa VAT Settings / VAT Accounts.
- Subscription Invoice | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Subscription Plan Detail | Se usa en: Payment Request / Subscription Plans; Subscription / Plans.
- Supplier Group Item | Se usa en: Promotional Scheme / Supplier Group.
- Supplier Item | Se usa en: Promotional Scheme / Supplier.
- Tax Withholding Account | Se usa en: Tax Withholding Category / Accounts.
- Tax Withholding Entry | Se usa en: Journal Entry / Tax Withholding Entries; Payment Entry / Tax Withholding Entries; Purchase Invoice / Tax Withholding Entries y otros.
- Tax Withholding Rate | Se usa en: Tax Withholding Category / Rates.
- Territory Item | Se usa en: Promotional Scheme / Territory.
- Transaction Deletion Record Details | Se usa en: Transaction Deletion Record / Summary.
- Unreconcile Payment Entries | Se usa en: Unreconcile Payment / Allocations.
### erpnext / Assets
- Asset Capitalization Asset Item | Se usa en: Asset Capitalization / Assets.
- Asset Capitalization Service Item | Se usa en: Asset Capitalization / Services.
- Asset Capitalization Stock Item | Se usa en: Asset Capitalization / Stock Items.
- Asset Category Account | Se usa en: Asset Category / Accounts.
- Asset Finance Book | Se usa en: Asset / Finance Books; Asset Category / Finance Books.
- Asset Maintenance Task | Se usa en: Asset Maintenance / Maintenance Tasks.
- Asset Movement Item | Se usa en: Asset Movement / Assets.
- Asset Repair Consumed Item | Se usa en: Asset Repair / Stock Items.
- Asset Repair Purchase Invoice | Se usa en: Asset Repair / Repair Purchase Invoices.
- Depreciation Schedule | Se usa en: Asset Depreciation Schedule / Depreciation Schedule; Asset Shift Allocation / Depreciation Schedule.
- Linked Location | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Maintenance Team Member | Se usa en: Asset Maintenance Team / Maintenance Team Members.
### erpnext / Buying
- Customer Number At Supplier | Se usa en: Supplier / Customer Numbers.
- Purchase Order Item | Se usa en: Purchase Order / Items.
- Purchase Order Item Supplied | Se usa en: Purchase Order / Supplied Items.
- Purchase Receipt Item Supplied | Se usa en: Purchase Invoice / Supplied Items; Purchase Receipt / Consumed Items.
- Request for Quotation Item | Se usa en: Request for Quotation / Items.
- Request for Quotation Supplier | Se usa en: Request for Quotation / Suppliers.
- Supplier Quotation Item | Se usa en: Supplier Quotation / Items.
- Supplier Scorecard Scoring Criteria | Se usa en: Supplier Scorecard / Scoring Criteria; Supplier Scorecard Period / Criteria.
- Supplier Scorecard Scoring Standing | Se usa en: Supplier Scorecard / Scoring Standings.
- Supplier Scorecard Scoring Variable | Se usa en: Supplier Scorecard Period / Variables.
### erpnext / CRM
- Appointment Booking Slots | Se usa en: Appointment Booking Settings / Availability Of Slots.
- Availability Of Slots | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- CRM Note | Se usa en: Lead / Notes; Opportunity / Notes; Prospect / Notes.
- Campaign Email Schedule | Se usa en: Campaign / Campaign Schedules.
- Competitor Detail | Se usa en: Opportunity / Competitors; Quotation / Competitors.
- Contract Fulfilment Checklist | Se usa en: Contract / Fulfilment Terms.
- Contract Template Fulfilment Terms | Se usa en: Contract Template / Fulfilment Terms and Conditions.
- Frappe CRM Allowed User | Se usa en: CRM Settings / Allowed Users.
- Lost Reason Detail | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Opportunity Item | Se usa en: Opportunity / Items.
- Opportunity Lost Reason Detail | Se usa en: Opportunity / Lost Reasons.
- Prospect Lead | Se usa en: Prospect / leads.
- Prospect Opportunity | Se usa en: Prospect / Opportunities.
### erpnext / Communication
- Communication Medium Timeslot | Se usa en: Communication Medium / Timeslots.
### erpnext / Maintenance
- Maintenance Schedule Detail | Se usa en: Maintenance Schedule / Schedules.
- Maintenance Schedule Item | Se usa en: Maintenance Schedule / Items.
- Maintenance Visit Purpose | Se usa en: Maintenance Visit / Purposes.
### erpnext / Manufacturing
- BOM Creator Item | Se usa en: BOM Creator / Items.
- BOM Creator Material | Se usa en: BOM Creator / Materials.
- BOM Creator Operation | Se usa en: BOM Creator / Operations.
- BOM Explosion Item | Se usa en: BOM / Exploded Items.
- BOM Item | Se usa en: BOM / Components.
- BOM Operation | Se usa en: BOM / Operations; Routing / BOM Operation.
- BOM Secondary Item | Se usa en: BOM / Secondary Items.
- BOM Update Batch | Se usa en: BOM Update Log / bom_batches.
- BOM Website Item | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- BOM Website Operation | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Blanket Order Item | Se usa en: Blanket Order / Item.
- Job Card Item | Se usa en: Job Card / Items.
- Job Card Operation | Se usa en: Job Card / Sub Operations.
- Job Card Scheduled Time | Se usa en: Job Card / Scheduled Time Logs.
- Job Card Secondary Item | Se usa en: Job Card / Secondary Items.
- Job Card Time Log | Se usa en: Job Card / Time Logs; Job Card / Employee.
- Master Production Schedule Item | Se usa en: Master Production Schedule / Items; Master Production Schedule / Select Items.
- Material Request Plan Item | Se usa en: Production Plan / Raw Materials.
- Production Plan Item | Se usa en: Production Plan / Assembly Items.
- Production Plan Item Reference | Se usa en: Production Plan / Production Plan Item Reference.
- Production Plan Material Request | Se usa en: Master Production Schedule / Material Requests; Production Plan / Material Requests.
- Production Plan Material Request Warehouse | Se usa en: Production Plan / Warehouses.
- Production Plan Sales Order | Se usa en: Master Production Schedule / Sales Orders; Production Plan / Sales Orders.
- Production Plan Sub Assembly Item | Se usa en: Production Plan / sub_assembly_items.
- Sales Forecast Item | Se usa en: Sales Forecast / Select Items; Sales Forecast / Items.
- Sub Operation | Se usa en: Operation / sub_operations.
- Work Order Additional Item | Se usa en: Work Order / Additional Costs (as per BOM); Work Order / Secondary Items (as per BOM).
- Work Order Item | Se usa en: Work Order / required_items.
- Work Order Operation | Se usa en: Work Order / Operations.
- Workstation Cost | Se usa en: Workstation / Operating Components Cost; Workstation Type / Operating Components Cost.
- Workstation Operating Component Account | Se usa en: Workstation Operating Component / Component Expense Account.
- Workstation Working Hour | Se usa en: Workstation / Working Hours.
### erpnext / Portal
- Website Attribute | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Website Filter Field | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
### erpnext / Projects
- Dependent Task | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Project Template Task | Se usa en: Project Template / Tasks.
- Project User | Se usa en: Project / Users; Project Update / Users.
- Task Depends On | Se usa en: Task / Dependent Tasks.
- Timesheet Detail | Se usa en: Timesheet / Time Sheets.
### erpnext / Quality Management
- Quality Action Resolution | Se usa en: Quality Action / Resolutions.
- Quality Feedback Parameter | Se usa en: Quality Feedback / Parameters.
- Quality Feedback Template Parameter | Se usa en: Quality Feedback Template / Parameters.
- Quality Goal Objective | Se usa en: Quality Goal / Objectives.
- Quality Meeting Agenda | Se usa en: Quality Meeting / Agenda.
- Quality Meeting Minutes | Se usa en: Quality Meeting / Minutes.
- Quality Procedure Process | Se usa en: Quality Procedure / Processes.
- Quality Review Objective | Se usa en: Quality Review / Reviews.
### erpnext / Regional
- UAE VAT Account | Se usa en: UAE VAT Settings / UAE VAT Accounts.
### erpnext / Selling
- Customer Credit Limit | Se usa en: Customer / Credit & Overdue Limits; Customer Group / Credit & Overdue Limits.
- Installation Note Item | Se usa en: Installation Note / Items.
- Product Bundle Item | Se usa en: Product Bundle / Items.
- Proforma Invoice Item | Se usa en: Proforma Invoice / Items.
- Quotation Item | Se usa en: Quotation / Items.
- Sales Order Item | Se usa en: Sales Order / Items.
- Sales Team | Se usa en: POS Invoice / Sales Team; Sales Invoice / Sales Contributions and Incentives; Customer / Sales Team y otros.
- Supplier Number At Customer | Se usa en: Customer / Supplier Numbers.
### erpnext / Setup
- Driving License Category | Se usa en: Driver / Driving License Category.
- Email Digest Recipient | Se usa en: Email Digest / Recipients.
- Employee Education | Se usa en: Employee / Education.
- Employee External Work History | Se usa en: Employee / External Work History.
- Employee Group Table | Se usa en: Employee Group / Employee.
- Employee Internal Work History | Se usa en: Employee / Internal Work History.
- Holiday | Se usa en: Holiday List / Holidays.
- Quotation Lost Reason Detail | Se usa en: Quotation / Lost Reasons.
- Target Detail | Se usa en: Sales Partner / Targets; Sales Person / Targets; Territory / Targets.
- Transaction Deletion Record Item | Se usa en: Transaction Deletion Record / Excluded DocTypes.
- Transaction Deletion Record To Delete | Se usa en: Transaction Deletion Record / DocTypes To Delete.
- Website Item Group | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
### erpnext / Stock
- Company Restriction | Se usa en: Supplier / Allowed Companies; Customer / Allowed Companies; Item / Allowed Companies.
- Delivery Note Item | Se usa en: Delivery Note / Delivery Note Item.
- Delivery Stop | Se usa en: Delivery Trip / Delivery Stop.
- Item Attribute Value | Se usa en: Item Attribute / Item Attribute Values.
- Item Barcode | Se usa en: Item / Barcodes.
- Item Customer Detail | Se usa en: Item / Customer Items.
- Item Default | Se usa en: Brand / Brand Defaults; Item Group / Item Group Defaults; Item / Item Defaults.
- Item Quality Inspection Parameter | Se usa en: Quality Inspection Template / Item Quality Inspection Parameter.
- Item Reorder | Se usa en: Item / Reorder level based on Warehouse.
- Item Supplier | Se usa en: Item / Item Supplier.
- Item Tax | Se usa en: Item Group / Taxes; Item / Taxes.
- Item Variant | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Item Variant Attribute | Se usa en: Item / Variant Attributes.
- Item Website Specification | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Landed Cost Item | Se usa en: Landed Cost Voucher / Receipt Items.
- Landed Cost Purchase Receipt | Se usa en: Landed Cost Voucher / Vouchers.
- Landed Cost Taxes and Charges | Se usa en: Landed Cost Voucher / Landed Cost; Stock Entry / Additional Costs; Subcontracting Order / Additional Costs y otros.
- Landed Cost Vendor Invoice | Se usa en: Landed Cost Voucher / Vendor Invoices.
- Material Request Item | Se usa en: Material Request / Items.
- Packed Item | Se usa en: POS Invoice / Packed Items; Sales Invoice / Packed Items; Quotation / Bundle Items y otros.
- Packing Slip Item | Se usa en: Packing Slip / Items.
- Pick List Item | Se usa en: Pick List / Item Locations.
- Price List Country | Se usa en: Price List / Applicable for Countries.
- Purchase Receipt Item | Se usa en: Purchase Receipt / Items.
- Quality Inspection Reading | Se usa en: Quality Inspection / Readings.
- Serial and Batch Entry | Se usa en: Serial and Batch Bundle / entries; Stock Reservation Entry / sb_entries.
- Shipment Delivery Note | Se usa en: Shipment / Shipment Delivery Note.
- Shipment Parcel | Se usa en: Shipment / Shipment Parcel.
- Stock Entry Detail | Se usa en: Stock Entry / Items.
- Stock Reconciliation Item | Se usa en: Stock Reconciliation / Items.
- UOM Conversion Detail | Se usa en: Item / UOMs.
- Variant Field | Se usa en: Item Variant Settings / Fields.
### erpnext / Subcontracting
- Subcontracting Inward Order Item | Se usa en: Subcontracting Inward Order / Items.
- Subcontracting Inward Order Received Item | Se usa en: Subcontracting Inward Order / Required Items.
- Subcontracting Inward Order Secondary Item | Se usa en: Subcontracting Inward Order / Secondary Items.
- Subcontracting Inward Order Service Item | Se usa en: Subcontracting Inward Order / Service Items.
- Subcontracting Order Item | Se usa en: Subcontracting Order / Items.
- Subcontracting Order Service Item | Se usa en: Subcontracting Order / Service Items.
- Subcontracting Order Supplied Item | Se usa en: Subcontracting Order / Supplied Items.
- Subcontracting Receipt Item | Se usa en: Subcontracting Receipt / Items.
- Subcontracting Receipt Supplied Item | Se usa en: Subcontracting Receipt / Consumed Items.
### erpnext / Support
- Pause SLA On Status | Se usa en: Service Level Agreement / SLA Paused On.
- SLA Fulfilled On Status | Se usa en: Service Level Agreement / SLA Fulfilled On.
- Service Day | Se usa en: Service Level Agreement / Working Hours.
- Service Level Priority | Se usa en: Service Level Agreement / Priorities.
- Support Search Source | Se usa en: Support Settings / Search APIs.
### erpnext / Telephony
- Incoming Call Handling Schedule | Se usa en: Incoming Call Settings / Call Handling Schedule.
### erpnext / Utilities
- Portal User | Se usa en: Supplier / Supplier Portal Users; Customer / Customer Portal Users.
### frappe / Automation
- Assignment Rule Day | Se usa en: Assignment Rule / Assignment Days; Shift Schedule / Repeat On Days.
- Assignment Rule User | Se usa en: Assignment Rule / Users; Assignment Rule / Users; Appointment Booking Settings / Agents.
- Auto Repeat Day | Se usa en: Auto Repeat / Repeat on Days.
- Auto Repeat User | Se usa en: Auto Repeat / Assignee.
- Automation Action | Se usa en: Automation Flow / Actions.
- Automation Run Step | Se usa en: Automation Run / Steps.
### frappe / Contacts
- Contact Email | Se usa en: Contact / Email IDs.
- Contact Phone | Se usa en: Contact / Contact Numbers.
### frappe / Core
- Amended Document Naming Settings | Se usa en: Document Naming Settings / Amendment Naming Override.
- Block Module | Se usa en: Module Profile / Block Modules; User / Block Modules.
- Communication Link | Se usa en: Communication / Timeline Links.
- Data Import Skipped Row | Se usa en: Data Import / skipped_rows.
- Data Import Value Mapping | Se usa en: Data Import / value_mappings.
- DefaultValue | Se usa en: User / User Defaults.
- DocField | Se usa en: DocType / Fields.
- DocPerm | Se usa en: DocType / Permissions.
- DocType Action | Se usa en: DocType / Document Actions; Customize Form / Actions.
- DocType Link | Se usa en: DocType / Document Links; Customize Form / Links.
- DocType Settings Map Item | Se usa en: DocType Settings Map / Mappings.
- DocType State | Se usa en: DocType / Document States; Customize Form / States.
- Doctype To Sync | Se usa en: Report / Doctype To Sync.
- Document Naming Rule Condition | Se usa en: Document Naming Rule / Conditions.
- DuckDB Sync Item | Se usa en: DuckDB Sync / DB Tables.
- Dynamic Link | Se usa en: Address / Links; Contact / Links; Event / Links y otros.
- Has Domain | Se usa en: Domain Settings / Active Domains.
- Has Role | Se usa en: Custom Role / Role; Page / Roles; Report / Roles y otros.
- Installed Application | Se usa en: Installed Applications / Installed Applications.
- Log Setting User | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Logs To Clear | Se usa en: Log Settings / Logs to Clear.
- MCP Access Role | Se usa en: System Settings / Additional Allowed MCP Roles.
- Navbar Item | Se usa en: Navbar Settings / Settings Dropdown; Navbar Settings / Help Dropdown.
- Recorder Event | Se usa en: Recorder / Timeline.
- Recorder Query | Se usa en: Recorder / SQL Queries.
- Recorder Suggested Index | Se usa en: Recorder / Suggested Indexes.
- Report Column | Se usa en: Report / Columns.
- Report Filter | Se usa en: Report / Filters.
- SMS Parameter | Se usa en: SMS Settings / Static Parameters.
- Security Settings Contact | Se usa en: Security Settings / Contact.
- Security Settings Language | Se usa en: Security Settings / Preferred Language.
- Session Default | Se usa en: Session Default Settings / Session Defaults.
- User Document Type | Se usa en: User Type / Document Types.
- User Email | Se usa en: User / User Emails.
- User Group Member | Se usa en: User Group / User Group Members.
- User Role | Se usa en: User Invitation / Roles.
- User Role Profile | Se usa en: User / Role Profiles.
- User Select Document Type | Se usa en: User Type / Document Types (Select Permissions Only); User Type / Custom Document Types (Select Permission).
- User Session Display | Se usa en: User / Active Sessions.
- User Social Login | Se usa en: User / Social Logins.
- User Type Module | Se usa en: User Type / User Type Module.
- User Workspaces | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
### frappe / Custom
- Customize Form Field | Se usa en: Customize Form / Fields.
- DocType Layout Field | Se usa en: DocType Layout / Fields.
### frappe / Desk
- Dashboard Chart Field | Se usa en: Dashboard Chart / Y Axis.
- Dashboard Chart Link | Se usa en: Dashboard / Charts.
- Dock Item | Se usa en: Dock / Dock Items.
- Event Notifications | Se usa en: Event / Notifications.
- Event Participants | Se usa en: Event / Event Participants.
- Form Tour Step | Se usa en: Form Tour / Steps.
- Global Search DocType | Se usa en: Global Search Settings / Search Priorities.
- Kanban Board Column | Se usa en: Kanban Board / Columns.
- Kanban Board Field | Se usa en: Kanban Board / Card Fields; Kanban Board / Preview Fields.
- Kanban Board Group Field | Se usa en: Kanban Board / Swimlanes.
- Note Seen By | Se usa en: Note / Seen By Table.
- Notification Subscribed Document | Se usa en: Notification Settings / Open Documents.
- Notification Type Preference | Se usa en: Notification Settings / Email me for these notification types.
- Number Card Link | Se usa en: Dashboard / Cards.
- Onboarding Permission | Se usa en: Module Onboarding / Allow Roles.
- Onboarding Step Map | Se usa en: Module Onboarding / Steps.
- Sidebar Allowed Item Type | Se usa en: Sidebar / Allowed Item Types.
- Sidebar Item | Se usa en: Custom Sidebar / Sidebar Items; Sidebar / Items.
- Sidebar Item Group Link | Se usa en: Sidebar Item Group / Links.
- System Health Report Errors | Se usa en: System Health Report / Top Errors.
- System Health Report Failing Jobs | Se usa en: System Health Report / Failing Scheduled Jobs (last 7 days).
- System Health Report Queue | Se usa en: System Health Report / Queue Status.
- System Health Report Tables | Se usa en: System Health Report / Storage Usage By Table.
- System Health Report Workers | Se usa en: System Health Report / Background Workers.
- Workspace Chart | Se usa en: Workspace / Charts.
- Workspace Custom Block | Se usa en: Workspace / Custom Blocks.
- Workspace Link | Se usa en: Workspace / Links.
- Workspace Number Card | Se usa en: Workspace / Number Cards.
- Workspace Quick List | Se usa en: Workspace / Quick Lists.
- Workspace Shortcut | Se usa en: Workspace / Shortcuts.
- Workspace Sidebar Item | Se usa en: Workspace Sidebar / Items.
### frappe / Email
- Email Queue Recipient | Se usa en: Email Queue / Recipient.
- IMAP Folder | Se usa en: Email Account / IMAP Folder.
- Notification Recipient | Se usa en: Notification / Recipients.
- Reply To Address | Se usa en: Email Account / Reply-To Addresses.
### frappe / Flow
- Flow Agent Knowledge Base | Se usa en: Flow Agent / Knowledge Bases.
- Flow Agent Skill | Se usa en: Flow Agent / Skills.
- Flow Agent Sub Agent | Se usa en: Flow Agent / Sub-agents.
- Flow Agent Tool | Se usa en: Flow Agent / Tools.
- Flow Session Attachment | Se usa en: Flow Session / Attachments.
- Flow Session Message | Se usa en: Flow Session / Messages.
### frappe / Integrations
- LDAP Group Mapping | Se usa en: LDAP Settings / LDAP Group Mappings.
- OAuth Client Role | Se usa en: OAuth Client / Allowed Roles.
- OAuth Scope | Se usa en: Connected App / Scopes; Token Cache / Scopes.
- Query Parameters | Se usa en: Connected App / Query Parameters.
- Webhook Data | Se usa en: Webhook / Data.
- Webhook Header | Se usa en: Webhook / Headers.
### frappe / Studio
- Studio Component Input | Se usa en: Studio Component / Inputs.
- Studio Page Resource | Se usa en: Studio Page / Resources.
- Studio Page Variable | Se usa en: Studio Page / Variables.
### frappe / Website
- About Us Team Member | Se usa en: About Us Settings / Team Members.
- Company History | Se usa en: About Us Settings / Org History.
- Personal Data Deletion Step | Se usa en: Personal Data Deletion Request / Deletion Steps.
- Portal Menu Item | Se usa en: Portal Settings / Portal Menu; Portal Settings / Custom Menu Items.
- Social Link Settings | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Top Bar Item | Se usa en: Website Settings / Top Bar Items; Website Settings / Footer Items.
- Web Form Field | Se usa en: Web Form / Web Form Fields.
- Web Form List Column | Se usa en: Web Form / List Columns.
- Web Page Block | Se usa en: Web Page / Page Building Blocks.
- Web Template Field | Se usa en: Web Template / Fields.
- Website Meta Tag | Se usa en: Website Route Meta / Meta Tags.
- Website Route Redirect | Se usa en: Website Settings / Route Redirects.
- Website Sidebar Item | Se usa en: Website Sidebar / Sidebar Items.
- Website Slideshow Item | Se usa en: Website Slideshow / Slideshow Items.
- Website Theme Ignore App | Se usa en: Website Theme / Ignored Apps.
### frappe / Workflow
- Workflow Action Permitted Role | Se usa en: Workflow Action / Permitted Roles.
- Workflow Document State | Se usa en: Workflow / Document States.
- Workflow Transition | Se usa en: Workflow / Transitions.
- Workflow Transition Task | Se usa en: Workflow Transition Tasks / Tasks.
### hrms / HR
- Appraisal Goal | Se usa en: Appraisal / Goals.
- Appraisal KRA | Se usa en: Appraisal / KRA vs Goals.
- Appraisal Template Goal | Se usa en: Appraisal Template / KRAs.
- Appraisee | Se usa en: Appraisal Cycle / appraisees.
- Department Approver | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Designation Skill | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Earned Leave Schedule | Se usa en: Leave Allocation / earned_leave_schedule.
- Employee Boarding Activity | Se usa en: Employee Onboarding / Activities; Employee Onboarding Template / Activities; Employee Separation / Activities y otros.
- Employee Document | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Employee Feedback Rating | Se usa en: Appraisal / self_ratings; Appraisal Template / Rating Criteria; Employee Performance Feedback / Feedback Ratings.
- Employee Profile Section | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Employee Property History | Se usa en: Employee Promotion / promotion_details; Employee Transfer / Employee Transfer Detail.
- Employee Skill | Se usa en: Employee Skill Map / Employee Skills.
- Employee Training | Se usa en: Employee Skill Map / Trainings.
- Expected Skill Set | Se usa en: Interview Type / Expected Skillset.
- Expense Claim Account | Se usa en: Expense Claim Type / Accounts.
- Expense Claim Advance | Se usa en: Expense Claim / Advances.
- Expense Claim Detail | Se usa en: Expense Claim / Expenses.
- Expense Taxes and Charges | Se usa en: Expense Claim / Expense Taxes and Charges.
- Full and Final Asset | Se usa en: Full and Final Statement / assets_allocated.
- Full and Final Outstanding Statement | Se usa en: Full and Final Statement / payables; Full and Final Statement / receivables.
- Interview Detail | Se usa en: Interview / Interviewers.
- Interviewer | Se usa en: Exit Interview / Interviewers; Interview Type / Interviewers.
- Job Offer Component | Se usa en: Job Offer / CTC Break-up.
- Job Offer Term | Se usa en: Job Offer / Job Offer Terms; Job Offer Term Template / Offer Terms.
- Leave Block List Allow | Se usa en: Leave Block List / Leave Block List Allowed.
- Leave Block List Date | Se usa en: Leave Block List / Leave Block List Dates.
- Leave Policy Detail | Se usa en: Job Offer / Leave Allocations; Leave Policy / Leave Policy Details.
- Overtime Details | Se usa en: Overtime Slip / Overtime Details.
- Overtime Salary Component | Se usa en: Overtime Type / Applicable Salary Components.
- Skill Assessment | Se usa en: Interview Feedback / skill_assessment.
- Staffing Plan Detail | Se usa en: Staffing Plan / Staffing Details.
- Training Event Employee | Se usa en: Training Event / Employees.
- Training Result Employee | Se usa en: Training Result / Employees.
- Travel Itinerary | Se usa en: Travel Request / itinerary.
- Travel Request Costing | Se usa en: Travel Request / Costing.
- Vehicle Service | Se usa en: Vehicle Log / service_detail.
### hrms / Payroll
- Employee Benefit Application Detail | Se usa en: Employee Benefit Application / Flexible Benefits.
- Employee Benefit Detail | Se usa en: Salary Slip / Accrued Benefits; Salary Structure / Flexible Benefits; Salary Structure Assignment / Flexible Benefits.
- Employee Cost Center | Se usa en: Salary Structure Assignment / Cost Centers.
- Employee Tax Exemption Declaration Category | Se usa en: Employee Tax Exemption Declaration / Declarations.
- Employee Tax Exemption Proof Submission Detail | Se usa en: Employee Tax Exemption Proof Submission / Tax Exemption Proofs.
- Gratuity Applicable Component | Se usa en: Gratuity Rule / Applicable Earnings Component.
- Gratuity Rule Slab | Se usa en: Gratuity Rule / Current Work Experience.
- Income Tax Slab Other Charges | Se usa en: Income Tax Slab / Other Taxes and Charges.
- Payroll Correction Child | Se usa en: Arrear / Earning Arrears; Arrear / Deduction Arrears; Arrear / Accrual Arrears y otros.
- Payroll Employee Detail | Se usa en: Payroll Entry / employees.
- Payroll Period Date | Se usa en: Payroll Period / Payroll Periods.
- Salary Component Account | Se usa en: Salary Component / Accounts.
- Salary Detail | Se usa en: Salary Slip / Earnings; Salary Slip / Deductions; Salary Slip / employer_contributions y otros.
- Salary Slip Leave | Se usa en: Salary Slip / Leave Details.
- Salary Slip Loan | Se usa en: sin padre directo identificado en las definiciones exportadas; revisar con soporte.
- Salary Slip Timesheet | Se usa en: Salary Slip / Salary Slip Timesheet.
- Salary Withholding Cycle | Se usa en: Salary Withholding / Cycles.
- Taxable Salary Slab | Se usa en: Income Tax Slab / Taxable Salary Slabs.
## Anexo F Fuentes cobertura y uso del catálogo digital

El inventario se cotejó con las definiciones de Frappe, ERPNext y HRMS presentes en el runtime y con los nombres registrados del sitio melissa-sqlite.localhost. Se consultaron únicamente fuentes y registros de metadatos; no se ejecutaron pruebas transaccionales ni se modificaron documentos para preparar este manual.

Cobertura: 1029 definiciones de DocType registradas, divididas en 599 principales y 430 tablas hijas; 228 reportes; 33 espacios de trabajo y 25 páginas especiales. Dos definiciones principales y dos reportes presentes en las fuentes pero no registrados en el sitio se excluyeron del catálogo operativo.

Fuentes locales: desktop/README.md, desktop/ENTREGA-0.2.0.md, desktop/TAREAS-PENDIENTES.md, desktop/src/main.cjs, desktop/evidencias/desktop.png y scripts de referencia bajo laboratorio/scripts. Los procedimientos de módulos no ensayados se presentan como orientación de capacitación pendiente de validación.

El archivo MELISA-Catalogo-completo.html que acompaña al PDF se abre con un navegador, sin conexión. Usa el cuadro de búsqueda para filtrar nombres, módulos y campos, y despliega cada ficha para consultar sus campos y tipo de captura. Una marca de obligatorio corresponde a la definición exportada; otras reglas pueden añadir requisitos.

Los nombres exactos en inglés son claves de búsqueda. Las traducciones descriptivas del manual no garantizan que la interfaz use las mismas palabras. Si no aparece una opción, revisa módulo, perfil y permisos; no cambies roles ni configuración para forzar acceso.

Conserva el manual y el catálogo juntos al compartirlos. No contienen contraseñas, tokens ni registros de empleados, clientes o proveedores. No adjuntes respaldos de base ni archivos privados para explicar un error.
