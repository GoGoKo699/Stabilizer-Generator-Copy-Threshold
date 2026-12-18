"""Exact finite check of the d=8,n=2 four-copy witness, no floating point."""
from collections import deque, Counter
from itertools import product
import numpy as np

d=8; half=d//2; N=d**2
pts=np.array(list(product(range(d),repeat=2)),dtype=int)
pw=np.array([d,1])
ell=(0,0,1,0)

def canon(g):
    return tuple(sorted(tuple(x) for x in (pts@g)%d))

def neighbors(g):
    for i in range(2):
        # single-site Fourier and phase Cliffords
        h=g.copy();h[:,[i,i+2]]=h[:,[i+2,i]];h[:,i]*=-1;yield h%d
        h=g.copy();h[:,i+2]+=h[:,i];yield h%d
    for i,j in [(0,1),(1,0)]:
        # reversible modular addition
        h=g.copy();h[:,j]+=h[:,i];h[:,i+2]-=h[:,j+2];yield h%d

def basis_wavefunctions(g):
    """Yield all signed states as exact unnormalized tau-exponent arrays.
    tau=e^(i*pi/d), and -1 means amplitude zero.
    The generator eigenvalue is tau^lambda, lambda=x.z+2j modulo 2d.
    """
    v=g[:,:2]; w=g[:,2:]
    shift=(pts@v)%d
    vz=np.sum(v*w,axis=1)
    ps=(pts*(pts-1))@vz+2*pts[:,0]*pts[:,1]*(w[0]@v[1])
    lambdas=(2*pts+vz)% (2*d)
    ker=np.where(np.all(shift==0,axis=1))[0]
    seen=set()
    for x in pts:
        ind=tuple(x)
        if ind in seen:continue
        y=(x+shift)%d
        seen.update(tuple(a) for a in y)
        base=(ps+2*(pts@w)@x)%(2*d)
        consistent=np.all((base[None,ker]-lambdas@pts[ker].T)%(2*d)==0,axis=1)
        for lam in lambdas[consistent]:
            ex=(base-pts@lam)%(2*d)
            psi=np.full(N,-1,int)
            psi[y@pw]=ex
            assert np.array_equal(psi[y@pw],ex)
            yield psi

def witness_is_zero(psi):
    # (a_00^2-a_04^2)^2-(a_40^2-a_44^2)^2, tau^8=-1
    poly=np.zeros(8,int)
    # exponents of a_x^4 and a_x^2 a_y^2
    for x,y,s in [(0,4,1),(32,36,-1)]:
        a,b=int(psi[x]),int(psi[y])
        terms=[]
        if a>=0:terms.append((4*a,s))
        if b>=0:terms.append((4*b,s))
        if a>=0 and b>=0:terms.append((2*a+2*b,-2*s))
        for ex,c in terms:
            ex%=16
            poly[ex%8]+=c if ex<8 else -c
    return not np.any(poly)

g=np.array([[0,0,1,0],[0,0,0,1]])
start=canon(g); pending=deque([g]); seen={start}
states=wrong=0;counts=Counter()
while pending:
    g=pending.popleft(); L=canon(g)
    for h in neighbors(g):
        key=canon(h)
        if key not in seen:seen.add(key);pending.append(h)
    k=0
    for psi in basis_wavefunctions(g):
        k+=1;states+=1
        if ell not in L:
            wrong+=1
            assert witness_is_zero(psi)
        counts[int(np.sum(psi>=0))]+=1
    assert k==64
assert len(seen)==960 and states==61440 and wrong==60672
print('free Lagrangians:',len(seen),'signed states:',states,'wrong-label states:',wrong)
print('support-size histogram:',dict(sorted(counts.items())))
print('all wrong-label four-copy overlaps vanish exactly in Q(tau)')
