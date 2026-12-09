"""Adivina el numero"""

import random

MAX_INTENTOS = 7

numero = random.randint(1, 100)
intento = 0
numero_acertado = 0

print("He pensado un numero del 1 al 100")

while intento < MAX_INTENTOS and numero != numero_acertado:
     intento += 1
     numero_acertado = int(input(f"Intento {intento}:  "))
     if numero > numero_acertado:
         print("Es mayor")
     elif numero < numero_acertado:
         print("Es menor")
     else :
         print(f"¡Acertado en {intento} intentos!")

if intento > MAX_INTENTOS:
    print("¡Te has quedado sin intentos!")
    print(f"El numero es {numero}")

