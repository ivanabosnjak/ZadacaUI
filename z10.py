# 10. Za danu listu stringova vrati broj stringova iz liste kojima je duljina >=3 i koji imaju barem 
# dvije znamenke jednake prvoj znamenci. 
# Npr. za listu ['abc', 'aba', 'cc', 'ijki'] će vratiti 2 

lista = ['abc', 'aba', 'cc', 'ijki']

def funkcija(lista):
    br_odgovarajucih = 0
    for string in lista:
        if len(string) >= 3:
            brojac = 0
            for c in string:
                if c == string[0]:
                    brojac += 1
            if brojac >= 2:
                br_odgovarajucih += 1
    return br_odgovarajucih

print("Lista stringova: ", lista)    
print("Broj odgovarajucih stringova: ",funkcija(lista))