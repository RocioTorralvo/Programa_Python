"""Entrada de datos por consola: elegir el origen y capturar sesiones."""

from src.datos import SESIONES

MINIMO_SESIONES = 5


def leer_numero(mensaje, tipo=int, entrada=input):
    """Pide un numero no negativo y repite la pregunta hasta que sea valido.

    Args:
        mensaje (str): Texto que se le muestra al usuario.
        tipo (type): Tipo esperado, ``int`` o ``float``. Por defecto ``int``.
        entrada (callable): Funcion que lee el texto (``input`` por defecto;
            se puede cambiar para hacer pruebas).

    Returns:
        int | float: El numero ingresado, mayor o igual a cero.
    """
    while True:
        texto = entrada(mensaje).strip()
        try:
            valor = tipo(texto)
        except ValueError:
            print(f"  Valor invalido, escribe un numero ({tipo.__name__}).")
            continue
        if valor < 0:
            print("  El valor no puede ser negativo.")
            continue
        return valor


def pedir_sesion(numero, entrada=input):
    """Pide los tres datos de una sesion.

    Args:
        numero (int): Numero de la sesion que se esta capturando (solo para
            mostrarlo en pantalla).
        entrada (callable): Funcion que lee el texto (``input`` por defecto).

    Returns:
        list: Fila con el formato [ID del cliente, duracion en segundos,
        numero de clics].
    """
    print(f"Sesion {numero}:")
    id_cliente = leer_numero("  ID del cliente: ", int, entrada)
    duracion = leer_numero("  Duracion en segundos: ", float, entrada)
    clics = leer_numero("  Numero de clics: ", int, entrada)
    if duracion.is_integer():
        duracion = int(duracion)
    return [id_cliente, duracion, clics]


def pedir_sesiones(minimo=MINIMO_SESIONES, entrada=input):
    """Captura la matriz de sesiones, exigiendo al menos ``minimo`` filas.

    Pasado el minimo, pregunta si se quiere agregar otra sesion.

    Args:
        minimo (int): Cantidad minima de sesiones a capturar.
        entrada (callable): Funcion que lee el texto (``input`` por defecto).

    Returns:
        list[list]: Matriz de sesiones capturadas.
    """
    sesiones = []
    while True:
        sesiones.append(pedir_sesion(len(sesiones) + 1, entrada))
        if len(sesiones) < minimo:
            continue
        otra = entrada("Agregar otra sesion? (s/n): ").strip().lower()
        if otra not in ("s", "si"):
            return sesiones


def elegir_sesiones(entrada=input):
    """Pregunta si se usan los datos de prueba o se ingresan a mano.

    Args:
        entrada (callable): Funcion que lee el texto (``input`` por defecto).

    Returns:
        list[list]: La matriz de prueba (``SESIONES``) o la capturada por el
        usuario (minimo 5 sesiones).
    """
    print("Que datos quieres usar?")
    print("  1) Datos de prueba")
    print("  2) Ingresar los datos manualmente")
    while True:
        opcion = entrada("Opcion: ").strip()
        if opcion == "1":
            return [fila[:] for fila in SESIONES]
        if opcion == "2":
            print(f"Debes ingresar al menos {MINIMO_SESIONES} sesiones.")
            return pedir_sesiones(MINIMO_SESIONES, entrada)
        print("  Opcion invalida, escribe 1 o 2.")