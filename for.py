palabra = "Pyhton"

for letra in palabra:
    print(letra)

adjetivos = ["rojo", "grande", "brillante"]
frutas = ["manzana", "banana", "naranja"]

for adjetivo in adjetivos:
    for fruta in frutas:
        print(f"{adjetivo} {fruta}")

# for fruta in frutas:
#     if fruta == "banana":
#         continue  # Salta el resto del código en esta iteración y pasa a la siguiente
#     print(fruta)
# else:
#     print("Ya hemos terminado el blucle for.")


print("---------------------")

# range
# comiensa desde 0 y termina en el numero que asignemos, pero no lo incluye
for i in range(10):
    print(i)

for i in range(0,11,2):
    print(i)

for i in range(10):
    pass  # No hace nada, se utiliza como un marcador de posición para código que se implementará más adelante