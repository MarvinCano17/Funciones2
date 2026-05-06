#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + Titulo + Style.RESET_ALL)

print(Fore.RED)
print("EJERCICIO 1")
#Funcion para calcular horas totales trabajadas
def calcular_horas_totales(lunes, martes, miercoles, jueves, viernes):
    # Suma las horas de cada dia y guarda en la variable total
    total = lunes + martes + miercoles + jueves + viernes
    return total # Devuelve la suma

# Solicitamos horas trabajadas por cada día de lunes a viernes
Lunes = float(input("🤬Ingrese las horas trabajadas el lunes: "))
martes = float(input("😡Ingrese las horas trabajadas el martes: "))
miercoles = float(input("😠Ingrese las horas trabajadas el miercoles: "))
jueves = float(input("😐Ingrese las horas trabajadas el jueves: "))
viernes = float(input("🥳Ingrese las horas trabajadas el viernes: "))

# Llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(Lunes, martes, miercoles, jueves, viernes)

# Mostramos el total de horas al usuario
print(Fore.GREEN + "☠ Total de horas trabajadas en la semana:", total_semana)