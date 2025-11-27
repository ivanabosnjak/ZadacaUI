# 2. Napisati Python funkciju koja filtrira vrijednosti rjecnika na osnovu visine i kao rezultat
# daje novi rjecnik. Argumenti funkcije trebaju biti rjecnik, i visina po kojoj se filtrira.
# (primjer: filtrira sve osobe koje su vece od odredene visine)
# Rjecnik:
# {'Pero Peric': 175, 'Marko Markic': 180, 'Jure Juric': 165, 'Marija Maric': 190} 

rjecnik = {'Pero Peric': 175, 'Marko Markic': 180, 'Jure Juric': 165, 'Marija Maric': 190}
visina = 170
filtrirani_rjecnik = {}
def filtriranje(rjecnik, visina):
    for k,v in rjecnik.items():
        if v > visina:
            filtrirani_rjecnik[k] = v
    return filtrirani_rjecnik
filtriranje(rjecnik,visina)
print(filtrirani_rjecnik)