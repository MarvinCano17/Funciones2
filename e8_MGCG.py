#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.MAGENTA + Titulo + Style.RESET_ALL)

print(Fore.GREEN)
print("EJERCICIO 8")
# Lista que almacenará los productos del inventario
inventario = []

# Mensaje de bienvenida
print("Bienvenido al Sistema de Gestion de Ferreteria\n")

# Bucle principal del sistema
while True:
    # Mostrar el menú de opciones
    print("✳ Seleccione una opción:")
    print("☑ 1. Agregar producto")
    print("☑ 2. Eliminar producto")
    print("☑ 3. Mostrar inventario")
    print("☑ 4. Salir")

    # Capturar opción del usuario
    opcion = input(Fore.YELLOW + "🔢 Ingrese el numero de la opcion deseada: ")

    # Opción 1: Agregar producto
    if opcion == "1":
        producto = input(Fore.YELLOW + "🆕 Ingrese el nombre del producto a agregar: "). strip()
        inventario.append(producto)
        print(Fore.YELLOW + f"🆕 Producto '{producto}' agregado al inventario. \n")

    # Opción 2: Eliminar producto
    elif opcion == "2":
        producto = input(Fore.YELLOW + "❌ Ingrese el nombre del producto a eliminar: "). strip()
        if producto in inventario:
            inventario.remove(producto)
            print(Fore.YELLOW + f"❌ El prodcuto '{producto}' eliminado del inventario.\n")
        else:
            print(f"❌ El prodcuto '{producto}' no se encuentra en el inventario.\n")

    # Opción 3: Mostrar inventario actual
    elif opcion == "3":
        if len(inventario) == 0:
            print("👁 El inventario está vacio. \n")
        else:
            print("\n Inventario actual:")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}. {producto}")
                print()

    # Opción 4: Salir del sistema
    elif opcion == "4":
        print(Fore.YELLOW + "🔚 Gracias por usar el sistema de ferreteria. ¡Hasta pronto!")
        break

    # Opcion invalida
    else:
        print(Fore.YELLOW + "⁉ Opcion invalida. Ingrese un numero del 1 al 4. \n")