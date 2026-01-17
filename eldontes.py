

def ertekeles():
    print()
    print('I/A,B:')
    print()
    print('Add meg a heti tanulással töltött órák számát!')
    tanultOrak = int(input())
    print()
    print('I/C:')
    print()
    if tanultOrak > 9:
        print('Kiemelkedő szorgalom')
    elif tanultOrak > 4:
        print('Megfelelő felkészülés')
    elif tanultOrak > -1:
        print('Nem elegendő felkészülés')
    else:
        print('Hibás adat')


