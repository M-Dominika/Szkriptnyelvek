#!/usr/bin/env python3


def main():
    result = 0
    for i in str(2**1000):
        result += int(i)
    print(result)

##############################################################################

if __name__ == "__main__":
    main()
