#!/usr/bin/env python3
from typing import TypeVar
T = TypeVar('T', int, str)


def donuts(count: int) -> str:
    if count>=10:
        return "Fánkok száma: sok"
    else:
        return "Fánkok száma: "+str(count)


def both_ends(s: str) -> str:
    if len(s)<2:
        return ""
    else:
        return s[0:2]+s[-2:]


def fix_start(s: str) -> str:
    elso=s[0]
    s=s.replace(elso,'*')
    s=s.replace('*', elso,1)
    return s


def mix_up(a: str, b: str) -> str:
    elso=a[0:2]
    masodik=b[0:2]
    b=b.replace(masodik, elso)
    a=a.replace(elso, masodik)
    return a+" "+b


def test(got: T, expected: T):
    if got == expected:
        prefix = ' OK '
    else:
        prefix = '  X '
    print('{p} got: {g}; expected: {e}'.format(p=prefix, g=got, e=expected))


def main():
    print('donuts')
    test(donuts(4), 'Fánkok száma: 4')
    test(donuts(9), 'Fánkok száma: 9')
    test(donuts(10), 'Fánkok száma: sok')
    test(donuts(99), 'Fánkok száma: sok')

    print()
    print('both_ends')
    test(both_ends('spring'), 'spng')
    test(both_ends('Hello'), 'Helo')
    test(both_ends('a'), '')
    test(both_ends('xyz'), 'xyyz')

    print()
    print('fix_start')
    test(fix_start('babble'), 'ba**le')
    test(fix_start('aardvark'), 'a*rdv*rk')
    test(fix_start('google'), 'goo*le')
    test(fix_start('donut'), 'donut')

    print()
    print('mix_up')
    test(mix_up('mix', 'pod'), 'pox mid')
    test(mix_up('dog', 'dinner'), 'dig donner')
    test(mix_up('gnash', 'sport'), 'spash gnort')
    test(mix_up('pezzy', 'firm'), 'fizzy perm')

#############################################################################

if __name__ == '__main__':
    main()
