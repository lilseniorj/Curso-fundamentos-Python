# Conjutos (SET): coleccion no ordenada de elementos unicos (nose puede acceder por indice)

frutas = {"manzana", "bannana", "Mandarina", "Kiwi"}
print(frutas)
print(type(frutas))
print(len(frutas))

print("manzana" in frutas)
print("Pera" not in frutas)

# Agregar elementos
# add
frutas.add("Pera")
print(frutas)

# Update
frutasTropicales = {"Piña", "Sandia"}
frutas.update(frutasTropicales) # agregar listas, tuplas y conjuntos
print(frutas)

# Eliminarlos
# Remove
frutas.remove("Sandia")
print(frutas)
# Discard
frutas.discard("Piña")
print(frutas)

# Pop eliminacion aleatorio
frutas.pop()
print(frutas)

# Clear
frutas.clear()
print(frutas)

# conjuntos = {"Python", 156, True}
# print(conjuntos)
# print(type(conjuntos))

# for item in conjuntos:
#   print(item)

print("--------------")

a = {"a", "b", "c"}
b = {"u", "d", "c"}

c = a.union(b)
print(c)

i = a.intersection(b)
print(i)

d = a.difference(b)
print(d)
