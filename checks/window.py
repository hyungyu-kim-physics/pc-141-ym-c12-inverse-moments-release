"""Finite arithmetic checks of Section 5. Use x=exp(-energy)."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions")
def t(x,k):
    return (1-x**(2*k))/(1+x**(2*k))
def chi(x):
    return (1+x)/(1-x)
count=0
for k in [1,2,4,9]:
    for x in [F(1,4),F(2,3),F(19,20),F(99,100)]:
        # sinh and exact sum of squared triangular weights, cost per color
        w=x/(1-x*x)
        A=sum((1-F(abs(j),k))**2 for j in range(1-k,k))
        assert A==F(2*k*k+1,3*k)
        M=4*(1+w*(F(2,k)+(x+1/x-2)*A))
        assert 8*chi(x*x)<=2*k*M
        assert chi(x)*t(x,k)<=2*k
        # d=-log x, a=-log ((1+x)/2); hard energies increase to d
        prev=0
        for j in [2,4,16,256,65536]:
            hard=x+(1-x)/(2*j)
            soft=(1+max(hard,x/hard))/2
            assert x<hard*soft<(1+x)/2 and hard<soft<1
            mass=(soft/(1-soft*soft))/(hard/(1-hard*hard))
            cost=mass/t(hard,k)
            assert prev<mass/cost<t(x,k)
            prev=mass/cost
            count+=1
        assert t(x,k)-prev<F(1,1000)
    # bounded empirical ratios only, no extrapolated proof
    x=1-F(1,10**7)
    M=4*(1+x/(1-x*x)*(F(2,k)+(x+1/x-2)*A))
    assert 1-F(1,10000)<8*chi(x*x)/(2*k*M)<=1
print('PASS',count,'interior window tests and bilateral controls')
