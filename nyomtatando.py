def nyomtatando(n: str) -> list[int]:
    oldalak: list[int] = []
    for i in n.split(","):
        if i.isdigit():
            oldalak.append(int(i))
        elif "-" in i:
            kezdet, veg = i.split("-")
            for j in range(int(kezdet), int(veg) + 1):
                oldalak.append(j)
    return oldalak


def main():
    n = "1-4,7,9,11-15"
    print(nyomtatando(n))


if __name__ == '__main__':
    main()
