"""Convierte una cantidad de euros a dólares."""

TIPO_CAMBIO = 1.08

euros = 250
dolares = euros * TIPO_CAMBIO
print(euros, "euros son", dolares, "dólares")

#Tiene documentacion
#no tiene imortaciones
#En la linea 3 tiene una costante
#No tiene definiciones de funciones
#No contiene bloque principal


"""Muestra la raíz cuadrada y el cuadrado de un número."""

import math

NUMERO = 49

if __name__ == "__main__":
    raiz = math.sqrt(NUMERO)
    cuadrado = NUMERO ** 2
    print("Raíz:", raiz)
    print("Cuadrado:", cuadrado)

#Tiene documentaciones
#En la linea 3 tiene una importacion
#En la linea 5 tiene una constante
#No contiene definiciones
#En la linea 7 contiene un bloque principal


"""Simula la tirada de un dado de seis caras."""

import random

CARAS = 6

if __name__ == "__main__":
    tirada = random.randint(1, CARAS)
    print("Ha salido un", tirada)
    print("Prueba Git")

#Tiene documentaciones
#En la linea 3 tiene una importacion
#En la linea 5 tiene una constante
#No contiene definiciones
#En la linea 7 contiene un bloque principal

