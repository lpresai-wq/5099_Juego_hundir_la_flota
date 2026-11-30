"""Hundir la Flota: un barco de 4 casillas en un tablero de 8 x 8.

Programa principal: contiene jugar() y controla el menú, los intentos
(15 como máximo), los impactos y las condiciones de victoria y derrota.

Para ejecutar: python main.py
Requiere Python 3.10+ para utilizar match/case.
"""
from entradas import pedir_entero, pedir_posicion # para poder usar las funciones de entradas.py

from tablero import (
    FILAS, COLUMNAS, LONGITUD_BARCO,
    crear_tablero, mostrar_tablero, colocar_barco, disparar,
)

MAX_INTENTOS = 15


def mostrar_menu():
    """Muestra las opciones disponibles sin leer ninguna entrada."""
    print("--- MENÚ PRINCIPAL ---")
    print("1. Disparar a una casilla")
    print("2. Mostrar el tablero")
    print("0. Salir del juego")



def jugar():
    """Controla la partida, el menú y las condiciones de finalización."""
    # 1. Preparar el tablero secreto: '.' = agua y 'B' = barco.
    tablero_real = crear_tablero(".") # de momento sin barco
    colocar_barco(tablero_real)


    # 2. Preparar el tablero que verá el jugador: '?' = oculto.
    tablero_visible = crear_tablero("?")


    print("========= HUNDIR LA FLOTA =========")
    print(f"Tablero de {FILAS} x {COLUMNAS}, un barco de {LONGITUD_BARCO} casillas y {MAX_INTENTOS} intentos.")
    mostrar_tablero(tablero_visible)
    print (" SE HA COLOCADO EL BARCO")
    # mostrar_tablero(tablero_real)
    
    # 3. Inicializar los contadores de disparos nuevos e impactos.
    intentos = 0
    impactos = 0

    # Mantener el menú hasta ganar, perder o elegir salir.
    while True:
        mostrar_menu()
        opcion = pedir_entero("Selecciona una opción (0-2): ", 0, 2)

        match opcion:
            case 1:
                print("Has elegido disparar")
                # Pedir una posición de 1 a 8 y traducirla a 0 a 7.
                fila, columna = pedir_posicion(FILAS, COLUMNAS)
                resultado = disparar(tablero_real, tablero_visible, fila, columna)

                # Un disparo repetido NO cuenta como intento ni impacto.
                if resultado == "REPETIDO":
                    continue

                # Solo los disparos a posiciones nuevas consumen intentos.
                intentos += 1
                if resultado == "TOCADO":
                    impactos += 1

                mostrar_tablero(tablero_visible)
                print(f"Intentos utilizados: {intentos} / {MAX_INTENTOS}")
                print(f"Impactos conseguidos: {impactos} / {LONGITUD_BARCO}\n")

                # Comprobar la victoria ANTES de comprobar la derrota.
                # Así, el cuarto acierto en el intento 15 es una victoria.
                if impactos == LONGITUD_BARCO:
                    print("¡ENHORABUENA! ¡HAS HUNDIDO EL BARCO!")
                    print(f"Intentos utilizados: {intentos}")
                    mostrar_tablero(tablero_real) # mostrar solución                   
                    return

                if intentos == MAX_INTENTOS:
                    print("FIN DE LA PARTIDA")
                    print(f"Has agotado los {MAX_INTENTOS} intentos.")
                    print(f"Impactos conseguidos: {impactos} de {LONGITUD_BARCO}.")
                    print("¡No has conseguido hundir el barco!")
                    mostrar_tablero(tablero_real)
                    return

            case 2:
                print("Has elegido mostrar el tablero")
                mostrar_tablero(tablero_visible)


            case 0:
                print("Saliendo del juego...")
                break # El juego se termina

            case _:
                print("Opción incorrecta")
                


# 5. El juego solo se inicia cuando se ejecuta main.py directamente.
# Importar este módulo desde un test NO iniciará una partida.
if __name__ == "__main__":
    jugar()