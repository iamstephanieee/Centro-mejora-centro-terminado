# notas.py
from colorama import Fore
import time

def obtener_notas():

    while True:
        try:
            n1 = float(input("Dime la nota 1: ").replace(",","."))
            if 0 <= n1 <= 10:
                print(Fore.GREEN + "Nota guardada ✓")
                break
            else:
                print(Fore.RED + "La nota no es valida")
        except:
            print(Fore.RED + "Introduce un número válido")

    while True:
        try:
            n2 = float(input("Dime la nota 2: ").replace(",","."))
            if 0 <= n2 <= 10:
                print(Fore.GREEN + "Nota guardada ✓")
                break
            else:
                print(Fore.RED + "La nota no es valida")
        except:
            print(Fore.RED + "Introduce un número válido")

    while True:
        try:
            n3 = float(input("Dime la nota 3: ").replace(",","."))
            if 0 <= n3 <= 10:
                print(Fore.GREEN + "Nota guardada ✓")
                break
            else:
                print(Fore.RED + "La nota no es valida")
        except:
            print(Fore.RED + "Introduce un número válido")

    while True:
        try:
            asistencia = float(input("Dime el porcentaje de asistencia: "))
            break
        except:
            print("Introduce un número válido")

    media = (n1 + n2 + n3) / 3
    promociona = media >= 5 and asistencia >= 85

    return n1, n2, n3, media, asistencia, promociona