# Función: es un bloque de código que solo se ejecuta cuando la llamamos. Permite organizar y modular el código (Reutilización)

def saludar(nombre, nacionalidad="Colombia"): #Argumentos
  print("Hola", nombre,"de", nacionalidad)

saludar("Pedro", "España") # Parametros
saludar("Maria")
saludar("Ana")

def sumar(a,b):
  return a + b

resultado = sumar(2,3)
print(resultado)

def function():
  pass