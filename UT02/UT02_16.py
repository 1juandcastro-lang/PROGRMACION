"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15  # porcentaje

horas = int(input("Horas trabajadas: "))

if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra

assert ordinarias + extra == horas, \
    "Error: las horas ordinarias más las extra no coinciden con las trabajadas."

assert ordinarias <= HORAS_ORDINARIAS, \
    "Error: las horas ordinarias superan la jornada máxima."

bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

assert neto <= bruto, \
    "Error: el salario neto no puede ser mayor que el bruto."

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))