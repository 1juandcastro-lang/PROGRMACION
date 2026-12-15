"""Documentación del menú de conversión."""

"""
Controla el aforo de una sala con un menú.

El programa registra la entrada y la salida de personas de una sala,
sin superar el aforo máximo ni bajar de cero.

Conversión utilizada:
- La opción introducida por el usuario se convierte a entero.

Uso:
    python UT02_A17.py

Equivalencias:
    1 -> Entra una persona
    2 -> Sale una persona
    0 -> Terminar
"""

AFORO_MAXIMO = 2
MENU = "1. Entra  2. Sale  0. Terminar"


if __name__ == "__main__":

    personas = 0
    opcion = -1

    # El bucle continúa hasta que el usuario elige la opción 0.
    while opcion != 0:

        print(MENU)

        # Se repite la lectura hasta obtener una opción válida.
        valido = False

        while not valido:
            try:
                opcion = int(input("Opción: "))

                if opcion in (0, 1, 2):
                    valido = True
                else:
                    print("Debe introducir 0, 1 o 2.")

            except ValueError:
                print("Debe introducir un número entero.")

        match opcion:

            case 1:
                if personas < AFORO_MAXIMO:
                    personas += 1
                else:
                    print("Aforo completo.")

            case 2:
                if personas > 0:
                    personas -= 1
                else:
                    print("La sala está vacía.")

            case 0:
                print("Programa terminado.")

        if opcion != 0:
            print(f"Personas en la sala: {personas}")