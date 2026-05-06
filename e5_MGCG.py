#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.WHITE + Titulo + Style.RESET_ALL)

print(Fore.YELLOW)
print("EJERCICIO 5")
#Funcion para mostrar una lista de tareas asignadas
def mostrar_tareas(t1, t2, t3, t4):
    # Une cada tarea en formato de lista
    resumen = "Tareas asignadas: \n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen # Devuelve el resumen completo

# Solicitamos al usuario cuatro tareas
tarea1 = input("1️⃣ Ingrese tarea 1: ")
tarea2 = input("2️⃣ Ingrese tarea 2:")
tarea3 = input("3️⃣ Ingrese tarea 3: ")
tarea4 = input("4️⃣ Ingrese tarea 4: ")

# Obtenemos el resumen usando la función
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# Mostramos las tareas
print(Fore.BLUE + "🔴 Resumen de tareas: \n" + resultado)