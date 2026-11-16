from enum import Enum


class Hangrend(Enum):
    Vegyes = "Vegyes"
    Magas = "Magas"
    Mely = "Mély"
    Semmilyen = "Semmilyen"

def hangrend(szo):
    mely = False
    magas = False
    for i in szo:
        if i in 'aáoóuú':
            mely = True
        if i in 'eéiíöőüű':
            magas = True
    if mely and magas:
        return Hangrend.Vegyes
    if mely:
        return Hangrend.Mely
    if magas:
        return Hangrend.Magas
    return Hangrend.Semmilyen

def main():
    words = ["ablak", "erkély", "kisvasút", "magas", "mély", "Pfffffff"]
    for i in words:
        print(i, "-", hangrend(i).value)

if __name__ == '__main__':
    main()
