## E3 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

notas = []
for indice in range(1,6):
    while True:
        nota = int(input("Introduce la nota %d: " % indice))
        if nota>=0 and nota<=100: break
        notas.append(nota)

        #Mostrar los resultados
        print("Notas: ",end="")
        for nota in notas:
            print(nota,"  ", end= " ")
print()
print("Nota media:  ",sum(notas)/len(notas))
print("Nota max:  ", max(notas))
print("Nota min:  ", min(notas))