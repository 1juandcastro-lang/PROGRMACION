"""TIPOS DE DATOS LISTA A."""

print (type(17)) #tipo int
print (type(-3.0))#tipo float
print (type("17")) #tipo str
print (type('False'))#tipo str
print (type (False)) #tipo bool
print (type (None)) #tipo NoneType
print (type(1e3)) #tipo float
print (type(""))#tipo str
print (type(0)) #tipo int
print (type (2_500)) #tipo int

"""RECONOCIMIEBTO DE EXPRESIONES"""

print(type(7 + 2))#9
print(type(7 + 2.0))#9.0
print(type(8 / 2))#4
print(type("7" + "2"))#72
print(type(3 * 1.5))#4.5
print(type(True + 1))#2
print(type("7" + 2))#el error es concatenacion del str con int no es compatible tiene que ser int