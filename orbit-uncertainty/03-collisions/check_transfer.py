"""Exact algebra checks of representative formulas. Python 3 + SymPy."""
from itertools import product, combinations
from fractions import Fraction
import sympy as sy


def bent_checks():
    bits = list(product(range(2), repeat=2))
    ports = list(product(bits, bits))

    def dot(a, b):
        return sum(x*y for x,y in zip(a,b))
    tables = []
    for extra in (False, True):
        signs = {(a,b):(-1)**(a[0]*a[1]+b[0]*b[1]+int(extra)*a[0]*b[0])
                 for (a,b) in ports}
        for wx, wy in product(range(2), repeat=2):
            for a,b in ports:
                val = sum(signs[x,y]*(-1)**(wx*dot(a,x)+wy*dot(b,y))
                          for x,y in ports if (wx or x==a) and (wy or y==b))
                assert abs(val)==2**(wx+wy)
        tables.append(signs)
    for j, signs in enumerate(tables):
        chosen = ((1,0),(1,0))
        kd = Fraction(signs[chosen]*sum(signs.values()), 256)
        assert kd == (-1)**j * Fraction(1,64)
    # Twirled two-copy trace distance via all unoriented rectangles.
    differing = 0
    for a,aa in combinations(bits,2):
        for b,bb in combinations(bits,2):
            ph = [s[a,b]*s[aa,bb]*s[a,bb]*s[aa,b] for s in tables]
            differing += (ph[0]!=ph[1])
    dist = Fraction(4*differing,4**4)
    assert dist==Fraction(1,4) and (1+dist)/2==Fraction(5,8)


def inverse_checks():
    p,q,h=sy.symbols("p q h",real=True)
    B=q+q*q/7
    # One-pole phase obeys f'(s)=2/(1+s²).
    f2=sy.diff(2/(1+h*h),h)
    K=sy.diff(B,q)*f2.subs(h,p+B)
    J=sy.cancel(sy.diff(K,p)/K)
    assert sy.cancel(sy.diff(J,q)-sy.diff(B,q)*sy.diff(J,p))==0
    vel=sy.Rational(3,5); gamma=sy.Rational(5,4)
    for u in [1, sy.Rational(1,2), sy.Rational(4,3)]:
        slope=1/(gamma*(1+vel/u))
        assert sy.simplify(vel*gamma*slope/(1-gamma*slope)-u)==0
    # A nonzero mixed curvature change at a chosen active boost.
    assert f2.subs(h,sy.Rational(5,2)) != f2.subs(h,2)


def coupling_checks():
    k=sy.symbols("k")
    c,u,a,b,h = map(sy.Integer,[2,1,4,3,1])
    E=sy.symbols("E")
    P=(E**2-c**2*k**2-a)*(E**2-u**2*k**2-b)-h**2
    norm=P.subs(E,0)
    discr=((c*c-u*u)*k*k+a-b)**2+4*h*h
    assert sy.gcd(norm,sy.diff(norm,k))==1
    assert sy.gcd(discr,sy.diff(discr,k))==1


def clock_checks():
    u,v,a,b,k = sy.symbols("u v a b k", real=True, positive=True)
    log_h = -(sy.log(1-v) + u*sy.log(1+v/u))/(1+u)
    for order, value in [(1,0),(2,1/u),(3,2*(u-1)/u**2)]:
        assert sy.simplify(sy.diff(log_h,v,order).subs(v,0)-value)==0
    w = (b+k)/(a+b)
    ell = -w*sy.log(1-a*v)-(1-w)*sy.log(1+b*v)
    assert sy.factor(sy.diff(ell,v)-(k+a*b*v)/((1-a*v)*(1+b*v)))==0
    gam_sq = 1/(1-v*v)
    d = gam_sq*(1-v*v/u**2)
    assert sy.factor(d-1-v*v*(1-1/u**2)/(1-v*v))==0
    # One-signed counterexample at beta=7/25: gamma=25/24, a=3/4, b=16/9; u>beta.
    beta = sy.Rational(7,25)
    gam = sy.Rational(25,24)
    ar = gam*(1-beta)
    unequal_speed = sy.cancel(beta/(1/(ar**2*gam)-1))
    assert beta < unequal_speed < 1
    assert sy.cancel(ar**2*gam*(1+beta/unequal_speed)-1)==0
    # Tricritical Ising massless RL phase in t=exp(rapidity).
    t=sy.Symbol("t",positive=True)
    S=(t-sy.I)/(t+sy.I)
    assert sy.cancel(t*sy.diff(S,t)/S/sy.I - 2*t/(1+t*t))==0


if __name__=="__main__":
    bent_checks()
    inverse_checks()
    coupling_checks()
    clock_checks()
    print("All exact symbolic and finite checks passed.")
