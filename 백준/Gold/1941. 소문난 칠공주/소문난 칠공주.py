from itertools import combinations
from collections import deque

dir = [(0, -1), (0, 1), (-1, 0), (1, 0)]

def solution(board):
    answer = 0
    pos = [(i, j) for i in range(5) for j in range(5)]

    def som(case):
        cntSom = 0
        for x, y in case:
            if board[x][y] == "S":
                cntSom += 1

        if cntSom >= 4:
            return True
        else:
            return False

    def connected(case):
        vis = [[0] * 5 for _ in range(5)]
        sx, sy = case[0]

        vis[sx][sy] = 1
        Q = deque([(sx, sy)])
        cnt = 1
        while Q:
            x, y = Q.popleft()
            for dx, dy in dir:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < 5 and 0 <= ny < 5):
                    continue
                if vis[nx][ny]:
                    continue
                if (nx, ny) not in case:
                    continue
                vis[nx][ny] = 1
                Q.append((nx, ny))
                cnt += 1

        if cnt == 7:
            return True
        else:
            return False

    answer = 0
    for case in combinations(pos, 7):
        if som(case) and connected(case):
            answer += 1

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
        __cib_v0 = __cib_many(5, __cib_s)
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
