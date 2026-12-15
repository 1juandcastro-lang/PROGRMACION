"""Cajero automático con excepciones personalizadas."""

class SaldoInsuficienteError(Exception):
    """Se produce cuando se intenta retirar más dinero del disponible."""
    pass


class ImporteNoValidoError(ValueError):
    """Se produce cuando el importe es cero o negativo."""
    pass


saldo = 100.0

while True:
    print("\n" + "=" * 25)
    print("1. Ingresar")
    print("2. Retirar")
    print("3. Consultar saldo")
    print("0. Salir")

    opcion = input("Opción: ")

    try:
        if opcion == "1":
            texto = input("Importe a ingresar: ")
            importe = float(texto.replace(",", "."))

            if importe <= 0:
                raise ImporteNoValidoError(
                    "El importe debe ser mayor que cero."
                )

            saldo += importe

            print(
                f"Ingreso realizado. Saldo: {saldo:.2f} €"
                .replace(".", ",")
            )

        elif opcion == "2":
            texto = input("Importe a retirar: ")
            importe = float(texto.replace(",", "."))

            if importe <= 0:
                raise ImporteNoValidoError(
                    "El importe debe ser mayor que cero."
                )

            if importe > saldo:
                raise SaldoInsuficienteError(
                    "No dispone de saldo suficiente."
                )

            saldo -= importe

            print(
                f"Retirada realizada. Saldo: {saldo:.2f} €"
                .replace(".", ",")
            )

        elif opcion == "3":
            print(
                f"Saldo disponible: {saldo:.2f} €"
                .replace(".", ",")
            )

        elif opcion == "0":
            print("Gracias por utilizar el cajero.")
            break

        else:
            print("Opción no válida.")

    except ValueError:
        print("Debe introducir un importe numérico.")

    except ImporteNoValidoError as error:
        print(error)

    except SaldoInsuficienteError as error:
        print(error)