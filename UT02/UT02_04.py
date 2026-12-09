"""Suma de los pares y vocales de un texto"""

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

#Parte A

n = int(input("n: "))
suma_while = 0
suma_for = 0
contador = 2


#Suma con while

while contador <= n :
    suma_while = suma_while + contador
    contador = contador + 2
print(f"Suma de los pares (while): {suma_while}")

#Suma con for

for numero in range(2, n + 1, 2):
    suma_for += numero

print(f"Suma de los pares (for): {suma_for}")

#contador de vocales

texto = input("Texto: ")
contador_vocales = 0

for letra in texto :
   if letra in VOCALES :
     contador_vocales += 1

print(f"Vocal: {contador_vocales}")