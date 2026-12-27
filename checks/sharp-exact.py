"""Finite checks of limiting atom and cost formulas. No Wilson sampling."""
if not __debug__: raise RuntimeError("Assertions are required")
from fractions import Fraction as F
from itertools import product

def pairing(a,b,x):
    w=x/(1-x*x)
    return sum(y*z*w*x**abs(i-j) for i,y in a.items() for j,z in b.items())

def delta(i):
    return {i:F(1)}

def outward(t,side,x):
    return {t:x+1/x,t+side:F(-2)}

def source(weights,x):
    z={}
    for t,v in weights.items():
        for i,h in [(t,x+1/x),(t-1,-1),(t+1,-1)]:
            z[i]=z.get(i,0)+h*v
    return z
count=0
for k,x in product([1,2,3,7,13], [F(1,4),F(2,3),F(9,10),F(999,1000)]):
    w=x/(1-x*x)
    tri={i:F(k-abs(i),k) for i in range(1-k,k)}
    opt={i:(x**abs(i)-x**(2*k-abs(i)))/(1-x**(2*k)) for i in tri}
    z=source(tri,x)
    assert pairing(delta(0),z,x)==1
    assert pairing(z,z,x)==F(2,k)+(x+1/x-2)*sum(t*t for t in tri.values())
    z=source(opt,x)
    assert pairing(z,z,x)*w==(1+x**(2*k))/(1-x**(2*k))
    for n in [0,1,k,2*k,2*k+1]:
        l,r=outward(0,-1,x),outward(n,1,x)
        assert pairing(l,r,x)==x**n/w
        assert pairing(delta(0),r,x)==pairing(l,delta(n),x)==x**n
        assert pairing(delta(0),delta(n),x)*pairing(l,r,x)+pairing(delta(0),r,x)*pairing(l,delta(n),x)==2*x**(2*n)
        soft=(1+x)/2
        assert pairing(delta(0),delta(n),soft)*pairing(l,r,x)==soft/(1-soft**2)*(soft*x)**n/w
        count+=1
print('PASS',count,'rational parameter/lag tests including repeated contact choices')
