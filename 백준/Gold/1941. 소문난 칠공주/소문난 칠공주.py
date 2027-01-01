dir = [(0, -1), (0, 1), (-1, 0), (1, 0)]

def solution(board):
    vis = set()
    answer = 0
    checked = set()

    def possible():
        key = tuple(sorted(vis))
        if sum(1 if board[tx][ty] == "S" else 0 for tx, ty in vis) >= 4 and not (key in checked):
            checked.add(key)
            return True
        return False

    def fun(k):
        nonlocal answer
        if k == 7:
            if possible():
                answer += 1
            return

        for x, y in vis:
            for dx, dy in dir:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < 5 and 0 <= ny < 5):
                    continue
                if (nx, ny) in vis:
                    continue
                vis.add((nx, ny))
                fun(k + 1)
                vis.remove((nx, ny))

    for i, row in enumerate(board):
        for j, v in enumerate(row):
            if v == "S":
                vis.add((i, j))
                fun(1)
                vis.remove((i, j))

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
