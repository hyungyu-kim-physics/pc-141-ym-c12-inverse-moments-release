"""Exact discrete analog of the OS score argument. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
for x in map(Q,['0','1/10','1/2','9/10','99/100','9999/10000']):
    # stationary +/- chain, pair correlation x. E[s0|s-,s+]=a(s-+s+)
    a=x/(1+x*x)
    def mean(n,f):
        out=0
        for s in product((-1,1),repeat=n+3):
            w=Q(1,2)
            for i,j in zip(s,s[1:]): w*= (1+x*i*j)/2
            out+=w*f(s)
        return out
    def B(s,i): return s[i+1]-a*(s[i]+s[i+2])
    def W(s,i): return a*(s[i]-s[i+2])
    M=mean(0,lambda s:B(s,0)**2)
    A=mean(0,lambda s:W(s,0)**2)
    hh=mean(0,lambda s:B(s,0)**2-W(s,0)**2)
    assert hh==M-A and 2*hh*x*x/(1-x*x)<=A
    for n in range(2,6):
        assert mean(n,lambda s:W(s,0)*W(s,n))==-hh*x**n
    print(x,'M',M,'h2',hh,'slack',A-2*hh*x*x/(1-x*x))
