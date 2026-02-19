# Coleccion de pares clave calor (Ordenando a partir de Python 3.7)

auto = {
  "Marca": "Renault",
  "Modelo": "Clio",
  "Año": 2025
}

print(auto)
print(auto["Marca"])
print(auto.get("Marca"))

print(auto.keys())
print(auto.values())

if "Marca" in auto:
  print("Marca es una de las propiedades de este diccionario")

auto["Año"] = 2020
print(auto)

auto["Color"] = "verde"
print(auto)

auto.update({"Año": 2022, "puertas": 4})
print(auto)

# auto.pop("puertas")
# print(auto)

# auto.popitem()
# print(auto)

# auto.clear()
# print(auto)

for k in auto: #keys
  print(k)

print("-----")

for v in auto.values(): # values
  print(v)

print("--------")

for k, v in auto.items(): # keys and values
  print(k,v)

# Diccionario anidados

familia = {
  "hijo1" : {
    "nombre": "Luis",
    "edad": "12"
  },
  "hijo2" : {
    "nombre": "Pedro",
    "edad": "14"
  },
  "hijo3" : {
    "nombre": "Maria",
    "edad": "9"
  }
}

print(familia["hijo1"]["nombre"])