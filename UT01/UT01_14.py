"""Factura alineada en formato europeo."""
#declaracion de variables
concepto_portatil = "Portatil"
unidad_portatil = 1
precio_portatil = 849.00

concepto_raton = "Raton"
unidad_raton = 2
precio_raton = 19.95
importe_raton = precio_raton * unidad_raton

concepto_monitor = "Monitor"
unidad_monitor = 2
precio_monitor = 189.90
importe_monitor= precio_monitor * unidad_monitor

IVA = 21

base_imponible = precio_portatil+ importe_raton + importe_monitor
IVA = IVA * base_imponible/ 100
total = base_imponible + IVA

europeo = f"{precio_portatil:>12.2f}".replace(".", ",")

#salidas de pantalla
print(f"{'Concepto':<12}{'Uds.':>8}{'Precio':>13}{'Importe':>14}")

print(f"-" * 47)

print(f"{concepto_portatil:<12}{unidad_portatil:>8}{precio_portatil:>11.2f} €{precio_portatil:>12.2f} € ".replace(".",","))
print(f"{concepto_raton:<12}{unidad_raton:>8}{precio_raton:>11} €{importe_raton:>12.2f} €".replace(".",","))
print(f"{concepto_monitor:<12}{unidad_monitor:>8}{precio_monitor:11.2f} €{importe_monitor:>12.2f} €".replace(".",","))

print(f"-" * 47)

print(f"{'base imponible':<12}{base_imponible:>31_.2f} €".replace(".",",").replace("_","."))
print(f"{'IVA (21) %':<12}{IVA:>33.2f} €".replace(".",","))
print(f"{'Total':<12}{total:>33_.2f} €".replace(".",",").replace("_","."))


