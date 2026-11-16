class MyQueue:
    be = []
    ki = []

    def append(self, n):
        self.be.append(n)

    def popleft(self):
        if self.is_empty():
            return None
        if len(self.ki) == 0:
            while len(self.be)>0:
                self.ki.append(self.be.pop())
        return self.ki.pop()

    def is_empty(self):
        return len(self.ki) == 0 and len(self.be) == 0

    def size(self):
        return len(self.ki) + len(self.be)

    def __str__(self):
        egyutt = self.ki[::-1] + self.be
        return str(egyutt)


def main():
    q = MyQueue()
    print(q)
    print(q.is_empty())
    q.append(1)
    q.append(2)
    q.append(3)
    q.append(4)
    q.append(5)
    print(q)
    print(q.size())
    print(q.is_empty())
    x = q.popleft()
    print(x)
    print(q)
    q.popleft()
    q.popleft()
    x = q.popleft()
    print(x)
    print(q)


if __name__ == '__main__':
    main()
