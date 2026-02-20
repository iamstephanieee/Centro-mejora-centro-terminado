import time
import sys
from colorama import init, Fore, Back, Style

#Este es el menu principal
def menu_principal():
    init(autoreset=True)

    print(Fore.BLUE + "             --Control de Promoción del CIFP Luuis Suñer Sanchis --")
    time.sleep(2)
    print(Fore.MAGENTA + " -------------------------------------------------------------------------------")
    print(Fore.MAGENTA + "|--------------------------Entrando en el sistema-------------------------------|")
    print(Fore.MAGENTA + "|-------------------------------------------------------------------------------|")
    print(Fore.MAGENTA + "|" + Fore.CYAN + "███████████████████████████████████100%████████████████████████████████████████" + Fore.MAGENTA + "|")
    print(Fore.MAGENTA + "|-------------------------------------------------------------------------------|")
    time.sleep(2)