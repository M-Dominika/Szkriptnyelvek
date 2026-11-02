zarojelek= {
    ")":"(",
    "}":"{",
    "]":"["
}


def test(kifejezes):
    lista =[]
    for s in kifejezes:
        if s in zarojelek.values():
            lista.append(s)

        if s in zarojelek.keys():
            if len(lista) == 0 or lista[-1] != zarojelek[s]:
                return False
            lista.pop()
    return len(lista)==0


def main():
    print("((5+3)*2+1) ---", test("((5+3)*2+1)"))
    print("{[(3+1)+2]+} ---", test("{[(3+1)+2]+}"))
    print("(3+{1-1)} ---", test("(3+{1-1)}"))
    print("[1+1]+(2*2)-{3/3} ---", test("[1+1]+(2*2)-{3/3}"))
    print("(({[(((1)-2)+3)-3]/3}-3) ---", test("(({[(((1)-2)+3)-3]/3}-3)"))


if __name__ == '__main__':
    main()
