""" Divisoin segura """

dividendo = input("Dividendo: ").replace(".", ",")
divisor = input("Divisor: ").replace(".", ",")

try :
    dividendo = float(dividendo)
    divisor = float(divisor)
    resulta = dividendo / divisor

except  ValueError :
    print("da error")
except ZeroDivisionError :
    print("Error: el divisor no puede ser 0")
else :
    print("resultado: ", resulta)
finally:
    print("Operacion terminada")
