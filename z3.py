# 3. Napisi program i funkciju loto642 koja simulira loto 6/42.
# a. Funkcija izvlaci 6 brojeva te jedan dopunski broj preko generatora slučajnih
# brojeva. Funkcija vraća listu loto brojeva.
# b. Brojeve igrača možete unijeti prilikom inicijalizacije liste (ručno).
# c. Potrebno je odrediti ukupan broj pogodataka pri izvlačenju i ispisati na ekran.
# d. Odrediti sumu pogođenih, minimum i maksimalni pogođeni broj. 

import random

br_igraca = [18, 2, 13, 3, 9, 15, 24]
pogotci = []

def loto642():
    lista_loto = []
    while len(lista_loto) <= 6:
        x = random.randrange(0,43) 
        if x not in lista_loto:
            lista_loto.append(x)
    return lista_loto
    
lista = loto642()
print("Izvuceni brojevi: ", lista)
    
def usporedba(br_igraca, lista, pogotci):
    i = 0
    while i <= 6:
        if br_igraca[i] == lista[i]:
            pogotci.append(lista[i])
        i+=1
    
usporedba(br_igraca, lista, pogotci)
print("Pogotci: ", pogotci)
if pogotci:
    print ("Najmanji pogodjeni broj: ", min(pogotci))
    print ("Najveci pogodjeni broj: ", max(pogotci))
    print("Broj pogodaka: ",len(pogotci))
    print("Zbroj pogodaka: ", sum(pogotci))
else:
    print("Nema pogodaka")
