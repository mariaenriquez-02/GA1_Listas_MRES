## E2 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

lista1 = []
lista2 = []
#Recorro la lista y leo cada elemento por teclado
for indice in range(1,6):
    lista1.append(input("Dame la cadena %d: " % indice))

    #Copio la lista1 en la lista2 en orden
    lista2 = lista1[::-1]

    #Recorremos el vector2 pára mostrarlo
    for cadena in lista2:
        print(cadena)

