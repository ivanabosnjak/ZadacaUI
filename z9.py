# 9. Za danu matricu stringova pronađi elemente koji nisu brojcani stringovi i vrati rječnik čiji 
# će ključ biti njihovih pozicija, a vrijednost sam element. Pozicija je predstavljena kao 
# uređeni par (x,y) gdje je x broj reda, a y broj stupca elementa koji nije broj. Napravite 
# vlastitu funkciju. 
# Napomena: prvi redak i prvi stupac imaju poziciju 0. Npr. za matricu 
# 5 4 a 1 
# c 3 12 b 
# 7 9 0 d 
# se dobiva {(0,2): 'a', (1,0): 'c', (1,3): 'b', (2,3): 'd'}

matrica = [[5, 4, 'a', 1], ['c', 3, 12, 'b'], [7, 9, 0, 'd']]

def funkcija(matrica):
    rjecnik = {}
    for i,red in enumerate(matrica):
        for j,znak in enumerate(red):
            if str(znak).isalpha():
                kljuc = (i, j)
                rjecnik[kljuc] = znak
    return rjecnik
print("Matrica: ", matrica)
print("Dobiveni rjecnik: ",funkcija(matrica))