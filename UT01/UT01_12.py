"""Comentarios útiles."""

#asignacion de variables
capital = 12000
interes_anual = 4.5
anios = 5

i = interes_anual / 100 / 12
n = anios * 12
cuota = capital * i / (1 - (1 + i) ** -n) #sistema de amortizacion frances
total = cuota * n
print(cuota)
print(total - capital) #imprime el total del capital

"""Comentarios útiles."""

# Variables del triangulo
base = 7
altura = 4
# formula del area
area = base * altura / 2 #
# imprime area
print(area)