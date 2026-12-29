import unittest

from erpnext.regional.nicaragua.nomina import ir_anual


class TestIRTrabajo(unittest.TestCase):
	def test_tabla_progresiva(self):
		self.assertEqual(ir_anual(100000), 0)
		self.assertEqual(ir_anual(200000), 15000)
		self.assertEqual(ir_anual(223200), 19640)
		self.assertEqual(ir_anual(350000), 45000)
		self.assertEqual(ir_anual(600000), 112500)
