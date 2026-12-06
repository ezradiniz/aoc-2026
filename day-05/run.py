import sys
from collections import deque


def press_button(nb, btn):
    if btn[0] == "o":
        return int(oct(nb)[2:])
    if btn[0] == "b":
        return int(str(nb)[:-1]) if nb > 9 else 0
    if btn[0] == "*":
        return nb * int(btn[1:])
    if btn[0] == "/":
        return nb // int(btn[1:])
    if "->" in btn:
        return int("".join(d if d != btn[0] else btn[-1] for d in str(nb)))
    return nb * 10 + int(btn)


def solve1(buttons):
    Q: deque[tuple[int, int]] = deque([(0, 0)])
    seen = {0}
    ans = 0
    while Q:
        nb, press = Q.popleft()
        ans += nb
        if press < 3:
            for btn in buttons:
                nv = press_button(nb, btn)
                if nv in seen:
                    continue
                Q.append((nv, press + 1))
                seen.add(nv)
    return ans


def solve2(buttons):
    Q = deque([0])
    seen = {0}
    ans = 0
    while Q:
        nb = Q.popleft()
        ans += nb
        for btn in buttons:
            nv = press_button(nb, btn)
            if len(str(nv)) > 4 or nv in seen:
                continue
            Q.append(nv)
            seen.add(nv)
    return ans


def main():
    buttons = ["".join(btn[1:-1]) for btn in sys.stdin.read().strip().split()]

    out1 = solve1(buttons)
    out2 = solve2(buttons)

    print("Part 1:", out1)
    print("Part 2:", out2)


if __name__ == "__main__":
    main()
