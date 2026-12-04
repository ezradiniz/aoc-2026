import sys


def solve1(A):
    m, n = len(A), len(A[0])
    ret = 0
    for i in range(m):
        for j in range(n):
            if A[i][j] == "#":
                for l in range(j + 1, n):
                    t = l - j
                    if (
                        A[i][l] == "#"
                        and i + t < len(A)
                        and A[i + t][j] == "#"
                        and A[i + t][l] == "#"
                    ):
                        ret += 1
    return ret


def solve2(A):
    P = set()
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] == "#":
                P.add((i, j))

    n = len(P)
    plist = list(P)

    ret = 0
    for i in range(n):
        x1, y1 = plist[i]
        for j in range(i + 1, n):
            x2, y2 = plist[j]
            dx = x2 - x1
            dy = y2 - y1
            for sign in (1, -1):
                p3 = (x1 - sign * dy, y1 + sign * dx)
                p4 = (x2 - sign * dy, y2 + sign * dx)
                if p3 in P and p4 in P:
                    ret += 1
    return ret // 4


def main():
    data = sys.stdin.read().strip()
    area = data.split("\n")

    out1 = solve1(area)
    out2 = solve2(area)

    print("Part 1:", out1)
    print("Part 2:", out2)


if __name__ == "__main__":
    main()
