#!/usr/bin/env python3


def main():
    result = 0
    with open(r"input.txt", "r") as f:
        for sor in f:
            szavak = sor.strip().split()
            if len(szavak) == len(set(szavak)):
                result += 1

    print(result)

##############################################################################

if __name__ == "__main__":
    main()
