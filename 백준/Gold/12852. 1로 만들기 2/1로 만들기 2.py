def solution(n):
    d = [1e9] * (n + 1)
    d[1] = 0
    prev = [0]*(n+1)
    for i in range(1, n):
        if i * 3 <= n:
            d[i * 3] = min(d[i * 3], d[i] + 1)
            if d[i*3] == d[i] + 1:
                prev[i*3] = i
        if i * 2 <= n:
            d[i * 2] = min(d[i * 2], d[i] + 1)
            if d[i*2] == d[i] + 1:
            	prev[i*2] = i
        if i + 1 <= n:
            d[i + 1] = min(d[i + 1], d[i] + 1)
            if d[i+1] == d[i] + 1:
                prev[i+1] = i

    path = str(n)
    i = n
    while True:
        i = prev[i]
        if i==0: break

        path += " " + str(i)
    
    return [str(d[n]),path]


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
        return "\n".join(map(str, r))

    __cib_o = []
    try:
        __cib_v0 = int(__cib_tok())
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
