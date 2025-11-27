# 1. Napisi program koji ispisuje cjelobrojne elemente koji se pojavljuju 3 
# ili vise puta unutar liste. Generiraj listu od 100 elemenata u rasponu vrijednosti
#  od 0 do 30. Primjer ulaza: [4, 6, 6, 6, 3, 8, 21, 21,21, 7, ...] Izlaz: 6, 21 

import random
lista = []
i=0
while i<=100:
    lista.append(random.randrange(0,31))
    i+=1
print("Lista brojeva:")
print(lista)

lista_ponavljanja = []

for br in lista:
    ponavljanja = lista.count(lista[br])
    if ponavljanja == 3 and lista[br] not in lista_ponavljanja:
        lista_ponavljanja.append(lista[br])
print("Lista brojeva koji se ponavljaju:")
print(lista_ponavljanja)