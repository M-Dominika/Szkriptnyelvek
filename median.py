#!/usr/bin/env python3


def median(li):
    li.sort()
    if len(li) % 2:
        return li[len(li)//2]
    else:
        return (li[len(li)//2] + li[len(li)//2-1]) / 2


def main():
    li1 = [1, 2, 3, 4, 5]
    li2 = [3, 1, 2, 5, 3]
    li3 = [1, 300, 2, 200, 1]
    li4 = [3, 6, 20, 99, 10, 15]


    print(median(li1))
    print(median(li2))
    print(median(li3))
    print(median(li4))

##############################################################################

if __name__ == "__main__":
    main()
