#!/usr/bin/env python3

def elso(data):
    return sorted(data, key=lambda x: x[3])


def masodik(users):
    return sorted(users, key=lambda x: int(x.split(':')[0]), reverse=True)


def harmadik(matrix):
    return sorted(matrix, key=lambda x: x[1])


def main():
    data = [
        (1, 'Albany', 'NY', 162692),
        (121, 'Wyoming', 'NY', 8722),
        (3, 'Allegany', 'NY', 11986),
        (123, 'Yates', 'NY', 5094)
    ]
    users = ['10:User1', '80:User2', '100:User3', '00:User4', '75:User4', '45:User5']
    matrix = [[2, 6], [1, 3], [5, 4]]
    print(elso(data))
    print(masodik(users))
    print(harmadik(matrix))


if __name__ == '__main__':
    main()
