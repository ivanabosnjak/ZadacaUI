# 4. Kreirati listu prirodnih brojeva od 50 elemenata (koristiti random funkciju). Za danu
# listu prirodnih brojeva stvori rječnik u kojemu će se nalaziti frekvencija pojavljivanja
# određene brojčane znamenke u svim brojevima iz liste
# Npr. za [423, 54, 45] broj 4 se pojavljuje 3 puta, 2 - 1 put, 3 -1 put, itd
# Napomena: ključevi rječnika neka budu brojevi, a ne stringovi. 
import random

lista = []
i=0
while i < 50:
    lista.append(random.randrange(0,1000))
    i+=1
print ("Lista brojeva: ",lista)

rjecnik = {}
z = 0

while z <= 9:
    rjecnik[z] = 0
    for br in lista:
        if str(z) in str(br):
            rjecnik[z] += 1 
    z+=1

print("Rjecnik: ",rjecnik) 
print("Tip kljuca: ",type(z))