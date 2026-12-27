"""Finite reversible chains, uniform pi. Checks for endpoint bridge frame formulas."""
import numpy as np
rng=np.random.default_rng(1014)
def check(Q):
 n=len(Q)
 p=n*Q
 lam,U=np.linalg.eigh(Q)
 assert np.linalg.norm(Q@np.ones(n)-1)<1e-10 and lam[0]>0
 phi=U[:,-2]*np.sqrt(n)
 f=phi**2-1 if n>2 else phi
 g=U[:,:-1]@(((1+lam[:-1]**2)/(1-lam[:-1]**2))*(U[:,:-1].T@f))
 r=U[:,:-1]@((lam[:-1]/(1-lam[:-1]**2))*(U[:,:-1].T@f))
 a0=g[:,None]-2*r[None,:]
 a1=(f[:,None]-(Q@f)[None,:])/p
 def row(a):
  return (Q*a).sum(axis=1)
 def bridge(a):
  C=Q*a
  return Q@C+C.T@Q
 def norm2(a):
  return np.sum(Q*a**2)/n
 assert np.allclose(row(a0),f) and np.allclose(row(a1),f)
 assert np.allclose(bridge(a1),0)
 R=2*(Q@np.diag(g)@Q - Q@Q@np.diag(r)-np.diag(r)@Q@Q)
 assert np.allclose(bridge(a0),R)
 # weighted kernel orthoprojection
 basis=np.eye(n*n).reshape(n*n,n,n)*np.sqrt(n/Q)
 L=np.column_stack([np.r_[row(a),bridge(a).flatten()] for a in basis])
 u,s,vh=np.linalg.svd(L,full_matrices=True)
 null=vh[(s>1e-10).sum():]
 coords=(a1*np.sqrt(Q/n)).flatten()
 aopt=(coords-null.T@(null@coords)).reshape(n,n)*np.sqrt(n/Q)
 assert np.allclose(bridge(aopt),0) and np.allclose(row(aopt),f)
 M=(norm2(aopt)+np.mean(f**2))/2
 deficit=M-np.mean(g*f)
 assert np.isclose(deficit,norm2(aopt-a0)/2)
 assert deficit>=np.linalg.norm(R)**2/(8*p.max())-1e-10
 assert M<=.5*(1+(1+lam[-2]**2)/p.min())*np.mean(f**2)+1e-10
 if n==2: assert abs(deficit)<1e-10
 else: assert deficit>1e-12
 return deficit
for n in [2,3,4,5]:
 vals=[]
 for z in range(20):
  a=rng.uniform(.1,1,(n,n))
  a=(a+a.T)/(5*n)
  Q=a+np.diag(1-a.sum(axis=1))
  vals.append(check(Q))
 print(n,'states, 20 checks. min,max excess',min(vals),max(vals))
for _ in range(1000):
 w=rng.exponential(1,10); k=2**np.arange(10); m=10**rng.uniform(-6,1)
 assert w@np.tanh(k*m)<=min((k@w)*np.tanh(m),w.sum()*np.tanh((k@w)*m/w.sum()))+1e-10
print('1000 multiscale budget checks passed')
