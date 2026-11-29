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
| Bajo  | duracion < 60 segundos **y** clics < 3  |
| Medio | cualquier otro caso                     |

## Como usarlo

```
python main.py
```

Al iniciar pregunta que datos usar:

1. **Datos de prueba**: usa la matriz de ejemplo de `src/datos.py`.
2. **Ingresar manualmente**: pide ID, duracion y clics de cada sesion. Se
   exigen **al menos 5 sesiones**; despues del minimo se puede seguir
   agregando o terminar.

## Pruebas

```
python -m unittest discover -s tests -t .
```