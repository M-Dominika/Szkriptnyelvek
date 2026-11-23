#!/usr/bin/env python3
from typing import TypeVar
T = TypeVar('T', int, list)


def match_ends(words: list) -> int:
    a = 0
    for i in words:
        if len(i) >= 2 and i[0] == i[-1]:
            a += 1
    return a


def front_x(words: list) -> list:
    a = []
    b = []
    for i in words:
        if i[0] == "x":
            a.append(i)
        else:
            b.append(i)
    return sorted(a) + sorted(b)


def test(got: T, expected: T):
    if got == expected:
        prefix = ' OK '
    else:
        prefix = '  X '
    print('{p} got: {g}; expected: {e}'.format(p=prefix, g=got, e=expected))


def main():
    print('match_ends')
    test(match_ends(['aba', 'xyz', 'aa', 'x', 'bbb']), 3)
    test(match_ends(['', 'x', 'xy', 'xyx', 'xx']), 2)
    test(match_ends(['aaa', 'be', 'abc', 'hello']), 1)

    print()
    print('front_x')
    test(front_x(['bbb', 'ccc', 'axx', 'xzz', 'xaa']),
         ['xaa', 'xzz', 'axx', 'bbb', 'ccc'])
    test(front_x(['ccc', 'bbb', 'aaa', 'xcc', 'xaa']),
         ['xaa', 'xcc', 'aaa', 'bbb', 'ccc'])
    test(front_x(['mix', 'xyz', 'apple', 'xanadu', 'aardvark']),
         ['xanadu', 'xyz', 'aardvark', 'apple', 'mix'])

#############################################################################

if __name__ == '__main__':
    main()
