"""Funciones que crean, muestran y modifican los tableros del juego.

Se utilizan dos tableros (listas de listas):
- Real: '.' = agua; 'B' = parte del barco.
- Visible: '?' = sin descubrir; '.' = agua; 'X' = tocado.
"""

import random

# Medidas del tablero y longitud del único barco.
FILAS = 8
COLUMNAS = 8
LONGITUD_BARCO = 4


def crear_tablero(simbolo="?"):
    """Devuelve un tablero 8 x 8 rellenado con el carácter indicado.

    Cada fila se crea como una lista independiente. 
    """
    # crea una matriz (lista de listas) con tantas filas como indique FILAS 
    # y tantas columnas como indique COLUMNAS. Todas las posiciones contienen el valor de simbolo.
    return [[simbolo for _ in range(COLUMNAS)] for _ in range(FILAS)]

# Equivalencia si se hubiera implentado con dos FOR
""" tablero = []

    # Primer FOR: recorre las filas
    for f in range(FILAS):

        # Crear una lista vacía para cada fila
        fila = []

        # Segundo FOR: recorre las columnas
        for c in range(COLUMNAS):

            # Añadir el símbolo a la fila
            fila.append(simbolo)

        # Cuando la fila está completa,
        # añadirla al tablero
        tablero.append(fila)

    # Devolver la matriz completa
    return tablero """


def mostrar_tablero(tablero):
    """Muestra una matriz con números de fila y columna del 1 al 8."""
    print("\n     " + "".join(f"{columna:>3}" for columna in range(1, COLUMNAS + 1)))
    print("    " + "---" * COLUMNAS)

    for numero_fila, fila in enumerate(tablero, start=1):
        print(f"{numero_fila:>3} |" + "".join(f"{valor:>3}" for valor in fila))
    print()

def colocar_barco(tablero_real):
    """Sitúa aleatoriamente un barco de 4 casillas consecutivas.

    La posición inicial se limita para que el barco quepa dentro del
    tablero, tanto si se coloca en horizontal como en vertical.
    """
    orientacion = random.choice(("horizontal", "vertical"))

    if orientacion == "horizontal":
        fila = random.randint(0, FILAS - 1)
        columna = random.randint(0, COLUMNAS - LONGITUD_BARCO)

        for desplazamiento in range(LONGITUD_BARCO):
            tablero_real[fila][columna + desplazamiento] = "B"
    else:
        fila = random.randint(0, FILAS - LONGITUD_BARCO)
        columna = random.randint(0, COLUMNAS - 1)

        for desplazamiento in range(LONGITUD_BARCO):
            tablero_real[fila + desplazamiento][columna] = "B"

def disparar(tablero_real, tablero_visible, fila, columna):
    """Registra un disparo. Recibe índices de Python (0 a 7).

    Devuelve uno de estos textos:
    - 'REPETIDO': esa casilla ya había sido descubierta; no gasta intento.
    - 'TOCADO': se ha alcanzado una casilla nueva del barco.
    - 'AGUA': se ha disparado al agua.
    """
    if tablero_visible[fila][columna] != "?":
        print("Ya has disparado a esa casilla. No se consume ningún intento.")
        return "REPETIDO"

    if tablero_real[fila][columna] == "B":
        tablero_visible[fila][columna] = "X"
        print("¡TOCADO!")
        return "TOCADO"

    tablero_visible[fila][columna] = "."
    print("AGUA")
    return "AGUA"