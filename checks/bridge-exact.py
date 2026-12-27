"""Exact weighted checks of bridge optimization. No third-party packages.
Run without -O. These chains do not represent Wilson simulations.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions are required")

def dot(x, y):
    return sum(a*b for a,b in zip(x,y))

def solve(rows, rhs, weights):
    # Weighted Gram-Schmidt on affine constraints. The shortest solution
    # lies in the span of the Riesz representatives of the row functionals.
    basis = []
    for row, val in zip(rows, rhs):
        x = [v/w for v,w in zip(row,weights)]
        for v, target, d in basis:
            s = sum(a*b*w for a,b,w in zip(v,x,weights))/d
            x = [a-s*b for a,b in zip(x,v)]
            val -= s*target
        d = sum(w*a*a for a,w in zip(x,weights))
        if d:
            basis.append((x,val,d))
        else:
            assert not val
    out = [sum(v[j]*t/d for v,t,d in basis) for j in range(len(weights))]
    assert [dot(r,out) for r in rows] == rhs
    return out

def check(masses, k):
    pi = [F(m,sum(masses)) for m in masses]
    n = len(pi)
    I = range(n)
    E = [(i,j) for i in I for j in I]
    lam = F(1,2)**k
    # Q = P^k, P=(I+Pi)/2. All centered functions have eigenvalue lam.
    Q = [[lam*(i==j)+(1-lam)*pi[j] for j in I] for i in I]
    p = [[Q[i][j]/pi[j] for j in I] for i in I]
    w = [pi[i]*Q[i][j] for i,j in E]
    phi = [F(i==0)-pi[0] for i in I]
    z = dot(pi,[a*a for a in phi])
    f = [a*a/z-1 for a in phi] if n>2 else phi
    assert not dot(pi,f)
    Qf = [dot(row,f) for row in Q]
    g = [t*(1+lam**2)/(1-lam**2) for t in f]
    r = [t*lam/(1-lam**2) for t in f]
    # First construct the raw constraints by three-slice enumeration.
    rows = [[Q[i][j]*(i==u) for i,j in E] for u in I]
    cols = [[Q[j][i]*(j==u) for i,j in E] for u in I]
    B = [[Q[u][i]*Q[i][v]*((j==v)+(j==u))/pi[v] for i,j in E] for u,v in E]
    zeros = [F(0)]*len(E)
    opt = solve(rows+B,f+zeros,w)
    rel = solve(rows+cols,f+[-a for a in Qf],w)
    assert rel == [g[i]-2*r[j] for i,j in E]
    a1 = [(f[i]-Qf[j])/p[i][j] for i,j in E]
    assert [dot(row,a1) for row in rows+B] == f+zeros
    R = [dot(row,rel) for row in B]
    assert R == [2*sum(Q[u][i]*p[i][v]*(g[i]-r[u]-r[v]) for i in I) for u,v in E]
    corr = solve(rows+cols+B,[F(0)]*(2*n)+R,w)
    assert opt == [a-b for a,b in zip(rel,corr)]
    norm = lambda x: sum(a*a*b for a,b in zip(x,w))
    mass = dot(pi,[a*a for a in f])
    lower = sum(a*b*t for a,b,t in zip(f,g,pi))
    assert (norm(rel)+mass)/2 == lower
    extra = (norm(opt)+mass)/2-lower
    assert extra == norm(corr)/2
    witness = sum(pi[i]*pi[j]*phi[i]*phi[j]*t for (i,j),t in zip(E,R))/z
    assert witness == (2*lam**2*(1-lam)/(1+lam)*mass if n>2 else 0)
    assert extra >= witness**2/(8*max(map(max,p)))
    assert (extra>0) == (n>2)
    print('pi proportional to',masses,'k',k,'relaxed',lower,'excess',extra,'witness',witness)

for weights in [(1,1),(1,2,3),(3,2,4,1)]:
    for stride in (1,2,5):
        check(weights,stride)
print('PASS: exact rational bridge checks')
