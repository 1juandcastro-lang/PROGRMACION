"""Evaluacion de expresiones y año bisiesto parte A."""

print(5 + 3 * 2 ** 2) #17
print((5 + 3) * 2 ** 2) #32
print(17 // 5 * 5 + 17 % 5) #17
print(-9 // 4  -9 % 4) #-4
print(not 3 > 2 or 1 == 1.0) #True
print(4 > 2 > 1) #True
print("casa" < "Casa") #False
print( 3 > 2 and "a" in "hola" or 1 / 0 > 0) #True
print(2 ** -1) #0.5

"""PARTE B."""

anio = 2026

es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0

print(anio, es_bisiesto)