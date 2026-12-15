""" Lectura validada de notas entre 0 y 10."""

def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""

    valido = False

    while not valido:
        texto = input("Nota (0-10): ")

        try:
            nota = float(texto.replace(",", "."))

            if 0 <= nota <= 10:
                valido = True
            else:
                print("La nota debe estar entre 0 y 10.")

        except ValueError:
            print(texto, "no es un número.")

    return nota


# Programa principal: lee las tres notas y muestra la media
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

nota_media = (nota1 + nota2 + nota3) / 3

print(f"Nota media: {nota_media:.2f}".replace(".", ","))