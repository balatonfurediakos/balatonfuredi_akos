import random


def eredmenyek():
    veletlenszeruSzamok = []
    for i in range(7):
        randomSzam = random.randint(-2,5)
        veletlenszeruSzamok.append(randomSzam)
    return veletlenszeruSzamok


def randomSzamokKiirasa(veletlenszeruSzamok):
    print()
    print('II/A,B:')
    print()
    index = 0
    for i in veletlenszeruSzamok:
        if index != len(veletlenszeruSzamok) -1:
            print(i,end=';')
        else:
            print(i)
        index += 1
    print()

def sikertelen(veletlenszeruSzamok):
    negativSzamokSzama = 0
    for i in veletlenszeruSzamok:
        if i < 0:
            negativSzamokSzama += 1
    return negativSzamokSzama


def sikertelenekKiiratasa(negativSzamokSzama):
    print('II/C,D:')
    print()
    print(f'A sikertelen próbálkjozások száma: {negativSzamokSzama}.')
    print()

def sorozatFuttatasa():

    veletlenszeruSzamok = eredmenyek()

    randomSzamokKiirasa(veletlenszeruSzamok)

    negativSzamokSzama = sikertelen(veletlenszeruSzamok)

    sikertelenekKiiratasa(negativSzamokSzama)