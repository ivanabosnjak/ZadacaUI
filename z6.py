# 6. Postaviti parametre kružnice (r i koordinate središta (a, i b). Zatim je potrebno učitavati 
# 10 točaka koordinatnog sustava (realni brojevi). 
# Za učitane točke provjeriti nalaze li se na kružnici. (25 bodova) 
# Nakon što se učita točka (0, 0), ispisati koliki je omjer pogodaka kružnice ((broj 
# točaka na kružnici)/(ukupni broj točaka)) u postotku (25 bodova) 
# Formula kružnice : (x-a)2+(y-b)2=r2
r = 2
a = 4
b = 3
print(f"Parametri kruznice a:{a} , b: {b}, r:{r} ")
i=0
tocke = []
while i<10:
    print(f"Unesi {i+1}. tocku:")
    x = int(input( "x:"))
    y = int(input( "y:"))
    tocke.append((x,y))
    i+=1

pripadajuce=[]
for t in tocke:
    if (t[0]-a)**2 + (t[1]-b)**2 == r**2:
        pripadajuce.append(t)
if len(pripadajuce) != 0:
    print("Tocke pripadajuce kruznici:", pripadajuce)
else:
    print("Nema tocki koje pripadaju kruznici")

def omjer(tocke, pripadajuce):
    o=len(pripadajuce)/len(tocke)*100
    print(f"Omjer pogodaka kružnice: {o}%")

for t in tocke:
    if (t[0] == 0 and t[1] == 0):
        omjer(tocke, pripadajuce)
    

