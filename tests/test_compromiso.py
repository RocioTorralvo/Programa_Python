"""Pruebas de la clasificacion de compromiso y del reporte."""

import unittest

from src.compromiso import clasificar_compromiso
from src.reporte import generar_reporte


class TestClasificarCompromiso(unittest.TestCase):
    """Casos de la funcion clasificar_compromiso, incluidos los limites."""

    def test_alto(self):
        self.assertEqual(clasificar_compromiso(240, 12), "Alto")

    def test_bajo_por_duracion(self):
        self.assertEqual(clasificar_compromiso(45, 10), "Bajo")

    def test_bajo_por_clics(self):
        self.assertEqual(clasificar_compromiso(300, 2), "Bajo")

    def test_medio(self):
        self.assertEqual(clasificar_compromiso(120, 5), "Medio")

    def test_limite_duracion_alta_es_medio(self):
        self.assertEqual(clasificar_compromiso(180, 9), "Medio")

    def test_limite_clics_altos_es_medio(self):
        self.assertEqual(clasificar_compromiso(200, 8), "Medio")

    def test_limites_bajos_son_medio(self):
        self.assertEqual(clasificar_compromiso(60, 3), "Medio")


class TestGenerarReporte(unittest.TestCase):
    """Casos de generar_reporte."""

    def test_reporte_en_orden(self):
        sesiones = [[1, 200, 10], [2, 30, 5], [3, 100, 5]]
        esperado = [(1, "Alto"), (2, "Bajo"), (3, "Medio")]
        self.assertEqual(generar_reporte(sesiones), esperado)


if __name__ == "__main__":
    unittest.main()
