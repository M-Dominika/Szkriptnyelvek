def palindrom_dec(n: int) -> bool:
    return str(n) == str(n)[::-1]


def palindrom_bin(n: int) -> bool:
    return str(bin(n)[2:]) == str(bin(n)[2:])[::-1]


def main():
    osszeg = sum([n for n in range(1, 1000000, 2) if palindrom_bin(n) and palindrom_dec(n)])
    print(osszeg)


if __name__ == '__main__':
    main()
