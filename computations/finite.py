"""Exact coefficient and polynomial tests for simultaneous avoidance."""
from collections import defaultdict
from functools import cache
from math import comb

from transform import test


def histories(N):
    # A state is trailing singletons, last nonsingleton block size,
    # total size to the left. Pops may follow only a bypass or a pop.
    free={(0,0,0):1}
    pushed={}
    for n in range(N+1):
        closed=defaultdict(int,free)
        for size in range(n,0,-1):
            for b in [0]+list(range(2,size+1)):
                for a in range(size-b+1) if b else [size]:
                    c=size-a-b
                    h=closed.get((a,b,c),0)
                    if h:
                        if c:closed[a,b,c-1]+=h
                        else:closed[size-1,0,0]+=h
        for key,h in pushed.items():closed[key]+=h
        yield dict(closed)
        free=closed
        pushed=defaultdict(int)
        for (a,b,c),h in closed.items():
            pushed[a+1,b,c]+=h
            for j in range(1,a+1):
                pushed[0,j+1,a+b+c-j]+=h


def avoidance(n):
    # When appending v, look in reverse order for a smaller first element
    # which is followed by two values strictly between it and v.
    def go(prefix,avail):
        if not avail:return 1
        total=0
        for j,v in enumerate(avail):
            a=b=-1
            for x in reversed(prefix):
                if x>=v:continue
                if x<b:break
                if x>a:a,b=x,a
                else:b=x
            else:
                total+=go(prefix+(v,),avail[:j]+avail[j+1:])
        return total
    return go((),tuple(range(n)))


# Pairs (power of w, coefficient) for the three nonzero p polynomials.
BAND = (((2, 1), (4, 4), (6, 1)), ((3, -2), (5, -2)), ((4, 1),))


@cache
def entry(t, i, j):
    """Coefficient of w^t in V[i,j], with D=(1-q)^2(1-q^2) cleared."""
    n = i+j
    if t < n+2:
        return 0
    ans = 2*entry(t-2, i, j)-2*entry(t-6, i, j)+entry(t-8, i, j)
    if n == 0:
        ans += {2: 1, 4: 1, 6: -1, 8: -1}.get(t, 0)-entry(t-8, 0, 0)
    ans += entry(t-2*n-4, j, i)-entry(t-2*n-8, j, i)
    for m in range(max(0, n-2), n+3):
        for k in range(m+1):
            l = m-k
            shift = 2+2*min(i+k, j+l)
            for degree, c in BAND[abs(n-m)]:
                ans += c*entry(t-shift-degree, k, l)
    return ans


def main():
    test()
    limit = 40
    values = [row[0, 0, 0] for row in histories(limit)]
    direct = [avoidance(n) for n in range(12)]
    if direct != values[:len(direct)]:
        raise ArithmeticError("direct enumeration mismatch")
    print("Enumeration for n=0..11:", *direct)
    h = [1]
    for n in range(1, limit+1):
        via_layers = {1: 2, 2: 1}.get(n, 0)+entry(2*n-4, 0, 0)-h[-1]
        via_counts = sum((-1)**(n-j)*comb(n+j-1, n-j)*values[j]
                         for j in range(1, n+1))
        if via_layers != via_counts or entry(2*n-1, 0, 0):
            raise ArithmeticError(f"change of variables mismatch at {n}")
        h.append(via_layers)
    print(f"Five-layer recurrence and container counts agree through q^{limit}.")
    for t in range(2*limit+1):
        for i in range(7):
            error = (entry(t, i+1, i+1) - entry(t-8, i+1, i+1)
                     - entry(t-4*i-12, i+2, i+2) - entry(t-4*i-8, i, i))
            if error % 2:
                raise ArithmeticError(f"diagonal recurrence mismatch at {(t, i)}")
    print(f"Diagonal recurrence modulo 2 for i=0..6 through w^{2*limit}.")


if __name__ == "__main__":
    main()
