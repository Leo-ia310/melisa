import unittest

from erpnext.accounts import niif_ajustes as niif


class TestAjustesNIIF(unittest.TestCase):
	def test_incobrables(self):
		saldos = [("range1", "a", 1000), ("range4", "b", 500)]
		_, total = niif.estimacion_por_antiguedad(saldos, {"range1": 1, "range4": 50})
		self.assertEqual(total, 260)

	def test_valor_neto_realizable(self):
		# costo 100, neto 110 * 0.8 = 88
		self.assertEqual(niif.perdida_por_valor_neto(10, 100, 110, 20), 120)
		self.assertEqual(niif.perdida_por_valor_neto(10, 100, 200, 20), 0)

	def test_impuesto_diferido(self):
		partidas = [
			{"tipo": "Activo", "importe_libros": 900, "base_fiscal": 800},
			{"tipo": "Pasivo", "importe_libros": 200, "base_fiscal": 0},
		]
		self.assertEqual(niif.impuesto_diferido(partidas, 30), (60, 30))

	def test_arrendamiento(self):
		valor, filas = niif.tabla_de_arrendamiento(1000, 12, 12)
		self.assertAlmostEqual(valor, 11255.08, places=2)
		self.assertEqual(filas[-1][4], 0)
		self.assertAlmostEqual(sum(f[3] for f in filas), valor, delta=0.05)
		anticipado, filas = niif.tabla_de_arrendamiento(1000, 12, 12, anticipada=True)
		self.assertGreater(anticipado, valor)
		self.assertEqual(filas[0][2], 0)
		self.assertEqual(filas[-1][4], 0)
