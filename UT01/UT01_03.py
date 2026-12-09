minima = 12
maxima = 27
media = (minima + maxima) / 2
amplitud = maxima - minima
maxima = maxima + 3
amplitud = maxima - minima
print("Media:", media, "Amplitud:", amplitud)

# 2) TABLA DE TRAZA
# paso   minima   maxima   media  amplitud    salida
#   1     12        -        -        -          -
#   2     12        27       -        -          -
#   3     12        27     19,5       -          -
#   4     12        27     19,5      15          -
#   5     12        30     19,5      15          -
#   6     12        30     19,5      18          -
#   7     12        30     19,5      18        Media: 19.5 Amplitud: 18

# 3) Predicción correcta.
# 4) Tabla definitiva igual que tabla de traza.
#Media no cambia al modificar maxima en la línea 5 porque está calculada con los valores anteriores de maxima y minima.
