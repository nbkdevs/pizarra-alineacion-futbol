import unittest
from pizarra_alineacion_futbol import analizar_alineacion, dibujar_campo, listar_sistemas

class TestAlineacion(unittest.TestCase):
    def test_sistemas(self):
        self.assertEqual(len(listar_sistemas()), 6)
    def test_calculo(self):
        r = analizar_alineacion("4-2-3-1", [30, 26, 28, 25, 24, 27, 26, 23, 22, 24, 25])
        self.assertEqual(r["total_jugadores"], 11)
        self.assertEqual(r["delanteros"], 1)
        self.assertGreaterEqual(r["indice_equilibrio"], 50)
    def test_campo(self):
        c = dibujar_campo("3-5-2")
        self.assertIn("[POR1]", c)
        self.assertIn("[MED5]", c)
    def test_error(self):
        with self.assertRaises(ValueError):
            analizar_alineacion("1-1-8")

if __name__ == "__main__":
    unittest.main()
