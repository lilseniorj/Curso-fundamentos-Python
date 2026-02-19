# # Listas

# # Indices:   0,         1,         2,       3

# frutas = ["manzana", "banana", "naranja", "pera"]
# print(frutas)
# print(type(frutas))

# frutas[1] = "kiwi"

# print(frutas[1]) #manzana
# print(frutas)

# lista = ["Jesus Vargas", 10, True]
# print(lista)
# print(type(lista))


# print(len(lista))
# print(len(frutas))

# print(frutas[1:])

# if "manzana" in frutas:
#     print("La mazana esta dentro de las frutas")

vehiculos = ["Auto", "Moto", "Bicicleta"]

# Metodo
# Append (agregar un elemento al final de la lista)
vehiculos.append("Avion")
print(vehiculos)

# Insert
vehiculos.insert(1, "Jestky")
print(vehiculos)

# Remove
vehiculos.remove("Auto")
print(vehiculos)

# Pop
vehiculos.pop(1)
print(vehiculos)

# Sort
vehiculos.sort()
print(vehiculos)

# Reverse
vehiculos.reverse()
print(vehiculos)

# Unir listas
coleccion1 = [1,2,3]
coleccion2 = [4,5,6]

coleccion3 = coleccion1 + coleccion2
print(coleccion3)

coleccion1.extend(coleccion2)
print(coleccion1)