codigo = "L7X42B"
suma = 0
validar =   True
for c in codigo:
    if c.isdigit():
        suma += int(c)

    elif c == "X":
        validar = false
    print(c, end="")
print(" ->", suma)