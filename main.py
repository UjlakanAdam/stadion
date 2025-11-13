from Stadion import Stadion

stadion_lista=[]
def fajlbeolvasas():
    f=open("stadionok.txt","r",)
    f.readline()
    stadionok=f.readlines()
    f.close()

    i=0
    while i<len(stadionok):
        sor=stadionok[i].strip().split(";")      
        stadion=Stadion(sor[0], sor[1], int(sor[2]), sor[3], sor[4])
        stadion_lista.append(stadion)
        i+=1
        print(stadion)

def newyorkdb():
    db=0
    i=0
    while i<len(stadion_lista):
        if stadion_lista[i].varos=="New York":
            db+=1
        i+=1
    return db

def csapatszam():
    ossz=0
    i=0
    while i<len(stadion_lista):
        ossz+=stadion_lista[i].csapszam
        i+=1
    return ossz

fajlbeolvasas()
print(f'\nElső feladat:\nEnnyi stadion van New York-ban: {newyorkdb()}')
print(f'Ennyi a csapatszámok összege: {csapatszam()}')






