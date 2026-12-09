"""Suma de numero hasta un 0"""

MENSAJE = "Numero (0 para terminar): "

numero_leido = 0
positivos = 0
suma = 0

numero = int(input(MENSAJE)) #lectura anticipada

while numero != 0:
    numero_leido += 1
    suma += numero

    if numero > 0:
        positivos += 1

    numero = int(input(MENSAJE))

print(f"Numero leidos: {numero_leido}")
print(f"Suma: {suma}" )
print(f"Positivos: {positivos}")

#Si el primer numero es 0 no se ejecuta el bucle
#Por que la condicion seria falsa desde el principio