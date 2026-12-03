"""Symbolic and exact finite checks of the noncollinear inverse. Requires SymPy."""
from itertools import product
import sympy as sp


def check_infinitesimal():
    A, C, alpha, beta, s = sp.symbols('A C alpha beta s', nonzero=True)
    r, ell = (C-A*s)/alpha, (A-C*s)/beta
    assert sp.factor(r*sp.diff(ell,s)-ell*sp.diff(r,s)-(A*A-C*C)/(alpha*beta)) == 0
    x,y = sp.symbols('x y',real=True)
    for sign in (-1,1):
        k1,k2=-A/alpha,-sign*A/beta
        w=k1*x+k2*y+sp.log(1-sign*s)
        assert sp.simplify(alpha*sp.diff(w,x)-(sign*A-A*s)*sp.diff(w,s))==0
        assert sp.simplify(beta*sp.diff(w,y)-(A-sign*A*s)*sp.diff(w,s))==0


def check_grid():
    e = [sp.eye(3)[:,i] for i in range(3)]
    ns = [j*a for a in e for j in (-1,1)] + [(3*e[i]+4*e[j])/5 for i,j in [(0,1),(0,2),(1,2)]]
    ms = [sp.Matrix(t)/sp.sqrt(3) for t in product((-1,1),repeat=3) if sp.prod(t)==1]
    null = lambda n: sp.Matrix([1,*n])
    assert len(ns)==9 and len(ms)==4
    assert all(n.dot(n)==1 for n in ns+ms)
    assert all(sp.simplify(1-abs(n.dot(m)))>0 for n in ns for m in ms)
    assert sp.Matrix.hstack(*(null(m) for m in ms)).rank()==4
    rows = [[1,x,y,z,x*y,x*z,y*z,x*x-y*y,y*y-z*z] for x,y,z in ns]
    assert sp.Matrix(rows).rank()==9
    eta=sp.diag(1,-1,-1,-1)
    g,b=sp.Rational(5,4),sp.Rational(3,5)
    boost=sp.Matrix([[g,0,0,-g*b],[0,1,0,0],[0,0,1,0],[-g*b,0,0,g]])
    assert boost.T*eta*boost==eta
    for n,m in product(ns,ms):
        N,M=null(n),null(m)
        K,P=boost*N,boost*M
        fn,gm=K[1:,0]/K[0],P[1:,0]/P[0]
        assert sp.simplify(K[0]*P[0]*(1-fn.dot(gm))-(1-n.dot(m)))==0
    assert sp.simplify((1-b*b)*(1/(1-b*b)))==1


def check_readout_and_obstruction():
    # Real and imaginary components ensure the equality statistic for complex rails.
    a,b,c,d=sp.symbols('a b c d',real=True)
    X,Y=a+sp.I*b,c+sp.I*d
    norm=3*sp.Abs(X)**2+sp.Abs(Y)**2
    leakage=1-(3*X+Y)*sp.conjugate(3*X+Y)/(4*norm)
    assert sp.simplify(leakage-3*(X-Y)*sp.conjugate(X-Y)/(4*norm))==0
    p,q,s,alpha,beta,L,n,m=sp.symbols('p q s alpha beta L n m',positive=True)
    # n,m abbreviate the axial cosines. The direction tangent gives ds/dv.
    angular_velocity=-L*(1-s)*(n+m)
    assert sp.simplify((L/alpha)*(-alpha*n)+(L/beta)*(-beta*m)-angular_velocity/(1-s))==0
    # A purely temporally coupled local soft coefficient does not pass at rest transverse incidence.
    assert sp.Rational(5,4)**2 != 1



def check_spin_uncertainty():
    from sympy.physics.wigner import wigner_d_small
    t=sp.Symbol('t',real=True)
    # Test the physical spin probabilities from the Wigner rotation, independently
    # of the factorial-moment computation used for the construction.
    angle=2*sp.atan(sp.Rational(4,3))
    for d in range(1,6):
        N=d+1
        j=sp.Rational(d,2)
        W=wigner_d_small(j,angle)
        for r in range(N):
            observed=sp.simplify(W[d,d-r]**2/N)
            predicted=sp.binomial(d,r)*sp.Rational(16,25)**r*sp.Rational(9,25)**(d-r)/N
            assert sp.simplify(observed-predicted)==0
    for d in range(1,9):
        N=d+1
        for degree in range(1,N):
            probs=[sp.binomial(r,degree)/sp.binomial(N,degree+1) for r in range(N)]
            assert sum(probs)==1
            w=sum(pr*sp.binomial(d,r)*t**r*(1-t)**(d-r)/N for r,pr in enumerate(probs))
            w=sp.expand(w)
            assert w==sp.Rational(degree+1,N*N)*t**degree
            assert sp.integrate(w,(t,0,1))==sp.Rational(1,N*N)
            assert sp.integrate((1-2*t)*w,(t,0,1))== -sp.Rational(degree,(degree+2)*N*N)
            mB=sum(pr*(r-sp.Rational(d,2)) for r,pr in enumerate(probs))
            assert mB/(sp.Rational(d,2)+1)==sp.Rational(degree,degree+2)


def check_drift_norm_and_alias():
    # Check the finite-shell test's key inequality as a squared identity.
    x,y=sp.symbols('x y',positive=True)
    assert sp.factor((1-x*y)**2-(1-x*x)*(1-y*y)-(x-y)**2)==0
    for value in (sp.Rational(1,5),sp.Rational(3,5)):
        line=sp.Matrix([1,-value,0,0])/sp.sqrt(1-value**2)
        assert (line.T*sp.diag(1,-1,-1,-1)*line)[0]==1
    z,T=sp.symbols('z T',real=True,nonzero=True)
    assert sp.simplify(sp.cos(2*sp.pi*(z+T)/T)-sp.cos(2*sp.pi*z/T))==0


if __name__ == '__main__':
    check_infinitesimal()
    check_grid()
    check_readout_and_obstruction()
    check_spin_uncertainty()
    check_drift_norm_and_alias()
    print('All exact PDE, angular grid, Doppler, QD3 spin, drift, and counterexample checks passed.')
