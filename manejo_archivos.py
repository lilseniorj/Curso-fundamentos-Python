# open(nombre, modo)

# R (read) lectura
# W (write) escritura
# A (append) agregar al final del archivo
# X (create) crea un nuevo archivo, si el archivo ya existe, lanza un error

try:
  with open("archivo.txt", "r") as f:
    print(f.readline())
    print(f.readline())
except FileNotFoundError:
  open("archivo.txt", "x")
  print("El archivo no existe")

try:
  with open("archivo.txt", "a") as f:
    f.write("\n")
    f.write("Adiós mundo desde el with")
  with open("archivo.txt", "r") as f:
    print(f.read())
except FileNotFoundError:
  print("El archivo no existe")