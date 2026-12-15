""" Piedra, papel o tijera """

import random

VICTORIA = 3

victoria_jugador = 0
victoria_ordenador = 0

while victoria_jugador < VICTORIA and victoria_ordenador < VICTORIA:

    print(f"\n{'MENÚ':*^20}")

    usuario = int(input("1. Piedra\n2. Papel\n3. Tijera\nElige: "))

    while usuario not in (1, 2, 3):
        usuario = int(input("Opción no válida. Elige 1, 2 o 3: "))

    ordenador = random.randint(1, 3)

    match ordenador:
        case 1:
            print("El ordenador saca Piedra")
        case 2:
            print("El ordenador saca Papel")
        case 3:
            print("El ordenador saca Tijera")

    if usuario == ordenador:
        print("Empate. No cuenta.")

    elif ((usuario == 1 and ordenador == 3) or
          (usuario == 2 and ordenador == 1) or
          (usuario == 3 and ordenador == 2)):
        print("Ganas esta partida.")
        victoria_jugador += 1

    else:
        print("Gana el ordenador.")
        victoria_ordenador += 1

    print(f"Marcador -> Jugador: {victoria_jugador} | Ordenador: {victoria_ordenador}")

if victoria_jugador == VICTORIA:
    print("\n¡Has ganado la serie!")
else:
    print("\nEl ordenador ha ganado la serie.")