from hamming import hamming


def test_hamming():
    assert hamming("toned", "roses") == 3
    assert hamming("görög", "török") == 2
    assert hamming("a", "ab") == -1


def main():
    test_hamming()


if __name__ == '__main__':
    main()
