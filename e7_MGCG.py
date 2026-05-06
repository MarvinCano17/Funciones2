#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.BLUE + Titulo + Style.RESET_ALL)

print(Fore.MAGENTA)
print("EJERCICIO 7")
# Lista que almacena los libros del catálogo
catalogo = []

# Muestra un mensaje de bienvenida
print("🏫 Bienvenido al Sistema de Gestion de Biblioteca\n")

# Bucle principal del sistema
while True:
    # Muestra el menú de opciones
    print("Seleccione una opción:")
    print("✖ 1. Agregar un libro")
    print("✖ 2. Eliminar un libro")
    print("✖ 3. Mostrar catálogo de libros")
    print("✖ 4. Salir")

    # Solicita la opción del usuario
    opcion = input("🔢 Ingrese el numero de la opción deseada: ")

    # Opción 1: Agregar libro
    if opcion == "1":
        libro = input("🆕 Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"🆕 Libro '{libro}' agregado al catalogo. \n")
    
    # Opción 2: Eliminar libro
    elif opcion == "2":
        libro = input("❌ Ingrese el nombre del libro a eliminar: "). strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"❌ Libro '{libro}' eliminado del catalogo. \n")
        else:
            print(f"❌ A El libro '{libro}' no se encuentra en el catalogo. \n")

    # Opcion 3: Mostrar catalogo
    elif opcion == "3":
        if len(catalogo) == 0:
            print("🟰 El catalogo esta vacio. No hay libros registrados. \n")
        else:
            print("\n Catalogo de Libros:")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")
            print() # Salto de linea adicional

    # Opción 4: Salir
    elif opcion == "4":
        print("⛔ Gracias por usar el sistema de biblioteca. ¡Hasta pronto!")
        break
   
    # Opción inválida
    else:
        print("❓ Opcion invalida. Ingrese un numero del 1 al 4. \n")