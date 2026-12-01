# 5099_Juego_hundir_la_flota
# Hundir la Flota — Proyecto modular

**Python 3.10 o posterior.** Un barco de cuatro casillas en una matriz de 8 × 8. Quince intentos para hundirlo.

## Archivos

```text
Hundir_la_Flota_Modular/
├── main.py       # jugar(), menú, contadores y final de partida
├── tablero.py    # matrices, presentación, barco aleatorio y disparos
├── entradas.py   # validación de números y coordenadas
└── README.md
```

## Ejecución

1. Descomprimir el ZIP y abrir la carpeta en VS Code.
2. Abrir la terminal **en la misma carpeta que contiene main.py**.
3. Ejecutar:

   ```bash
   python main.py
   ```

   En algunos sistemas se utiliza `python3 main.py` o `py main.py`.

No se necesitan bibliotecas externas: `random` está incluido en Python.

## Reglas

- Elegir una posición mediante fila y columna del 1 al 8.
- `?` indica casilla no descubierta; `X`, tocado; `.`, agua.
- Los disparos repetidos no consumen intentos.
- Se gana con cuatro impactos, incluso si el cuarto llega en el intento 15.
- Se pierde al agotar los 15 intentos sin hundir el barco.
- El tablero real con el barco se revela al terminar.

## Importación entre módulos

- `main.py` importa las funciones de `tablero.py` y `entradas.py`.
- `entradas.py` recibe las dimensiones como parámetros y no necesita importar otros módulos del proyecto.
- No ejecutar `tablero.py` o `entradas.py` directamente para empezar la partida; el punto de entrada es `main.py`.
