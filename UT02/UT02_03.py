"""Calculadora de cuatro operaciones."""
from dataclasses import replace

num1 = float(input("Ingrese un numero: ").replace(",", "."))
operacion = str(input("Ingrese operacion: "))
num2 = float(input("Ingrese un numero: ").replace(",", "."))

match operacion:
    #condiciones de las operaciones
    case "+":
        print(f"resultados: {num1 + num2:.2f}".replace(".", ","))
    case "-":
        print(f"resultados: {num1 - num2:.2f}".replace(".", ","))
    case "x" | "*":
        print(f"resultados: {num1 * num2:.2f}".replace(".", ","))
    case "/":
        if num2 == 0: #condicon de dividir por 0
         print("No se puede dividir entre 0")
        else :
         print(f"resultado: {num1 / num2:.2f}".replace(".",","))
    case _:
        print(f"operacion no valida {operacion}")


