""" Piedra, papel o tijera """

import random

VICTORIA = 3

victoria_jugador = 0
victoria_ordenador = 0

while VICTORIA > victoria_jugador and victoria_ordenador < VICTORIA:

    print(f"{'Menu':*^20}")

    #Momento de eleccion de opciones


    usuario = int(input(f" 1. Tijera 2. Papel 3. Piedra"))
    ordenador = random.randint(1, 3)
    print(f"El ordenador saca {ordenador}")

    #Mecanica de empate

    if usuario == 1 and ordenador == 1 or usuario == 2 and ordenador == 2 or usuario == 3 and ordenador == 3:
        print("Empate: se repite la partida.")

    elif (ordenador == 1 and usuario == 2 or
          ordenador == 3 and usuario == 1 or
          ordenador == 2 and usuario == 3) :
            print(f"{'Gana el ordenador'}")
            victoria_ordenador += 1

    elif (usuario == 1 and ordenador == 2 or
          usuario == 3 and usuario == 1 or
          usuario == 2 and ordenador == 3) :
            print(f"{'Ganas esta partida'}")
            victoria_jugador += 1
    else :
        print(f"{'empate'}")