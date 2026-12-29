// Pantallas de módulo de MELISA: barra de módulos, pestañas, lista y botones de acción.
// Se incluye desde cada página; todo queda bajo window.melisa.
(() => {
	const MODULOS = [
		["inicio", "Inicio", "house"],
		["facturacion", "Facturación", "receipt-text"],
		["inventario", "Inventario", "package"],
		["clientes", "Clientes", "users"],
		["proveedores", "Proveedores", "truck"],
		["bancos", "Caja y bancos", "landmark"],
		["contabilidad", "Contabilidad", "calculator"],
	];

	const ESTADOS = {
		Draft: ["Borrador", "gray"],
		Unpaid: ["Pendiente", "orange"],
		Paid: ["Pagada", "green"],
		"Partly Paid": ["Pago parcial", "yellow"],
		Overdue: ["Vencida", "red"],
		Return: ["Devolución", "gray"],
		"Credit Note Issued": ["Con nota de crédito", "gray"],
		"Debit Note Issued": ["Con nota de débito", "gray"],
		Cancelled: ["Anulada", "red"],
	};
	const ESTADOS_DOCUMENTO = [["Borrador", "gray"], ["Contabilizado", "green"], ["Anulado", "red"]];

	const FILTROS = {
		factura: [["draft", "Borradores"], ["pending", "Con saldo"], ["overdue", "Vencidas"], ["paid", "Pagadas"], ["cancelled", "Anuladas"]],
		documento: [["draft", "Borradores"], ["posted", "Contabilizados"], ["cancelled", "Anulados"]],
		activo: [["active", "Activos"], ["disabled", "Inactivos"]],
		producto: [["active", "Activos"], ["disabled", "Inactivos"], ["stock", "De inventario"], ["service", "Servicios"]],
	};

	const ESTILO = `
		.melisa-screen { display: flex; flex-direction: column; gap: var(--padding-sm); padding: var(--padding-sm) 0 var(--padding-lg); }
		.melisa-screen .hidden { display: none !important; }
		.melisa-modules { display: flex; flex-wrap: wrap; gap: 6px; }
		.melisa-modules button { display: flex; gap: 6px; align-items: center; border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); color: var(--text-color); padding: 6px 12px; font-weight: 600; }
		.melisa-modules button.active { background: var(--primary); border-color: var(--primary); color: var(--neutral); }
		.melisa-modules button.active .icon { stroke: currentColor; }
		.melisa-tabs { display: flex; flex-wrap: wrap; gap: 4px; border-bottom: 1px solid var(--border-color); }
		.melisa-tabs button { border: 0; border-bottom: 3px solid transparent; background: none; padding: 8px 18px; color: var(--text-muted); font-weight: 600; }
		.melisa-tabs button.active { border-bottom-color: var(--primary); color: var(--text-color); }
		.melisa-list { display: flex; flex-direction: column; gap: var(--padding-sm); }
		.melisa-filters { display: flex; flex-wrap: wrap; gap: var(--padding-sm); align-items: center; }
		.melisa-filters label { display: flex; gap: 6px; align-items: center; margin: 0; color: var(--text-muted); }
		.melisa-filters .form-control { width: auto; }
		.melisa-filters [data-filter="search"] { flex: 1 1 240px; }
		.melisa-grid { height: calc(100vh - 380px); min-height: 220px; overflow: auto; border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); }
		.melisa-grid table { width: 100%; white-space: nowrap; }
		.melisa-grid th { position: sticky; top: 0; background: var(--subtle-fg); color: var(--text-muted); font-weight: 600; }
		.melisa-grid th, .melisa-grid td { padding: 7px 8px; border-bottom: 1px solid var(--border-color); }
		.melisa-grid .num { text-align: right; font-variant-numeric: tabular-nums; }
		.melisa-grid tbody tr[data-name] { cursor: pointer; }
		.melisa-grid tbody tr[data-name]:hover { background: var(--subtle-fg); }
		.melisa-grid tbody tr.selected, .melisa-grid tbody tr.selected:hover { background: var(--highlight-color); box-shadow: inset 3px 0 0 var(--primary); }
		.melisa-grid tr.empty td { text-align: center; color: var(--text-muted); padding: 40px; }
		.melisa-summary { display: flex; flex-wrap: wrap; gap: var(--padding-lg); align-items: center; color: var(--text-muted); }
		.melisa-summary .totals { display: flex; flex-wrap: wrap; gap: var(--padding-lg); margin-left: auto; }
		.melisa-summary strong { color: var(--text-color); }
		.melisa-actions { display: flex; flex-wrap: wrap; gap: 8px; }
		.melisa-actions .btn { min-width: 110px; padding: 9px 14px; font-weight: 600; }
		.melisa-actions [data-exit] { margin-left: auto; }
		.melisa-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: var(--padding-md); }
		.melisa-card { display: flex; flex-direction: column; gap: 4px; text-align: left; padding: var(--padding-md); border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); color: var(--text-color); }
		.melisa-card:hover { border-color: var(--primary); }
		.melisa-card span { color: var(--text-muted); }
	`;

	const esc = (value) => frappe.utils.escape_html(value == null ? "" : String(value));

	const permitido = (pagina) => !frappe.boot.page_info || !!frappe.boot.page_info[pagina];

	function barra_modulos($destino, actual) {
		const $barra = $(`<nav class="melisa-modules"></nav>`).appendTo($destino);
		MODULOS.filter(([id]) => permitido(id)).forEach(([id, texto, icono]) => {
			$(`<button type="button">${frappe.utils.icon(icono, "sm")}<span>${texto}</span></button>`)
				.toggleClass("active", id === actual)
				.appendTo($barra)
				.on("click", () => frappe.set_route(id));
		});
	}

	function tarjetas($destino, lista) {
		lista.forEach(({ titulo, ayuda, abrir }) => {
			$(`<button type="button" class="melisa-card"><strong>${titulo}</strong><span>${ayuda}</span></button>`)
				.appendTo($destino)
				.on("click", abrir);
		});
	}

	// --- Acciones sobre documentos ---

	const cargar = (doctype, name) => frappe.model.with_doc(doctype, name).then(() => frappe.get_doc(doctype, name));

	const abrir_generado = (method, args) =>
		frappe.call({ method, args, freeze: true }).then(({ message }) => {
			const [doc] = frappe.model.sync(message);
			frappe.set_route("Form", doc.doctype, doc.name);
		});

	const informe = (nombre, opciones) => {
		frappe.route_options = opciones;
		frappe.set_route("query-report", nombre);
	};

	const crear = (doctype, valores, texto = "Crear") => ({
		texto,
		primario: true,
		libre: true,
		cuando: () => frappe.model.can_create(doctype),
		hacer: (_, pantalla) => frappe.new_doc(doctype, valores ? valores(pantalla) : {}),
	});

	const abrir = (doctype) => ({ texto: "Abrir", abrir: true, hacer: (d) => frappe.set_route("Form", doctype, d.name) });

	const duplicar = (doctype) => ({
		texto: "Duplicar",
		cuando: () => frappe.model.can_create(doctype),
		hacer: (d) =>
			cargar(doctype, d.name).then((doc) => {
				const copia = frappe.model.copy_doc(doc);
				frappe.set_route("Form", doctype, copia.name);
			}),
	});

	const imprimir = (doctype) => ({ texto: "Imprimir", hacer: (d) => frappe.set_route("print", doctype, d.name) });

	const contabilizar = (doctype) => ({
		texto: "Contabilizar",
		cuando: (d) => d.docstatus === 0,
		hacer: (d, pantalla) =>
			frappe.confirm(`¿Contabilizar ${esc(d.name)}? Después solo se podrá anular.`, () =>
				cargar(doctype, d.name)
					.then((doc) => frappe.call({ method: "frappe.client.submit", args: { doc }, freeze: true }))
					.then(() => pantalla.recargar(doctype, d.name))
			),
	});

	const anular = (doctype) => ({
		texto: "Anular",
		cuando: (d) => d.docstatus === 1,
		hacer: (d, pantalla) =>
			frappe.confirm(`¿Anular ${esc(d.name)}? Se revertirán sus movimientos.`, () =>
				frappe
					.call({ method: "frappe.client.cancel", args: { doctype, name: d.name }, freeze: true })
					.then(() => pantalla.recargar(doctype, d.name))
			),
	});

	const con_saldo = (d) => d.docstatus === 1 && !d.is_return && !["Paid", "Credit Note Issued", "Debit Note Issued"].includes(d.status);

	const pagar = (doctype, texto) => ({
		texto,
		cuando: con_saldo,
		hacer: (d) =>
			abrir_generado("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry", {
				dt: doctype,
				dn: d.name,
			}),
	});

	const devolver = (doctype, carpeta) => ({
		texto: "Devolución",
		cuando: (d) => d.docstatus === 1 && !d.is_return,
		hacer: (d) =>
			abrir_generado(`erpnext.accounts.doctype.${carpeta}.${carpeta}.make_${carpeta === "sales_invoice" ? "sales_return" : "debit_note"}`, {
				source_name: d.name,
			}),
	});

	const correo = (doctype, titulo) => ({
		texto: "Email",
		cuando: (d) => d.docstatus === 1,
		hacer: (d) =>
			cargar(doctype, d.name).then((doc) => {
				new frappe.views.CommunicationComposer({
					doc,
					subject: `${titulo} ${doc.name}`,
					recipients: doc.contact_email,
					attach_document_print: true,
				});
			}),
	});

	const acciones_documento = (doctype, valores) => [
		crear(doctype, valores),
		abrir(doctype),
		contabilizar(doctype),
		imprimir(doctype),
		anular(doctype),
		duplicar(doctype),
	];

	// documento que consulta cada vista: sin permiso de lectura no se muestra la pestaña
	const DOCUMENTO_DE_VISTA = {
		facturas: "Sales Invoice",
		devoluciones_venta: "Sales Invoice",
		compras: "Purchase Invoice",
		devoluciones_compra: "Purchase Invoice",
		clientes: "Customer",
		proveedores: "Supplier",
		cobros: "Payment Entry",
		pagos: "Payment Entry",
		movimientos_dinero: "Payment Entry",
		productos: "Item",
		movimientos_inventario: "Stock Entry",
		cuentas_dinero: "Account",
		asientos: "Journal Entry",
	};

	// --- Pantalla ---

	class Pantalla {
		constructor(page, config) {
			this.config = config;
			this.filas = [];
			this.seleccion = null;
			this.pedido = 0;
			frappe.dom.set_style(ESTILO, "melisa-estilo");
			this.$root = $(`<div class="melisa-screen"></div>`).appendTo(page.main);
			barra_modulos(this.$root, config.modulo);
			this.$tabs = $(`<div class="melisa-tabs" role="tablist"></div>`).appendTo(this.$root);
			this.$cuerpo = $(`<div></div>`).appendTo(this.$root);
			config.pestanas = config.pestanas.filter(
				(p) => !p.vista || frappe.model.can_read(DOCUMENTO_DE_VISTA[p.vista])
			);
			config.pestanas.forEach((pestana, i) => {
				$(`<button type="button" role="tab">${pestana.texto}</button>`)
					.appendTo(this.$tabs)
					.on("click", () => this.mostrar(i));
			});
			this.lista_empresas().then(() => this.mostrar(0));
		}

		lista_empresas() {
			const preferida = frappe.defaults.get_user_default("Company");
			return frappe.db.get_list("Company", { pluck: "name", limit: 0 }).then((empresas) => {
				this.empresas = empresas;
				this.empresa = empresas.includes(preferida) ? preferida : empresas[0];
			});
		}

		mostrar(indice) {
			this.pestana = this.config.pestanas[indice];
			this.filas = [];
			this.seleccion = null;
			this.pedido++;
			this.$tabs.children().each((i, el) => {
				$(el).toggleClass("active", i === indice).attr("aria-selected", i === indice);
			});
			this.$cuerpo.empty();
			if (this.pestana.tarjetas) {
				const $cards = $(`<div class="melisa-cards"></div>`).appendTo(this.$cuerpo);
				tarjetas(
					$cards,
					this.pestana.tarjetas.map(([titulo, ayuda, destino]) => ({ titulo, ayuda, abrir: () => destino(this) }))
				);
			} else {
				this.armar_lista();
				this.actualizar();
			}
		}

		armar_lista() {
			const p = this.pestana;
			const $lista = $(`
				<div class="melisa-list">
					<div class="melisa-filters">
						<input type="search" class="form-control input-sm" data-filter="search" placeholder="Buscar">
						${p.fechas ? `<label>Desde <input type="date" class="form-control input-sm" data-filter="from_date"></label>
						<label>Hasta <input type="date" class="form-control input-sm" data-filter="to_date"></label>` : ""}
						<select class="form-control input-sm" data-filter="status" aria-label="Estado">
							<option value="">Todos</option>
							${FILTROS[p.filtro].map(([v, t]) => `<option value="${v}">${t}</option>`).join("")}
						</select>
						<select class="form-control input-sm" data-filter="company" aria-label="Empresa"></select>
					</div>
					<div class="melisa-grid"><table>
						<thead><tr>${p.columnas.map((c) => `<th class="${c.tipo === "dinero" || c.tipo === "numero" ? "num" : ""}">${c.texto}</th>`).join("")}</tr></thead>
						<tbody></tbody>
					</table></div>
					<div class="melisa-summary">
						<span data-count></span>
						<button type="button" class="btn btn-xs btn-default hidden" data-more>Ver más</button>
						<span class="totals"></span>
					</div>
					<div class="melisa-actions"></div>
				</div>`).appendTo(this.$cuerpo);

			const $empresa = $lista.find('[data-filter="company"]');
			this.empresas.forEach((e) => $("<option>").val(e).text(e).appendTo($empresa));
			$empresa.val(this.empresa).on("change", () => (this.empresa = $empresa.val()));

			p.acciones.forEach((accion) => {
				accion.$boton = $(`<button type="button" class="btn ${accion.primario ? "btn-primary" : "btn-default"}">${accion.texto}</button>`)
					.appendTo($lista.find(".melisa-actions"))
					.on("click", () => accion.hacer(this.seleccion, this));
			});
			$(`<button type="button" class="btn btn-default" data-exit>Salir</button>`)
				.appendTo($lista.find(".melisa-actions"))
				.on("click", () => frappe.set_route("inicio"));

			$lista.find("[data-filter]").on("change", () => this.actualizar());
			$lista.find('[data-filter="search"]').on("input", frappe.utils.debounce(() => this.actualizar(), 300));
			$lista.find("[data-more]").on("click", () => this.cargar(this.filas.length));
			$lista.find("tbody")
				.on("click", "tr[data-name]", (e) => this.seleccionar($(e.currentTarget).attr("data-name")))
				.on("dblclick", "tr[data-name]", () => this.abrir_seleccion())
				.on("keydown", "tr[data-name]", (e) => {
					if (e.key === "Enter") this.abrir_seleccion();
					if (e.key === " ") {
						e.preventDefault();
						this.seleccionar($(e.currentTarget).attr("data-name"));
					}
				});
			this.seleccionar(null);
		}

		abrir_seleccion() {
			const accion = this.pestana.acciones.find((a) => a.abrir);
			accion && this.seleccion && accion.hacer(this.seleccion, this);
		}

		filtro(nombre) {
			return this.$cuerpo.find(`[data-filter="${nombre}"]`).val();
		}

		actualizar() {
			if (this.pestana && !this.pestana.tarjetas && this.empresa) this.cargar(0);
		}

		recargar(doctype, name) {
			frappe.model.remove_from_locals(doctype, name);
			this.actualizar();
		}

		cargar(inicio) {
			const pedido = ++this.pedido;
			frappe
				.call("erpnext.accounts.melisa.get_view", {
					view: this.pestana.vista,
					company: this.empresa,
					search: this.filtro("search"),
					from_date: this.filtro("from_date"),
					to_date: this.filtro("to_date"),
					status: this.filtro("status"),
					start: inicio,
				})
				.then(({ message }) => {
					if (pedido !== this.pedido) return; // llegó una búsqueda más nueva
					this.filas = inicio ? this.filas.concat(message.rows) : message.rows;
					this.pintar(message);
				});
		}

		celda(d, columna, moneda) {
			const valor = d[columna.campo];
			if (columna.tipo === "fecha") return `<td>${valor ? frappe.datetime.str_to_user(valor) : ""}</td>`;
			if (columna.tipo === "dinero") {
				const texto = valor == null ? "" : format_currency(valor, d[columna.moneda] || moneda);
				return `<td class="num">${texto}</td>`;
			}
			if (columna.tipo === "numero") return `<td class="num">${valor == null ? "" : format_number(valor)}</td>`;
			if (columna.tipo === "estado") {
				const [texto, color] = d.status
					? ESTADOS[d.status] || [d.status, "gray"]
					: d.disabled !== undefined
						? d.disabled ? ["Inactivo", "gray"] : ["Activo", "green"]
						: ESTADOS_DOCUMENTO[d.docstatus];
				return `<td><span class="indicator-pill ${color}">${esc(texto)}</span></td>`;
			}
			return `<td>${esc(columna.traducir && valor ? __(valor) : valor)}</td>`;
		}

		pintar({ count, totals, currency }) {
			const p = this.pestana;
			const $body = this.$cuerpo.find("tbody").empty();
			this.filas.forEach((d) => {
				$body.append(
					`<tr data-name="${esc(d.name)}" tabindex="0">${p.columnas.map((c) => this.celda(d, c, currency)).join("")}</tr>`
				);
			});
			if (!this.filas.length) {
				$body.append(`<tr class="empty"><td colspan="${p.columnas.length}">No hay registros con este filtro.</td></tr>`);
			}
			this.$cuerpo.find("[data-count]").text(`${this.filas.length} de ${count} registros`);
			this.$cuerpo.find(".totals").html(
				totals.map(([texto, monto]) => `<span>${texto}: <strong>${format_currency(monto, currency)}</strong></span>`).join("")
			);
			this.$cuerpo.find("[data-more]").toggleClass("hidden", this.filas.length >= count);
			this.seleccionar(this.seleccion && this.seleccion.name);
		}

		seleccionar(name) {
			this.seleccion = this.filas.find((d) => d.name === name) || null;
			this.$cuerpo.find("tbody tr").each((_, el) => {
				$(el).toggleClass("selected", !!this.seleccion && el.dataset.name === this.seleccion.name);
			});
			this.pestana.acciones.forEach((accion) => {
				let activo = accion.libre ? true : !!this.seleccion;
				if (activo && accion.cuando) activo = !!accion.cuando(this.seleccion);
				accion.$boton && accion.$boton.prop("disabled", !activo);
			});
		}
	}

	function pagina(nombre, titulo, config) {
		frappe.pages[nombre].on_page_load = (wrapper) => {
			const page = frappe.ui.make_app_page({ parent: wrapper, title: titulo, single_column: true });
			wrapper.pantalla = new Pantalla(page, { modulo: nombre, ...config() });
		};
		frappe.pages[nombre].on_page_show = (wrapper) => wrapper.pantalla && wrapper.pantalla.actualizar();
	}

	window.melisa = {
		pagina, barra_modulos, tarjetas, permitido, ESTILO,
		crear, abrir, duplicar, imprimir, contabilizar, anular, pagar, devolver, correo,
		acciones_documento, informe, con_saldo,
	};
})();
