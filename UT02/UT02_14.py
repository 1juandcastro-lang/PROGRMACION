"""Predice el orden de los mensajes (1)."""

for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento\n")

# Con el for le estas dando un rango de 2 a 0 disminuyendo de a uno
# y dentro del try haces que resultado sea igual a 10 divido al numero que este metido ene el grupo
# cuando el for es cero salta la exepcion de ZeroDivisionError
# cuando el divisor no es cero y se ejecuta el else
# el finally SIEMPRE se ejecuta

"""Predice el orden de los mensajes (2)."""

for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")

#Este bucle te va a verficar los tres carcarteres que estan declarados en el for
#Cuando sea entero y sea diferente a 0 se hara la operacion
#Cuando no sea entero se pintara el except ValueError con el print indicado
#Cuando sea cero se pinta el primer print por que sigue siendo entero pero despues se va al except ZeroDivisionError
#El print este afuera del bucle entonces se pinta cuando se salga el bucle

#Me equivoque el 0 no se pinta el primer print solo el except

"""Predice el orden de los mensajes (3)."""

texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")

#Dara error de TypeError por que no se puede sumar un str con un int
#va a mostrar el finally ya que esta dentro del try y el print de fin del programa

#No se muestra el print del final solo se muestra el finally y el inico que no lo mencione