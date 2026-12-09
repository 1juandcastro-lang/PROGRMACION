""""DESGLOSE DE UNA CATIDAD DE SEGUNDOS."""

MINUTO = 60
HORA = 3600
DIA = 86_400

segundo_total = 200_000

hora_total =  segundo_total // HORA
minuto = (segundo_total % HORA) // MINUTO
segundo =segundo_total % MINUTO
dia = segundo_total // DIA


print(dia,"d",hora_total, "h", minuto, "min" ,segundo,"s")

#59
#0 d 0 h 0 min 59 s
#3600
#0 d 1 h 0 min 0 s
#86_399
#0 d 23 h 59 min 59 s
#200_000
#2 d 55 h 33 min 20 s