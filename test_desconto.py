import unittest
from desconto import calcular_total

class TesteCalcularTotal(unittest.TestCase):
    def test_compra_abaixo_de_100_sem_desconto(self):
        valor = 99.99
        self.assertEqual(calcular_total(valor), 99.99)

    def test_a_partir_de_100_10_desconto(self):
        valor =  100
        self.assertEqual(calcular_total(valor), 90)

    def test_a_partir_de_500_20_desconto(self):
        valor = 500
        self.assertEqual(calcular_total(valor), 400)

    def test_valores_negativos_deve_gerar_uma_execao(self):
        with self.assertRaises(ValueError):
            calcular_total(-1)

    def test_compra_igual_zero(self):
        with self.assertRaises(ValueError):
            calcular_total(0)

if __name__ == "__main__":
    unittest.main()