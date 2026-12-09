""" Precio de una entrada de cine """

PRECIO_GENERAL= 9
PRECIO_PREFERENCIAL= 6
SUPLEMENTO= 1
DESCUENTO= 0.25

edad = float(input("Edad: "))
dia = float(input("Día de la semana (1 = lunes ... 7 = domingo): "))


if edad < 0 or dia < 1 or dia > 7:
    print("dato no valido")
elif edad < 12 or edad > 64 :
    valor_entrada = PRECIO_PREFERENCIAL
else :
    valor_entrada = PRECIO_GENERAL


if dia >= 6 <= 7 :
    valor_entrada = valor_entrada + SUPLEMENTO
elif dia == 3:
    valor_descuento = valor_entrada * DESCUENTO
    valor_entrada = valor_entrada - valor_descuento
else :
    print("El valor de su edad es incorrecto")

print(f"Precio de la entrada: {valor_entrada:.2f} €".replace(".",","))





