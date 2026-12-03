import sys
from collections import Counter, defaultdict

PATTERN = "roygbv"

dist = defaultdict(lambda: defaultdict(int))
for i, p1 in enumerate(PATTERN):
    for j, p2 in enumerate(PATTERN):
        if i < j:
            dist[p1][p2] = j - i
        else:
            dist[p1][p2] = len(PATTERN) - i + j


def solve1(program, prev="r"):
    ret = 0
    for cur in program:
        ret += dist[prev][cur]
        prev = cur
    return ret


def solve2(program, prev="r"):
    C = Counter(program)
    ret = 0
    cur = prev
    for _ in range(len(program)):
        mx = 0
        nxt = None
        for p in PATTERN:
            if dist[cur][p] > mx and C[p] > 0:
                mx = dist[cur][p]
                nxt = p
        ret += dist[cur][nxt]
        cur = nxt
        C[nxt] -= 1
    return ret


def main():
    program = sys.stdin.read().strip()

    out1 = solve1(program)
    out2 = solve2(program)

    print("Part 1:", out1)
    print("Part 2:", out2)


if __name__ == "__main__":
    main()
