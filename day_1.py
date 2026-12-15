#!/usr/bin/env python
from collections import Counter
from functools import reduce


def multiply(a, b):
    return a * b


def main():
    with open("data/1.txt") as f:
        lines = f.readlines()
        numbers = [int(x.strip()) for x in lines[:-1]]
        numbers_frequency = Counter(numbers)
        most_frequent_numbers = [x[0] for x in numbers_frequency.most_common()]
        most_frequent_product = reduce(multiply, most_frequent_numbers[:3])
        least_frequent_product = reduce(
            multiply, list(reversed(most_frequent_numbers))[:3]
        )
        print(most_frequent_product, least_frequent_product)


if __name__ == "__main__":
    main()
