# Lambda es una función anónima, es decir, no tiene un nombre. Se utiliza para crear funciones pequeñas y de una sola línea de código.

# Sintaxis: lambda argumentos: expresión

x = lambda a, b : a + b

print(x(5, 8)) # 13

def mifuncion(n):
  return lambda a : a * n

duplicador = mifuncion(2)
triplicador = mifuncion(3)

print(duplicador(5)) # 10
print(triplicador(5)) # 15