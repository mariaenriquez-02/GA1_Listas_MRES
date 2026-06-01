## E9 MRES
#Ejercicios de Listas

import pyfiglet
titulo = pyfiglet.figlet_format("Maria R")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

temperaturas = []
for indice in range(1,6):
       temperaturas.append(int(input("Día %d. Temperatura máxima:" % indice)))
       temperaturas. append(int(input("Día d. Temperatura mínima:" % indice)))
       temperaturas.append(temperaturas)

# Mostrar temperatura media
print("Temperaturas medias")
print("===========")

indice = 1
for temperatura in temperaturas:
       print("Día %d. Temperatura media: %f:" % (indice, sum(temperatura)/len(temperatura)))
       indice += 1

# Calcular temperatura mínima más pequeña
# Supongo que es la primera
temp_min = temperaturas[0][1];
for temperatura in temperaturas:
      if temperatura[1] < temp_min:
          temp_min = temperatura[1]

# Mostrar los días con menos temperatura
print("Dias con menos temperatura")
print(" =========0")
indice = 1
for temperatura in temperaturas:
      if temperatura[1] == temp_min:
           print("Día %d" % indice)
indice +=1

# Días con temperatura máxima
existe_temperatura = False
print("Dias con temperatura maxima")
temp_max = int(input("Introduce una temperatura:"))
indice = 1
for temperatura in temperaturas:
      if temperatura[0] == temp_max:
          print("Día %d" % indice)
          existe_temperatura = True
      indice +=1
if not existe_temperatura:
    print("No hay ningun dia con dicha temperatura.")