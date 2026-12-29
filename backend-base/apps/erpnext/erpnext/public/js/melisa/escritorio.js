// Marca temporal y vocabulario del escritorio. No cambia identificadores ni datos.
(() => {
 const traducciones = {
  "Point Of Sale": "Punto de venta", "Point of Sale": "Punto de venta",
  "Company": "Empresa", "Add Another Batch": "Añadir otro lote", "Message (if any)": "Mensaje (opcional)",
  "Non stock item": "Producto sin control de inventario", "Print Preview": "Vista previa de impresión",
  "You do not have permission to create {0}.": "No tiene permiso para crear {0}.",
  "Email": "Correo electrónico", "POS Profile": "Perfil de punto de venta",
  "POS Opening Entry": "Apertura de caja", "Create POS Opening Entry": "Crear apertura de caja",
  "Opening Balance Details": "Detalle del saldo de apertura", "Opening Amount": "Monto de apertura",
  "Go Back": "Volver", "Submit": "Confirmar", "Checkout": "Cobrar",
  "Search Items": "Buscar productos", "Search Customers": "Buscar clientes",
  "All Item Groups": "Todos los grupos de productos", "Recent Orders": "Ventas recientes",
  "Held Orders": "Ventas en espera", "New Order": "Nueva venta", "Order Summary": "Resumen de venta",
  "Application of Funds (Assets)": "Aplicación de fondos (activos)",
  "Current Assets": "Activos corrientes", "Accounts Receivable": "Cuentas por cobrar",
  "Debtors": "Clientes por cobrar", "Bank Accounts": "Cuentas bancarias",
  "Cash In Hand": "Efectivo en caja", "Cash": "Caja", "Loans and Advances (Assets)": "Préstamos y anticipos (activos)",
  "Employee Advances": "Anticipos a empleados", "Prepaid Expenses": "Gastos pagados por anticipado",
  "Securities and Deposits": "Garantías y depósitos", "Earnest Money": "Depósitos en garantía",
  "Short-term Investments": "Inversiones a corto plazo", "Stock Assets": "Activos de inventario",
  "Stock In Hand": "Inventario disponible", "Tax Assets": "Créditos fiscales", "Fixed Assets": "Activos fijos",
  "Accumulated Depreciation": "Depreciación acumulada", "Buildings": "Edificios",
  "CWIP Account": "Construcciones en curso", "Capital Equipment": "Equipos de capital",
  "Electronic Equipment": "Equipos electrónicos", "Furniture and Fixtures": "Mobiliario y enseres",
  "Office Equipment": "Equipos de oficina", "Plants and Machineries": "Instalaciones y maquinaria",
  "Software": "Programas informáticos", "Investments": "Inversiones", "Temporary Accounts": "Cuentas temporales",
  "Temporary Opening": "Apertura temporal", "Equity": "Patrimonio", "Capital Stock": "Capital social",
  "Dividends Paid": "Dividendos pagados", "Opening Balance Equity": "Patrimonio de apertura",
  "Retained Earnings": "Resultados acumulados", "Revaluation Surplus": "Superávit por revaluación",
  "Expenses": "Gastos", "Direct Expenses": "Gastos directos", "Stock Expenses": "Gastos de inventario",
  "Cost of Goods Sold": "Costo de ventas", "Expenses Included In Asset Valuation": "Gastos incluidos en la valoración de activos",
  "Expenses Included In Valuation": "Gastos incluidos en la valoración", "Stock Adjustment": "Ajuste de inventario",
  "Indirect Expenses": "Gastos indirectos", "Administrative Expenses": "Gastos administrativos",
  "Bank Charges": "Comisiones bancarias", "Commission on Sales": "Comisiones sobre ventas",
  "Depreciation": "Depreciación", "Entertainment Expenses": "Gastos de representación",
  "Exchange Gain/Loss": "Ganancia o pérdida cambiaria", "Freight and Forwarding Charges": "Fletes y transporte",
  "Legal Expenses": "Gastos legales", "Marketing Expenses": "Gastos de mercadeo",
  "Miscellaneous Expenses": "Gastos varios", "Office Maintenance Expenses": "Mantenimiento de oficina",
  "Office Rent": "Alquiler de oficina", "Postal Expenses": "Gastos postales",
  "Print and Stationery": "Impresión y papelería", "Round Off": "Ajuste por redondeo",
  "Salary": "Sueldos y salarios", "Sales Expenses": "Gastos de venta",
  "Telephone Expenses": "Gastos telefónicos", "Travel Expenses": "Gastos de viaje",
  "Utility Expenses": "Servicios básicos", "Write Off": "Ajuste por incobrables",
  "Interest Expense": "Gastos por intereses", "Gain/Loss on Asset Disposal": "Ganancia o pérdida por baja de activos",
  "Impairment": "Deterioro", "Tax Expense": "Gasto por impuestos", "Income": "Ingresos",
  "Direct Income": "Ingresos directos", "Sales": "Ventas", "Service": "Servicios",
  "Indirect Income": "Ingresos indirectos", "Interest Income": "Ingresos por intereses",
  "Interest on Fixed Deposits": "Intereses de depósitos a plazo", "Source of Funds (Liabilities)": "Origen de fondos (pasivos)",
  "Current Liabilities": "Pasivos corrientes", "Accounts Payable": "Cuentas por pagar",
  "Creditors": "Proveedores por pagar", "Payroll Payable": "Nómina por pagar",
  "Accrued Expenses": "Gastos acumulados por pagar", "Customer Advances": "Anticipos de clientes",
  "Stock Liabilities": "Pasivos de inventario", "Stock Received But Not Billed": "Mercadería recibida pendiente de facturar",
  "Asset Received But Not Billed": "Activos recibidos pendientes de facturar", "Duties and Taxes": "Impuestos y tributos",
  "Short-term Provisions": "Provisiones a corto plazo", "Loans (Liabilities)": "Préstamos por pagar",
  "Secured Loans": "Préstamos con garantía", "Unsecured Loans": "Préstamos sin garantía",
  "Bank Overdraft Account": "Sobregiros bancarios", "Non-Current Liabilities": "Pasivos no corrientes",
  "Long-term Provisions": "Provisiones a largo plazo", "Employee Benefits Obligation": "Obligaciones por beneficios a empleados",
  "VAT": "IVA", "Expense Claims": "Reembolsos de gastos",
 };
 Object.assign(frappe._messages, traducciones);
 const marca = () => {
  if (!document.querySelector('#melisa-barra') || document.querySelector('.melisa-brand')) return;
  const enlace=document.createElement('button');enlace.type='button';enlace.className='melisa-brand';
  enlace.title='MELISA — Inicio';enlace.setAttribute('aria-label','MELISA — Inicio');
  enlace.innerHTML='<img src="/assets/erpnext/images/melisa-logo-temporal.jpeg" alt="MELISA">';
  enlace.addEventListener('click',()=>frappe.set_route('inicio'));
  document.querySelector('#melisa-barra').prepend(enlace);
 };
 frappe.dom.set_style(`
  #melisa-barra .melisa-brand {position:relative;width:105px;min-width:105px;height:76px;overflow:hidden;background:#fff;border-radius:8px;align-self:center;}
  #melisa-barra .melisa-brand img {position:absolute;width:240px;max-width:none;height:240px;left:50%;top:50%;transform:translate(-50%,-50%);pointer-events:none;}
 `,'melisa-marca');
 frappe.router.on('change', marca);
 $(document).on('app_ready',marca);
})();
