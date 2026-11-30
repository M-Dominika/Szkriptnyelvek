def hamming(elso, masodik):
    if len(elso) != len(masodik):
        return -1
    eltero = 0
    for i in range(0,len(elso)):
        if elso[i] != masodik[i]:
            eltero += 1
    return eltero


def main():
    elso = input()
    masodik = input()
    print(hamming(elso, masodik))


if __name__ == '__main__':
    main()
