class Sor():
    q = []
    def betesz(self, n):
        self.q.append(n)

    def kivesz(self):
        if len(self.q) == 0:
            return None
        return self.q.pop(0)

    def ures(self):
        if len(self.q) == 0:
            return True
        return False

    def meret(self):
        return len(self.q)

    def __str__(self):
        return str(self.q)


class Verem():
    v = []
    def betesz(self, n):
        if self.v.count(n) == 0:
            self.v.append(n)

    def meret(self):
        return len(self.v)

    def ures(self):
        if len(self.v) == 0:
            return True
        return False

    def kivesz(self):
        if len(self.v) == 0:
            return None
        return self.v.pop()

    def __str__(self):
        return str(self.v)


def main():
    print(" --- Verem --- ")
    v = Verem()
    print(v)
    print(v.ures())
    v.betesz(1)
    v.betesz(4)
    v.betesz(5)
    print(v)
    print(v.meret())
    print(v.ures())
    x = v.kivesz()
    print(x)
    print(v)
    v.kivesz()
    v.kivesz()
    x = v.kivesz()
    print(x)

    print("-"*15)
    print(" --- Sor ---")
    q = Sor()
    print(q)
    print(q.ures())
    q.betesz(1)
    q.betesz(2)
    q.betesz(3)
    print(q)
    print(q.meret())
    print(q.ures())
    x = q.kivesz()
    print(x)
    print(q)
    q.kivesz()
    q.kivesz()
    x = q.kivesz()
    print(x)


if __name__ == "__main__":
    main()
