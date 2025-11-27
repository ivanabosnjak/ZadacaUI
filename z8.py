# 8. Za danu listu stringova, vrati rječnik čiji će ključevi biti znakovi iz stringova, a vrijednosti 
# lista stringova koji sadrže taj znak po redoslijedu pojavljivanja u originalnom stringu. 
# Napravite vlastitu funkciju, 
# Npr. za listu ['dobar','dan'] će se dobiti rječnik 
# {'d': ['dobar', 'dan'], 'o': ['dobar'],'b':['dobar'],'a':['dobar', 'dan'], 'r': ['dobar'], 'n': ['dan']}

lista = ['dobar','dan']

def funkcija(lista):
    rjecnik = {}
    for string in lista:
        for c in string:
            if c not in rjecnik:
                rjecnik[c] = []
            if string not in rjecnik[c]: 
                rjecnik[c].append(string)
    return rjecnik
print("Lista: ", lista)
print("Dobiveni rjecnik: ", funkcija(lista))