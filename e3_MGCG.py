#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + Titulo + Style.RESET_ALL)

print(Fore.BLACK)
print("EJERCICIO 3")
#Funcion que el calcula el paago total multiplicando horas x tarifa
def calcular_pago(horas, tarifa) :
    total = horas * tarifa # Realiza el calculo
    return total # Devuelve el pago calculado

# Solicitamos cantidad de horas trabajadas
horas = float(input ("🕑 Ingrese cantidad de horas trabajadas: "))

# Solicitamos tarifa por hora
tarifa = float(input("⏰ Ingrese tarifa por hora: "))

# Llamamos a la función para obtener el pago total
pago = calcular_pago(horas, tarifa)

# Mostramos el pago total al usuario
print(Fore.WHITE + "🤑 El pago total es: Q", pago)