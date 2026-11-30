from verem_sor import Verem, Sor


def test_Verem():
    v = Verem()
    assert v.ures() == True
    v.betesz(1)
    v.betesz(4)
    v.betesz(5)
    assert v.meret() == 3
    assert v.ures() == False
    v.kivesz()
    v.kivesz()
    v.kivesz()
    assert v.meret() == 0
    assert v.ures() == True


def test_Sor():
    q = Sor()
    assert q.ures() == True
    q.betesz(1)
    q.betesz(2)
    q.betesz(3)
    assert q.meret() == 3
    assert q.ures() == False
    q.kivesz()
    q.kivesz()
    q.kivesz()
    assert q.meret() == 0
    assert q.ures() == True


def main():
    test_Sor()
    test_Verem()


if __name__ == '__main__':
    main()
