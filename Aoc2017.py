def ellenorzo_osszeg():
    osszegek = []
    while True:
        adatok = input()
        if adatok == '':
            break
        szamok = [int(x) for x in adatok.split()]
        osszegek.append(max(szamok) - min(szamok))
    return sum(osszegek)


def main():
    print(ellenorzo_osszeg())

if __name__ == '__main__':
    main()
