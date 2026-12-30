import numpy as np
from itertools import combinations, permutations
for n,k in [(5,2),(9,3)]:
    U=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    sets=list(combinations(range(n),k))
    sums=np.zeros(n)
    for j in range(n):
        rows=[0]*(k-1)+[j]
        for S in sets:
            amp=sum(np.prod([U[r,s] for r,s in zip(rows,p)]) for p in permutations(S))
            sums[j]+=abs(amp)**2
    print(n,k,sums[0]/sums.sum())
    assert abs(sums[0]/sums.sum()-k/n)<1e-12
print('OK')
