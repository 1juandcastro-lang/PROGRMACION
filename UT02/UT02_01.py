"""" Mayor de tres numeros y paridad """
#pedidos por pantalla

num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))
num3 = int(input("Ingrese otro numero: "))

#condiciones de mayor y menor

if num1 > num2 and num1 > num3:
   num_mayor = num1
elif num2 > num1 and num2 > num3:
   num_mayor = num2
elif num3 > num1 and num3 > num2:
   num_mayor = num3
else:
    print("Opcion invalida")

print(f"El mayor es {num_mayor}")

#comprobacion de impar y par

if num_mayor % 2 == 0:
    print (f"{num_mayor} es par")
else:
    print (f"{num_mayor} es impar")

#comprobracion multiplo de 5

if num_mayor % 5 == 0:
    print (f"{num_mayor} es multiplo de 5")
else :
    print (f"{num_mayor} no es multiplo de 5")
