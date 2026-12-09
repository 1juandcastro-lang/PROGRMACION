""" Numero primos y si suma de digitos """

# Parte A: números primos

n = int(input("Primos hasta: "))

print("Primos:", end=" ")

for numero in range(2, n + 1):
    es_primo = True

    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primo = False

    if es_primo:
        print(numero, end=" ")

print()

# Parte B: cifras y suma de cifras

numero = int(input("\nIntroduce un entero positivo: "))

cifras = 0
suma = 0

while numero > 0:
    suma += numero % 10
    cifras += 1
    numero //= 10

print("Número de cifras:", cifras)
print("Suma de cifras:", suma)