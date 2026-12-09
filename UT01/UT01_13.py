"""datos de un estudiante """

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
anio = (edad + 1)
nota1=float(input("Ingrese su nota: ").replace(",", "."))
nota2 =float(input("Ingrese su nota: ").replace(",", "."))
nota3 =float(input("Ingrese su nota: ").replace(",", "."))
media = (nota1 + nota2 + nota3) / 3
print("Hola, " + nombre, ". el año que viene tendras ", + anio,
      " años.","\n","Tu nota media es ", (round(media, 2) ), sep="")







