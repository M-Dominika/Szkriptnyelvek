#!/usr/bin/env python3


def tabla(li):
    tabla = "+" + "-"*24 + "+\n"

    for i in range(7,-1,-1):
        tabla += "|"
        for j in range(8):
            if i == li[j]:
                tabla += " Q "
            else:
                tabla += " . "
        tabla += "|\n"

    tabla += "+" + "-"*24 + "+"
    return tabla


def main():
    li = [0,4,7,5,2,6,1,3]
    print(tabla(li))

##############################################################################

if __name__ == "__main__":
    main()
