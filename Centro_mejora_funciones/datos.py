# datos.py
from colorama import Fore
import time

def pedir_datos():
    while True:
        nombre = input("Pon tu nombre y apellidos: ")
        if nombre.replace(" ","").isalpha() and "   " not in nombre:
            print("Nombre guardado")
            break
        else:
            print(Fore.RED + "Ingresa un nombre valido.")

    time.sleep(1)

    while True:
        edad_input = input("¿Cual es tu edad?: ")
        if edad_input.isdigit():
            edad = int(edad_input)
            if 0 < edad <= 100:
                break
            else:
                print(Fore.RED + "La edad tiene que ser un numero valido.")
        else:
            print(Fore.RED +"Error: Ingresa un numero valido.")

    return nombre, edad