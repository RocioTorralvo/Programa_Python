"""Generacion del informe de compromiso de las sesiones."""

from src.compromiso import clasificar_compromiso


def generar_reporte(sesiones):
    """Arma el informe con el ID de cada cliente y su compromiso final.

    Args:
        sesiones (list[list]): Matriz donde cada fila es
            [ID del cliente, duracion en segundos, numero de clics].

    Returns:
        list[tuple]: Lista de tuplas (id_cliente, clasificacion), en el
        mismo orden de la matriz.

    Examples:
        >>> generar_reporte([[1, 200, 10], [2, 30, 5]])
        [(1, 'Alto'), (2, 'Bajo')]
    """
    return [
        (id_cliente, clasificar_compromiso(duracion, clics))
        for id_cliente, duracion, clics in sesiones
    ]


def imprimir_reporte(sesiones):
    """Muestra por pantalla el informe de compromiso.

    Args:
        sesiones (list[list]): Matriz de sesiones con el formato
            [ID del cliente, duracion en segundos, numero de clics].
    """
    print("=== Informe de compromiso de sesiones ===")
    print(f"{'ID Cliente':<12}{'Compromiso'}")
    print("-" * 24)
    for id_cliente, nivel in generar_reporte(sesiones):
        print(f"{id_cliente:<12}{nivel}")
