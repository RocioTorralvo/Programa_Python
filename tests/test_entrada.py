"""Pruebas de la captura de datos por consola."""

import io
import unittest
from contextlib import redirect_stdout

from src.datos import SESIONES
from src.entrada import elegir_sesiones, leer_numero, pedir_sesiones


def simular(*respuestas):
    """Devuelve una funcion que entrega las respuestas una por una."""
    it = iter(respuestas)
    return lambda _mensaje="": next(it)


class TestLeerNumero(unittest.TestCase):
    """Validacion de numeros ingresados."""

    def test_repite_hasta_que_sea_valido(self):
        with redirect_stdout(io.StringIO()):
            valor = leer_numero("n: ", int, simular("abc", "-3", "7"))
        self.assertEqual(valor, 7)


class TestPedirSesiones(unittest.TestCase):
    """La captura manual exige minimo 5 sesiones."""

    def test_no_pregunta_por_mas_antes_del_minimo(self):
        respuestas = ["1", "100", "5"] * 5 + ["n"]
        with redirect_stdout(io.StringIO()):
            sesiones = pedir_sesiones(5, simular(*respuestas))
        self.assertEqual(len(sesiones), 5)

    def test_permite_agregar_mas_del_minimo(self):
        respuestas = ["1", "100", "5"] * 5 + ["s"] + ["2", "50.5", "4"] + ["n"]
        with redirect_stdout(io.StringIO()):
            sesiones = pedir_sesiones(5, simular(*respuestas))
        self.assertEqual(len(sesiones), 6)
        self.assertEqual(sesiones[-1], [2, 50.5, 4])


class TestElegirSesiones(unittest.TestCase):
    """Menu para elegir entre datos de prueba o manuales."""

    def test_opcion_datos_de_prueba(self):
        with redirect_stdout(io.StringIO()):
            sesiones = elegir_sesiones(simular("1"))
        self.assertEqual(sesiones, SESIONES)

    def test_opcion_manual(self):
        respuestas = ["2"] + ["9", "120", "6"] * 5 + ["n"]
        with redirect_stdout(io.StringIO()):
            sesiones = elegir_sesiones(simular(*respuestas))
        self.assertEqual(len(sesiones), 5)

    def test_opcion_invalida_vuelve_a_preguntar(self):
        with redirect_stdout(io.StringIO()):
            sesiones = elegir_sesiones(simular("x", "1"))
        self.assertEqual(sesiones, SESIONES)


if __name__ == "__main__":
    unittest.main()