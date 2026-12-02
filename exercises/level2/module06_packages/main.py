"""Runnable inventory exercise, prepared from the submitted module example."""


from inventory import generate_report


def main():
    prices = {"pen": 10, "notebook": 50, "eraser": 5}
    quantities = {"pen": 4, "notebook": 2, "eraser": 3}
    print(generate_report(prices, quantities))


if __name__ == "__main__":
    main()
