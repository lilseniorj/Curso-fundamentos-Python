x = 5
y = 3
z = 10

if x > y or x > z:
  print("X es mayor que Y y x es menor que z")

elif x == y:
  print("X es igual a Y")
else:
  print("Ninguna de las condiciones anteriores se cumple")


a = "Python"
b = "Javascript"
c = "Python"

if a == c:
  if a == b:
    print("A es igual a C pero es distinto a B")
  else:
    print("Estoy saliendo por el else del if interno")
elif a == c:
  print("A no es igual a C")


e = 10
f = 10

if e == f:
  pass # para ignorar el bloque de código