"""Logica de negocio para clasificar el compromiso de una sesion."""

# Umbrales de las reglas, por si luego hay que ajustarlos
DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Clasifica el nivel de compromiso de una sesion.

    Reglas:
        - "Alto":  duracion > 180 segundos y clics > 8.
        - "Bajo":  duracion < 60 segundos y clics < 3.
        - "Medio": cualquier otro caso.

    Args:
        duracion (int | float): Duracion de la sesion en segundos.
        clics (int): Numero de clics realizados en la sesion.

    Returns:
        str: "Alto", "Medio" o "Bajo" segun corresponda.

    Examples:
        >>> clasificar_compromiso(240, 12)
        'Alto'
        >>> clasificar_compromiso(45, 10)
        'Bajo'
        >>> clasificar_compromiso(120, 5)
        'Medio'
    """
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    if duracion < DURACION_BAJA and clics < CLICS_BAJOS:
        return "Bajo"
    return "Medio"
