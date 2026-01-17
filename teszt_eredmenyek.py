from osztaly import Teszt

def fajlBeolvasas():
    with open('teszt_adatok.txt','r',encoding='utf-8') as f:
        tesztAdatok = []
        f.readline() #fejléc
        sorok = f.readlines()
        for sor in sorok:
            adat = sor.strip().split(':')
            osztalyAdat = Teszt(adat[0],adat[1],int(adat[2]))
            tesztAdatok.append(osztalyAdat)

    return tesztAdatok


def alapokAtlagPontszama(tesztAdatok):
    alapKerdesekSzama = 0
    pontokOsszege = 0

    for i in tesztAdatok:
        if i.kategoria == 'Alap':
            alapKerdesekSzama += 1
            pontokOsszege += i.pont

    atlag = pontokOsszege / alapKerdesekSzama
    return round(atlag,1)


def atlagKiirasa(alapokAtlaga):
    print()
    print('III:')
    print()
    print(f'Az alap szintű feladatok átlagpontszáma: {alapokAtlaga}.')

def tesztekEredmenye():
    tesztAdatok = fajlBeolvasas()

    alapokAtlaga = alapokAtlagPontszama(tesztAdatok)

    atlagKiirasa(alapokAtlaga)
