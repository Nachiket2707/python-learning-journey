"""Illustrative exam-style reference for iterators and generators."""


class CountUp:
    def __init__(self, limit):
        if limit < 0:
            raise ValueError("Limit cannot be negative")
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        self.current += 1
        return self.current


def squares(limit):
    for number in range(1, limit + 1):
        yield number * number


def main():
    counter = CountUp(3)
    print("First:", next(counter))
    print("Remaining:", list(counter))
    print("Exhausted:", list(counter))
    print("Squares:", list(squares(4)))


if __name__ == "__main__":
    main()
