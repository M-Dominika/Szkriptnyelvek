#!/usr/bin/env python3


def normalize(a):
    result = ""
    for s in a:
        if s == " ":
            result += ""
        else:
            result += s
    return result.lower()


def anagramma(a, b):
    s1 = {}
    s2 = {}
    for s in normalize(a):
        if s in s1:
            s1[s] += 1
        else:
            s1[s] = 1

    for s in normalize(b):
        if s in s2:
            s2[s] += 1
        else:
            s2[s] = 1
    return s1 == s2


def anagramma2(a, b):
    return sorted(list(a)) == sorted(list(b))


def main():
    
    print(anagramma("listen", "silent"))
    print(anagramma2("listen", "silent"))
    print(normalize("Clint Eastwood"))

##############################################################################

if __name__ == "__main__":
    main()
