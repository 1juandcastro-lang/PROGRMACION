"""Muestra la temperatura mínima (contiene un error)."""

dias = int(input("Número de días: "))

minima = 0
dia = 1
while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if dia == 1 or temperatura < minima:
        minima = temperatura

    dia += 1
print("Temperatura mínima:", minima)


#  Vuelta  | dia | temperatura | minima |
#  Inicial |  1  | ----------- |   0    |
#     1    |  1  |     12      |   0    |
#     2    |  2  |      9      |   0    |
#     3    |  3  |     15      |   0    |

# La variable minima se inicializa con 0. Como todas las temperaturas introducidas (12, 9 y 15)
# Son mayores que 0, la condicion para actualizar la minima nunca se cumple, por lo que minima
# sigue valiendo 0 hasta el final

# Correcion

# Sin cambiar la estructura del programa, basta con inicializar minima con la primera
# temperatura leida antes del bucle (o en la primera iteracion)

#  Vuelta  | dia | temperatura | minima |
#  Inicial |  1  |     12      |   0    |
#     1    |  1  |     12      |   0    |
#     2    |  2  |      9      |   0    |
#     3    |  3  |     15      |   0    |