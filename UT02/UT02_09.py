"""Menu de converison de unaidades"""

KILOMETRO = 0.621371
MENU = ("\n 1. Kilometros a millas \n 2. Millas a Kilometros \n 3. ºC a ºF \n 4. ºF a ºC \n 0. Salir ")

dato = 0
opcion = ""


while opcion != "0":
    print(MENU)
    opcion = input("Ingrese su opcion: ")
    match opcion:
        case "1":
            dato = float(input("Kilometros: " ).replace(",","."))
            print (f"{dato:.2f} = {dato * KILOMETRO :.2f} millas ".replace(".",","))
        case "2":
            dato = float(input("Millas: ").replace(",","."))
            print(f"{dato:.2f} = {dato / KILOMETRO}".replace(",","."))
        case "3":
            dato = float(input("Grados Celsius: ").replace(",","."))
            farenheit = dato * 9 / 5 + 32
            print(f"{dato:.2f} ºC = {farenheit:.2f} ºF".replace(",","."))
        case "4":
            dato = float(input("Grados Fahrenheit: ").replace(",","."))
            celsius = (dato - 32) * 5 / 9
            print(f"{dato:.2f} ºF = {celsius:.2f} ºC ".replace(",","."))
        case "0":
            print("Fin del programa")
        case _:
            print(f"opcion invalida")
            dato = float(input("Ingrese su opcion: "))



