
from collections import deque

dx = [0,0,-1,1]
dy = [-1,1,0,0]

def solution(n, m, board):
    Q = deque([(0,0,0)]) # x, y, 벽 부수기 사용 여부

    vis = [[[0]*2 for _ in range(m)] for _ in range(n)]
    vis[0][0][0] = 1

    while Q:
        x,y,used = Q.popleft()

        if (x,y) == (n-1,m-1):
            return vis[x][y][used]

        for i in range(4):
            nx,ny = x+dx[i], y+dy[i]

            if not (0<=nx<n and 0<=ny<m):
                continue

            if board[nx][ny] == "1":
                if used == 1:
                    continue
                next_used = 1
            else:
                next_used = used

            if vis[nx][ny][next_used]:
                continue

            vis[nx][ny][next_used] = vis[x][y][used] + 1
            Q.append((nx,ny,next_used))

    return -1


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
        __cib_v2 = __cib_many(__cib_v0, __cib_s)
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0, __cib_v1, __cib_v2)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
