"""Illustrative exam-style reference for advanced functions and decorators."""


from functools import wraps


def multiply_result(factor):
    def decorate(function):
        @wraps(function)
        def wrapped(*arguments, **keywords):
            return function(*arguments, **keywords) * factor
        return wrapped
    return decorate


@multiply_result(2)
def add(first, second=0):
    return first + second


def make_adder(offset):
    def add_offset(value):
        return value + offset
    return add_offset


def main():
    print("Decorated result:", add(3, second=4))
    print("Preserved name:", add.__name__)
    add_ten = make_adder(10)
    print("Closure result:", add_ten(5))


if __name__ == "__main__":
    main()
