"""conversiones de la parte A."""

print(int("15") + 5)      #  20
print(int(7.8))           #7
print(int(-7.8))          #-7
print(float("2.50"))      #2.0
print(str(3) * 3)         #value_error
print(round(4.5))         #2
print(round(5.5))         #6
print(round(3.14159, 3))  #3.142
print(True + True + 0.5)  #2.5
print(bool("0"))          #true
print(int(7.0))           #error
print(float(1.5))        #value_error por la coma

"""Temperatura parte B."""

grados_c = input("temperatura en C ")
float(grados_c.replace(",", "."))
FAHRENHEIT = grados_c * 9 // 5 + 32

print("la temperatura en fahrenheit ", FAHRENHEIT)


