#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.YELLOW + Titulo + Style.RESET_ALL)

print(Fore.BLUE)
print("EJERCICIO 6")
# Lista vacía que representa el menú del restaurante
menu = []

#Mostrar mensaje de bienvenida
print("♨ Bienvenido al Sistema de Menu de Restaurante\n")

# Iniciamos un bucle infinito que solo se romperá cuando el usuario elija salir
while True:
# Mostramos las opciones del menú principal
    print("🔆 \nSeleccione una opción:")
    print("➕ 1. Agregar un plato")
    print("❌ 2. Eliminar un plato")
    print("🟰 3. Mostrar el menú actual")
    print("⏩ 4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("🔢 Ingrese el numero de la opcion deseada: ")

    # Opción 1: Agregar un plato
    if opcion == "1":
        nuevo_plato = input("🆕Ingrese el nombre del plato a agregar: "). strip()
        menu. append(nuevo_plato)
        print(Fore.MAGENTA + f"Plato '{nuevo_plato}' agregado correctamente al menu.")

    #Opcion 2: Eliminar un plato
    elif opcion == "2":
        eliminar_plato = input("❌ Ingrese el nombre del plato a eliminar: ") . strip()
        if eliminar_plato in menu:
            menu.remove (eliminar_plato)
            print(Fore.MAGENTA + f"❌ Plato '{eliminar_plato}' eliminado del menú.")
        else:
            print(Fore.MAGENTA + f"❌ A El plato '{eliminar_plato}' no se encuentra en el menu. ")

    # Opción 3: Mostrar el menú actual
    elif opcion == "3":
        if len(menu) == 0:
            print(Fore.MAGENTA + "🟰 El menú esta vacio. No hay platos registrados.")
        else:
            print("🟰 \n Menú del Restaurante:")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")

    # Opción 4: Salir del programa
    elif opcion == "4":
        print(Fore.MAGENTA + "❇ Gracias por usar el sistema. ¡Hasta pronto!")
        break # Rompemos el bucle while para salir del programa

    # Si el usuario escribe una opción inválida
    else:
        print(Fore.MAGENTA + "⁉ Opcion invalida. Por favor ingrese un numero del 1 al 4.")    