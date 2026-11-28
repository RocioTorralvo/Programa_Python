"""Datos de ejemplo: matriz de sesiones de clientes en la plataforma."""

# Cada fila tiene el formato:
#   [ID del cliente, duracion de la sesion (en segundos), numero de clics]
SESIONES = [
    [101, 240, 12],  # sesion larga y con muchos clics
    [102, 45, 10],   # muy corta, aunque con clics
    [103, 300, 2],   # larga pero casi sin clics
    [104, 120, 5],   # intermedia
    [105, 181, 9],   # justo por encima de los limites de "Alto"
    [106, 180, 9],   # en el limite de duracion
    [107, 90, 3],    # en el limite bajo de clics
    [108, 60, 20],   # en el limite bajo de duracion
]