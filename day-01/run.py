import sys
from collections import Counter
from functools import reduce


def mul(lst):
    return reduce(lambda x, y: x * y[0], lst, 1)


def solve1(lst):
    return mul(Counter(lst).most_common()[:3])


def solve2(lst):
    return mul(sorted(list(Counter(lst).items()), key=lambda x: x[1])[:3])


def main():
    data = sys.stdin.read().strip().split("\n")
    lst = list(map(int, data))

    p1 = solve1(lst)
    p2 = solve2(lst)

    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
