from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import mostrar_historial

def main():
  while True:

    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
      pedir_cafe()

    elif opcion == "2":
      mostrar_historial()

    elif opcion == "3":
      print("\n ¡Gracias por usar la máquina de café! ¡Hasta luego!")
      break
    else:
      print("Opción no valida, por favor indique una de las opciones sugeridas")

if __name__ == "__main__":
  main()
