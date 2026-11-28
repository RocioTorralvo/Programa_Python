"""Punto de entrada: muestra el informe de compromiso de las sesiones."""

from src.datos import SESIONES
from src.reporte import imprimir_reporte


def main():
    """Carga la matriz de sesiones e imprime el informe de compromiso."""
    imprimir_reporte(SESIONES)


if __name__ == "__main__":
    main()
