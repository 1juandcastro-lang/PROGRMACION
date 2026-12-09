"""UT02_A13. Lectura validada de notas entre 0 y 10."""
from codecs import replace_errors


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""


NOTAMAXIMA = 0
NOTAMINIMA = 10


def leer_nota():
    NOTAMINIMA = 0
    NOTAMAXIMA = 10

    valido = False

    while not valido:
        nota = input("Nota (0-10): ".replace("," , "."))

        try:
            nota = float(nota.replace(",", "."))

            if NOTAMINIMA <= nota <= NOTAMAXIMA:
                valido = True
            else:
                print("La nota debe estar entre 0 y 10.")

        except ValueError :
            print(nota, "No es un numero.")

    return nota

# Programa principal: lee las tres notas y muestra la media
print("Notas de las tres actividades")
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()
nota_media = (nota1 + nota2 + nota3) / 3

print(f"Nota media {nota_media:.2f}".replace("." , ","))