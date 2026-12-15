"""Symbolic verification of the cleared transfer identity over Z[w,x,y,u,v]."""
from collections import defaultdict


class Poly:
    def __init__(self, value):
        if isinstance(value, int):
            value = {(0, 0, 0, 0, 0): value}
        self.terms = {key: c for key, c in value.items() if c}

    def __add__(self, other):
        other = lift(other)
        ans = defaultdict(int, self.terms)
        for key, c in other.terms.items():
            ans[key] += c
        return Poly(ans)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -c for key, c in self.terms.items()})

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return (-self)+other

    def __mul__(self, other):
        other = lift(other)
        ans = defaultdict(int)
        for i, a in self.terms.items():
            for j, b in other.terms.items():
                ans[tuple(x+y for x, y in zip(i, j))] += a*b
        return Poly(ans)

    __rmul__ = __mul__

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("natural powers only")
        a = Poly(1)
        for _ in range(n):
            a *= self
        return a


def lift(x):
    return x if isinstance(x, Poly) else Poly(x)


def test():
    w, x, y, u, v = [Poly({tuple(int(j == i) for j in range(5)): 1})
                     for i in range(5)]
    q = w**2
    p0, p1, p2 = q+4*q**2+q**3, -2*w**3*(1+q), q**2

    def num(a, b):
        return p0+p1*(a+b)+p2*(a**2+b**2)

    def z(a, b):
        return 1-q*a*b

    def j(a, b):
        return (1-w*a)*(1-w*b)

    def ell(a, b):
        return 1+q**2-q*w*(a+b)

    lhs = (num(x, u)*(1-y*v)+num(y, v)*(1-x*u)
           + (1-x*u)*(1-y*v)*(-p0+q*p2*(x*v+y*u)+q-q**3))
    rhs = ((j(x, y)*ell(x, y)*z(u, v)+j(u, v)*ell(u, v)*z(x, y))
           + (q*((w-x)*(w-v)+(w-y)*(w-u))-(1-q)**2)*z(x, y)*z(u, v)
           - (1-q**2)*j(x, y)*j(u, v))
    if (lhs-rhs).terms or len(lhs.terms) < 10:
        raise AssertionError("cleared transfer identity failed")
    print(f"Transfer identity: {len(lhs.terms)} nonzero coefficients on each side")

    den = (1-q)**2*(1-q**2)**2
    theta = -1+2*q+2*q**2-q**3
    t = (q**6, -2*q**4*(1+q), q**2+4*q**3+q**4, -2*q*(1+q), 1)
    lhs = den*x**2 - sum(t[g]*x**(4-g) for g in range(5))
    rhs = -(1-(1+q**3)*x+q**3*x**2)*(1-theta*x+q**3*x**2)
    if (lhs-rhs).terms:
        raise AssertionError("factorization failed")
    print("Kernel factorization: polynomial difference is zero")


if __name__ == "__main__":
    test()
