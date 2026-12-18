from itertools import combinations, product
from fractions import Fraction as F
from collections import Counter
m=4; k=range(1<<m)
linear={r:set() for r in range(1,4)}
for r in linear:
 for b in combinations(range(1,1<<m),r):
  h={0}
  for x in b: h|={a^x for a in list(h)}
  if len(h)==2**r: linear[r].add(tuple(sorted(h)))
aff={}
for r in linear:
 spaces={tuple(sorted(z^h for h in H)) for H in linear[r] for z in k}
 aff[r,True]=[H for H in spaces if 0 in H]
 aff[r,False]=[H for H in spaces if 0 not in H]
coefs={(1,True):F(7,4),(1,False):F(-7,8),(2,True):F(-7,8),(2,False):F(21,32),(3,True):F(1,8),(3,False):F(-7,64)}
out=Counter()
for key,A in aff.items():
 wt=coefs[key]/len(A)
 for H in A:
  for x in product(H,repeat=3):
   y=x[0]^x[1]^x[2]
   if y in H:out[(*x,y)]+=wt
print({key:len(A) for key,A in aff.items()})
print({t:c for t,c in out.items() if c})
assert {key:len(A) for key,A in aff.items()} == {(1,True):15,(1,False):105,(2,True):35,(2,False):105,(3,True):15,(3,False):15}
assert {t:c for t,c in out.items() if c} == {(0,0,0,0):F(1)}
print('Exact four-copy forbidden-span certificate passes.')
def weights(e):
    a=[1,1,1,3,-6]
    for k in range(3,e):
        if sum(x*x for x in a) % (1<<(k+2)):
            a[1] += 1<<k
            a[4] -= 1<<k
    assert sum(a)==0 and a[0]==1 and sum(x*x for x in a)%(1<<(e+1))==0
    return a
for e in range(3,65): weights(e)
print('Five-copy zero-sum coefficients verified for e=3,...,64.')
