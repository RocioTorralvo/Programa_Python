# EF_POA - Compromiso de sesiones

Herramienta que evalua el nivel de compromiso de las sesiones de clientes
en una plataforma digital.

Cada sesion es una fila con el formato:

```
[ID del cliente, duracion de la sesion (segundos), numero de clics]
```

## Reglas de clasificacion

| Nivel | Condicion                               |
|-------|-----------------------------------------|
| Alto  | duracion > 180 segundos **y** clics > 8 |
| Bajo  | duracion < 60 segundos **o** clics < 3  |
| Medio | cualquier otro caso                     |

## Como usarlo

```
python main.py
```

## Pruebas

```
python -m unittest discover -s tests -t .
```