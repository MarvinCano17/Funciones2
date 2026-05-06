#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.RED + Titulo + Style.RESET_ALL)

print(Fore.GREEN)
print("EJERCICIO 2")
#Fucnion para concatenar tres proyectos en una sola cadena
def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + " | " + p2 + " | " + p3 # Separa con
    return resultado # Devuelve la cadena combinada

#Solicitamos los nombres de tres proyectos

proyecto1 = input ("1️⃣ Nombre del proyecto 1: ")
proyecto2 = input("2️⃣ Nombre del proyecto 2: ")
proyecto3 = input("3️⃣ Nombre del proyecto 3: ")

#Llamamos a la funcion para combinar los nombres
lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

# Mostramos la lista de proyectos en una sola línea
print(Fore.BLACK + "🧳 Proyectos activos:", lista)