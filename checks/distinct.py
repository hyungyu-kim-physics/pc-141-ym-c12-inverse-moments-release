"""Exact bridge optimization with two distinct centered eigenvalues."""
from fractions import Fraction as F
import contextlib, io, runpy
with contextlib.redirect_stdout(io.StringIO()):
    solver = runpy.run_path("bridge-exact.py")["solve"]
pi=[F(1,6),F(2,6),F(3,6)]
I=range(3)
edges=[(i,j) for i in I for j in I]
v=[[2,-1,0],[1,1,-1]]
def ip(a,b):
    return sum(x*y*z for x,y,z in zip(a,b,pi))
assert [ip(a,b) for a in v for b in v]==[1,0,0,1]
for k in (1,2,5):
    lam=[F(1,3)**k,F(1,5)**k]
    p=[[1+sum(m*a[i]*a[j] for m,a in zip(lam,v)) for j in I] for i in I]
    assert min(map(min,p))>0
    q=[[p[i][j]*pi[j] for j in I] for i in I]
    rows=[[q[i][j]*(i==u) for i,j in edges] for u in I]
    bridge=[[q[u][i]*q[i][w]*((j==w)+(j==u)) for i,j in edges] for u,w in edges]
    cols=[[q[j][i]*(j==u) for i,j in edges] for u in I]
    weights=[pi[i]*q[i][j] for i,j in edges]
    def norm(a):
        return sum(w*t*t for w,t in zip(weights,a))
    def check(f):
        a=solver(rows+bridge,f+[F(0)]*9,weights)
        g=[sum(ip(f,e)*(1+t*t)/(1-t*t)*e[i] for e,t in zip(v,lam)) for i in I]
        r=[sum(ip(f,e)*t/(1-t*t)*e[i] for e,t in zip(v,lam)) for i in I]
        relaxed=[g[i]-2*r[j] for i,j in edges]
        residual=[sum(t*s for t,s in zip(row,relaxed)) for row in bridge]
        correction=solver(rows+cols+bridge,[F(0)]*6+residual,weights)
        assert all(z==x-y for x,y,z in zip(relaxed,a,correction))
        extra=(norm(a)+ip(f,f))/2-ip(f,g)
        assert extra==norm(correction)/2 and extra>0
        return extra
    d=[[F(t*t-1) for t in a] for a in v]
    assert d[1]==[0,0,0]
    print('k',k,'extra for eigen-square',check(d[0]),'extra for second eigenfunction',check(v[1]))
