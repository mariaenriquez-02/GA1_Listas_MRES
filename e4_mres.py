## E4 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

lista = []
numero = int(input("Introduce un numero en la lista:"))
while numero>=0:
      lista. append (numero)
      numero = int(input("Introduce un numero en la lista:"))

for numero in lista:
      print(numero," ",end="")
