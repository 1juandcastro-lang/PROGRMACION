"""viaje de fin de curso."""
from idlelib import replace

IVA = 0.10
SEGURO = 6.5
PLAZAS_AUTOBUS = 55

#pedidos al usuario
destino = str(input("cual es el destino: "))
numero_alumnos = int(input("cual es el numero de alumnos: "))
numero_profesor = int(input("cual es el numero de profesor: "))
precio_autobus = float(input("cual es el precio de autobus: "))
precio_persona_por_noche = float(input("cual es el precio de persona por noche: "))
numero_noches = int(input("cual es el numero de noches: "))


viajeros = numero_alumnos + numero_profesor
plazas_libres = PLAZAS_AUTOBUS - viajeros
coste_hotel = precio_persona_por_noche * viajeros * numero_noches
coste_autobus = precio_autobus
base_coste = coste_hotel + coste_autobus
iva = base_coste * IVA
seguro_viaje = SEGURO * numero_alumnos
total = base_coste + seguro_viaje + iva
total_alumno = total / numero_alumnos
cabe_en_el_bus = viajeros <= PLAZAS_AUTOBUS

print(f"{' Viaje a ' do+ destino :=^30}")
print(f"\nViajeros: {viajeros}")
print(f"Plazas libres: {plazas_libres}")
print(f"\nHotel: {coste_hotel:>_.2f} €".replace(".",",").replace("_","."))
print(f"Autobus: {coste_autobus:>_.2f} €".replace(".",",").replace("_","."))
print(f"IVA: {iva:>_.2f} €".replace(".",",").replace("_","."))
print(f"Seguro: {seguro_viaje:>_.2f} €".replace(".",",").replace("_","."))
print(f"\nTotal: {total:>_.2f} €".replace(".",",").replace("_","."))
print(f"Por alumno: {total_alumno:>_.2f} €".replace(".",",").replace("_","."))
print(f"\n¿Cabe en autobus?: {cabe_en_el_bus}".replace(".",",").replace("_","."))

