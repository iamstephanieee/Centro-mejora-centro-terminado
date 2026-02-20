from colorama import Fore
import time

def resumen_final(nombre, edad, media, asistencia, promociona):

    print("Imprimiendo resumen...")
    time.sleep(1)

    if promociona:
        promo_text = Fore.GREEN + "Sí"
    else:
        promo_text = Fore.RED + "No"

    print("Nombre:", nombre)
    print("Edad:", edad)
    print("Media:", media)
    print("Asistencia:", asistencia)
    print("¿Promociona?:", promo_text)