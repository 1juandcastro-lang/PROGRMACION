"""Triangulo de asteriscos y tablas de multiplcar"""

altura = int(input("Ingrese su altura: "))

for fila in range(1, altura + 1):
    for _ in range(fila):
        print("*", end=" ")
    print()


for tabla in range(1, 11):
    print()
    print("Tabla del", tabla)
    for factor in range(1, 11):
        producto = tabla * factor
        print(f"{tabla:2} x {factor:2} = {producto:3}")