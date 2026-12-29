# Manual de uso de MELISA Desktop

Guía de capacitación para operadores · Versión 0.2.0

## 1 Empieza por aquí

Este manual enseña al personal a entrar a MELISA, encontrar opciones, registrar ventas y compras, consultar saldos y pedir ayuda. Está basado en el prototipo Desktop 0.2.0 y en la interfaz original de ERPNext.

> Capacitación: usa únicamente la empresa ficticia MELISA Desarrollo y datos inventados. Esta versión sigue en pruebas; no está autorizada para registrar operaciones reales ni emitir documentos fiscales.

### Tu primer día

1. Abre MELISA Desktop con doble clic en el acceso directo. Si no está, pide al encargado que abra Iniciar-Melissa-Desktop.bat desde la carpeta del proyecto.
2. Espera mientras se preparan los servicios. Si se abre Docker Desktop, déjalo funcionar. No abras varias veces el programa.
3. Si aparece el acceso, utiliza el usuario y la contraseña que te entregue el encargado. Si entra directamente, hay una sesión guardada.
4. Antes de capturar un documento, revisa que su campo Empresa sea MELISA Desarrollo. En las consultas selecciona también esa empresa.
5. Para practicar, empieza consultando una factura existente. Crear y confirmar documentos viene después de entender los botones de la página 3.

### Si te pierdes

Usa Archivo > Inicio en el menú superior de la ventana. Después utiliza la lupa de la barra lateral para buscar una opción. La aplicación mezcla nombres en español e inglés; este manual incluye los dos cuando hace falta.

No necesitas tocar Docker, la base de datos ni archivos del sistema para vender, comprar o consultar. Si la aplicación pide configuración que no conoces, guarda el borrador y avisa al encargado.

### Cómo usar este manual

Página 2: pantalla y buscador. Página 3: botones y estados. Página 4: clientes, proveedores y artículos. Página 5: ventas y cobros. Página 6: compras y pagos. Página 7: inventario y reportes. Página 8: respaldo y cierre. Página 9: problemas frecuentes. Página 10: práctica guiada y responsabilidades.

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

---

Preparado a partir de desktop/README.md, desktop/ENTREGA-0.2.0.md, el menú de desktop/src/main.cjs, la captura desktop/evidencias/desktop.png y los flujos de referencia de laboratorio/scripts. Los nombres internos de documentos se incluyen como alternativa de búsqueda. La ubicación y traducción de botones pueden variar; esta guía no supone un ensayo manual completo de todas las pantallas.
