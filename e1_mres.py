# E1 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

import random
lista_numeros = []
#Primer recorrido para la lista
for indice in range(1,11):
    lista_numeros.append(random.randint(1, 10))
    ##Segundo recorrido para mostrar el resultadp
    for numero in lista_numeros:
        print(  numero," ",numero **2, " ",numero ** 3)