import sys
sys.setrecursionlimit(10**6)

S = 0
W = 1

def solution(n, eggs):

    answer = 0
    def fun(k): # start egg k번째
        nonlocal answer
        if k == n:
            answer = max(answer, sum(1 for egg in eggs if egg[S] <= 0))
            return

        this_egg = eggs[k]
        if this_egg[S] <= 0:
            fun(k + 1)
            return

        hit = 0
        for i, other_egg in enumerate(eggs): # other egg i번째
            if i == k:
                continue
            if other_egg[S] <= 0:
                continue

            hit = 1
            this_egg[S] -= other_egg[W]
            other_egg[S] -= this_egg[W]
            fun(k + 1)
            other_egg[S] += this_egg[W]
            this_egg[S] += other_egg[W]

        if not hit:
            fun(k + 1)

    fun(0)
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
        __cib_v1 = [__cib_many(2, int) for _ in range(__cib_v0)]
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0, __cib_v1)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
