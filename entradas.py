"""Funciones para pedir datos al usuario y validar las entradas."""


def pedir_entero(mensaje, minimo, maximo):
    """Solicita un entero dentro del intervalo inclusivo [minimo, maximo].

    Si el texto no se convierte a entero, captura ValueError y vuelve
    a solicitarlo. Un entero fuera de rango también se vuelve a pedir.
    """
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Error: debes introducir un número entero.")
            continue

        if minimo <= valor <= maximo:
            return valor

        print(f"Error: el número debe estar entre {minimo} y {maximo}.")


def pedir_posicion(filas, columnas):
    """Pide fila y columna (desde 1) y devuelve índices Python (desde 0).

    Recibir las dimensiones como parámetros mantiene este módulo
    independiente de los detalles del tablero.
    """
    fila = pedir_entero(f"Introduce la fila (1-{filas}): ", 1, filas)
    columna = pedir_entero(f"Introduce la columna (1-{columnas}): ", 1, columnas)
    return fila - 1, columna - 1
