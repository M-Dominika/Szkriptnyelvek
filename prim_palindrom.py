def prim_palindrom(n: int) -> int:
    while True:
        p = True
        if str(n) == str(n)[ ::-1] and n >= 2:
            if n < 2:
                p = False
            if n % 2 == 0:
                p = False
            i = 3
            while i*i <= n:
                if n % i == 0:
                    p = False
                i += 2
            if p:
                return n
        n += 1


def main():
    test = [31, 130, 131, 1977]
    for n in test:
        print(f"test({n}) == {prim_palindrom(n)}")


if __name__ == '__main__':
    main()
