# Operadores de comparacion

x = 5
y = 3
z = 5

print(x == y) # Si es igual False
print(x != y) # Si es diferente True
print(x > y) # Si es mayor True
print(x < y) # Si es menor False
print(x >= z) # Si es igual True
print(x <= z) # Si es igual True


# Operadores logicos
#      True    False
print(x > y and y > z) # AND: Si ambas condiciones son verdaderas, el resultado es verdadero. En este caso, False
print(x > y or y > z) # Or: Si al menos una de las condiciones es verdadera, el resultado es verdadero. En este caso, True

v = True
f = False

print(not v) # NOT: Invierte el valor de verdad de una expresión. En este caso, False
print(not(f)) # NOT: Invierte el valor de verdad de una expresión. En este caso, True