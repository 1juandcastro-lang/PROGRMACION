"""porcentaje de aprobados por grupo."""

grupo_1 = "DAW A"
matriculados_dawA = 30
aprobados_dawA = 24
porcentaje_dawA = aprobados_dawA / matriculados_dawA * 100

grupo_2 = "DAW B"
matriculados_dawB = 28
aprobados_dawB = 19
porcentaje_dawB = aprobados_dawB / matriculados_dawB * 100

grupo_3 = "ASIR"
matriculados_asir= 31
aprobados_asir = 27
porcentaje_asir = aprobados_asir/ matriculados_asir * 100

total_matriculados = 89
total_probados = 70
porcentaje_total= total_probados / total_matriculados * 100

print(f"{'Grupo':<12}{'Matriculas':>15}{'Aprobados':>12}{'Porcentaje':>13}")
print(f"-" * 52)
print(f"{'1_º':<4}{grupo_1:<12}{matriculados_dawA:>10}{aprobados_dawA:>10}{porcentaje_dawA:>14} %".replace(".",",").replace( "_", "."))
print(f"{'1_º':<4}{grupo_2:<12}{matriculados_dawB:>10}{aprobados_dawB:>10}{porcentaje_dawB:>14.1f} %".replace(".",",").replace( "_", "."))
print(f"{'1_º':<4}{grupo_3:<12}{matriculados_asir:>10}{aprobados_asir:>10}{porcentaje_asir:>14.1f} %".replace(".",",").replace( "_", "."))
print(f"-" * 52)
print(f"{'Total':<12}{total_matriculados:>14}{total_probados:>10}{porcentaje_total:>14.1f} %".replace(".",","))