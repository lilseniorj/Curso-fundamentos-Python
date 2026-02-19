PEDIDO_ARCHIVOS = "pedidos.txt"


def pedir_cafe():
  print("\n Elije el café que desees: ")
  print("1. Espresso")
  print("2. Americano")
  print("3. Capuccino")
  print("4. Latte")

  opcion = input("Selecciona una opción: ")

  cafes = {
    "1": "Espresso",
    "2": "Americano",
    "3": "Capuccino",
    "4": "Latte"
  }

  if opcion in cafes:
    cafe_seleccionado = cafes[opcion]
    print("\n Has pedido un " + cafe_seleccionado + ". ¡Disfrútalo!")

    with open(PEDIDO_ARCHIVOS, "a", encoding="utf-8") as archivo:
      archivo.write(cafe_seleccionado + "\n")
  else:
    print("Opción no valida, por favor indique una de las opciones sugeridas")