"""Independent finite covariance controls; no Wilson simulation."""
import numpy as np
for k in [1,2,4,8,16]:
    for E in [.8,.15,.07,.01,.001,.0001]:
        times=np.arange(-k-2,k+4)
        t=np.arange(-k+1,k)
        a=1-abs(t)/k
        w=1/(2*np.sinh(E))
        s2=4*np.sinh(E/2)**2
        K=w*np.exp(-E*abs(times[:,None]-times[None,:]))
        def e(i):return (times==i).astype(float)
        Z=np.array([(2+s2)*e(i)-e(i+1)-e(i-1) for i in t])
        z=a@Z
        z0=e(0)
        assert np.isclose(z@K@z,2/k+s2*(a@a))
        assert np.isclose(z@K@z0,1.)
        M=4*(w*(z@K@z)+(z@K@z0)**2)
        zm=(2+s2)*z0-2*e(-1)
        for n in range(k+2):
            zn=(2+s2)*e(n)-2*e(n+1)
            h_n=4*((zm@K@zn)*(z0@K@e(n))+(zm@K@e(n))*(z0@K@zn))
            assert np.isclose(h_n,8*np.exp(-2*n*E),atol=1e-7,rtol=1e-7)
        ratio=np.array([8/np.tanh(2*k*E),8/(2*E*k),8/(-np.expm1(-2*E)*k)])/M
        assert np.max(ratio[:2])<1+1e-8 and ratio[2]<(1+np.sqrt(2))/2+1e-8
    print(k,'relative saturation at E=1e-4',ratio)
    assert min(ratio)>.99
print('All checks passed')
for k in [1,2,4,8,16]:
    E=np.linspace(.00001,1.74,100000)
    ratio=np.tanh(k*E)/(-np.expm1(-E))
    r=E[np.argmax(ratio)]
    a=np.sinh((k-abs(np.arange(-k,k+1)))*r)/np.sinh(k*r)
    cost=sum(np.diff(a)**2)+4*np.sinh(r/2)**2*sum(a*a)
    assert np.isclose(cost,2*np.sinh(r)/np.tanh(k*r))
    assert k<max(ratio)<k*(1+np.sqrt(2))/2+1e-10
    print(k,'C_k grid check',max(ratio),'peak',r)
