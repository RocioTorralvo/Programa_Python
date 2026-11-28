"""Punto de entrada: muestra el informe de compromiso de las sesiones."""

from src.entrada import elegir_sesiones
from src.reporte import imprimir_reporte


def main():
    """Pregunta el origen de los datos e imprime el informe de compromiso."""
    sesiones = elegir_sesiones()
    print()
    imprimir_reporte(sesiones)


if __name__ == "__main__":
    main()