from itertools import combinations
from copy import deepcopy
from collections import deque

dir = [(0, -1), (0, 1), (-1, 0), (1, 0)]

def fun(garden, rgd, ggd):
    n, m = len(garden), len(garden[0])
    garden = deepcopy(garden)
    Q = deque([])
    for i, j in rgd:
        Q.append((i, j, "R"))
        garden[i][j] = "R"
    for i, j in ggd:
        Q.append((i, j, "G"))
        garden[i][j] = "G"

    flower = 0
    while Q:
        next_pos = set()
        flower_pos = set()
        for _ in range(len(Q)):
            x, y, c = Q.popleft()
            if garden[x][y] == "F":  # 이전 턴에 꽃이 된 경우 스킵
                continue
            for dx, dy in dir:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < n and 0 <= ny < m):
                    continue
                if garden[nx][ny] in (0, "R", "G", "F"):  # 호수 및 이미 확정된 칸 제외
                    continue

                if c == "R" and (nx, ny, "G") in next_pos:
                    flower_pos.add((nx, ny))
                if c == "G" and (nx, ny, "R") in next_pos:
                    flower_pos.add((nx, ny))

                next_pos.add((nx, ny, c))

        for i, j in flower_pos:
            next_pos.discard((i, j, "R"))
            next_pos.discard((i, j, "G"))
            garden[i][j] = "F"
            flower += 1
        for i, j, c in next_pos:
            garden[i][j] = c
            Q.append((i, j, c))
    return flower

def solution(n, m, g, r, garden):
    brown = [(i, j) for i in range(n) for j in range(m) if garden[i][j] == 2]
    brown_case = combinations(brown, g + r)

    answer = 0

    for bc in brown_case:
        bc_set = set(bc)
        for rg in combinations(bc, r):
            red_ground = set(rg)
            green_ground = bc_set - red_ground
            answer = max(answer, fun(garden, red_ground, green_ground))

    return answer


# ---- 입출력 코드 ----
import sys as __cib_sys


def __cib_main():
    if 'solution' not in globals():
        raise NameError('__cib_nosolution')
    __cib_t = __cib_sys.stdin.buffer.read().split()
    __cib_n = len(__cib_t)
    __cib_P = [0]

    def __cib_tok():
        p = __cib_P[0]
        if p >= __cib_n:
            raise EOFError
        __cib_P[0] = p + 1
        return __cib_t[p]

    def __cib_many(n, f):
        p = __cib_P[0]
        if n < 0 or p + n > __cib_n:
            raise EOFError
        __cib_P[0] = p + n
        return list(map(f, __cib_t[p:p + n]))

    def __cib_more():
        return __cib_P[0] < __cib_n

    __cib_has = __cib_more

    def __cib_s(b):
        return b.decode()

    def __cib_f(r):
        return str(r)

    __cib_o = []
    try:
        __cib_v0 = int(__cib_tok())
        __cib_v1 = int(__cib_tok())
        __cib_v2 = int(__cib_tok())
        __cib_v3 = int(__cib_tok())
        __cib_v4 = [__cib_many(__cib_v1, int) for _ in range(__cib_v0)]
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0, __cib_v1, __cib_v2, __cib_v3, __cib_v4)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
