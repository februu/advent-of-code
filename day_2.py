#!/usr/bin/env python

from collections import Counter

PATTERN = "roygbv"


def find_path_distance(path) -> int:
    current_pos = 0
    for step in path:
        current_pos += 1
        while PATTERN[current_pos % len(PATTERN)] != step:
            current_pos += 1
    return current_pos


def main():
    with open("data/2.txt") as f:
        path = f.readlines()[0].strip()
    print(find_path_distance(path))
    frequencies = Counter(path)
    path = (
        "r" * frequencies["r"]
        + "v" * frequencies["v"]
        + "b" * frequencies["b"]
        + "g" * frequencies["g"]
        + "y" * frequencies["y"]
        + "o" * frequencies["o"]
    )
    print(find_path_distance(path))


if __name__ == "__main__":
    main()
