## E5 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)


import random
lista = []
for indice in range(1,11):
      lista.append(random.randint(1,10))
# Ordeno la lista
lista.sort()

# Recorro el vector ordenado
for numero in lista:
      print(numero," ",end="")
