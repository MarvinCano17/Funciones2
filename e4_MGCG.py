#Funciones en Python
#Marvin Cano
import pyfiglet
from rich.console import Console

Titulo = pyfiglet.figlet_format("Marvin")
#print(Titulo)

from colorama import init, Fore, Back, Style
init()
print(Fore.BLACK + Titulo + Style.RESET_ALL)

print(Fore.WHITE)
print("EJERCICIO 4")
# Función que genera un correo institucional con formato nombre.apellido@dominio
def generar_correo(nombre, apellido, dominio) :
    # Convierte todo a minúsculas y construye el correo
    correo = nombre. lower() + "." + apellido. lower() + "@" + dominio. lower()
    return correo # Devuelve el correo final

# Solicitamos datos al usuario
nombre = input("😀 Ingrese su nombre: ")
apellido = input("😁 Ingrese su apellido: ")
dominio = input("🏢 Ingrese el dominio de la empresa (ej: empresa.com) : ")

#Generamos el correo usando la funcion
correo_final = generar_correo(nombre, apellido, dominio)

# Mostramos el correo resultante
print(Fore.YELLOW + "🏢 Su correo institucional es:", correo_final)