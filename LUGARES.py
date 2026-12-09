import random
import os

nombres = ["Yas", "Juan", "Ale", "Adri", "Cami"]

def mostrar_fila(resultado):
    print("\n")
    print("   ".join([f"+--------+" for _ in range(5)]))
    print("   ".join([f"| {nombre:<6} |" for nombre in resultado]))
    print("   ".join([f"+--------+" for _ in range(5)]))
    print("   ".join([f" SITIO {i+1} " for i in range(5)]))
    print("\n")

while True:
    print("\n========== SORTEO DE SITIOS ==========")

    mostrar_fila(nombres)

    input("Pulsa ENTER para reasignar los sitios...")

    # Todos pueden cambiar de sitio
    while True:
        resultado = nombres.copy()
        random.shuffle(resultado)

        # Nadie puede quedarse en su sitio anterior
        if all(resultado[i] != nombres[i] for i in range(5)):
            break

    os.system("cls" if os.name == "nt" else "clear")

    print("\n========== NUEVOS SITIOS ==========")
    mostrar_fila(resultado)

    nombres = resultado

    respuesta = input("¿Volver a sortear? (s/n): ").lower()

    if respuesta != "s":
        print("\n¡Sorteo terminado!")
        break


input("\nPulsa ENTER para salir...")