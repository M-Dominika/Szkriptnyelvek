import math

def lotto(kezdo = 45, szamok = []):
    if len(szamok) == 6:
        if sum(szamok) == 90 and math.prod(szamok) == 996300:
            print(szamok)
    for i in range(kezdo, 1, -1):
        if sum(szamok) + i <= 90:
            lotto(i-1, szamok+[i])


def main():
    lotto()


if __name__ == '__main__':
    main()
