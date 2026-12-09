"""Bucles sin sentencias de salto"""

"""Pide la contraseña hasta que se escribe la correcta."""

CLAVE = "python26"

intentos = 1
texto = input("Contraseña: ")

while texto != CLAVE:
        print("Contraseña incorrecta")
        texto = input("Vuelve a introducir contraseña: ")
        intentos += 1
print("Acceso concedido en el intento", intentos)


"""Muestra el menor divisor mayor que 1 de un numero."""

numero = int(input("Numero (mayor que 1): "))
divisor = 1

while divisor <= numero and numero % divisor != 0 :
          divisor += 1
if divisor <= numero:
    print(f"Menor divisor: {divisor}")

"""Bucles con continue: predice la salida."""

# Bucle 1

for n in range(1, 8):
    if n % 2 != 0:
        print(n, end=" ")
print()

# Bucle 2

total = 0

for n in range(1, 6):
    if n == 3 :
     total += n
    else :
     total += n
print("Total: ", total)

# Bucle 3


consonantes = 0

for letra in "programa":
    if letra in "aeiou":
      consonantes = consonantes
    else :
     consonantes += 1
print("Consonantes: ", consonantes)

