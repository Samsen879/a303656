"""Here: python3 -I -B -S code/sharedlimits.py code/receipts"""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import sys
def main(folder):
    A={}
    for p in ('251_8','997_32'):
        title,*raw=(folder/f'sharedprice_15015_{p}.txt').read_text().splitlines()
        assert title.startswith('wheel 15015 '+p.replace('_',' '))
        g={int(x):int(y) for k,x,y in (line.split() for line in raw[:32]) if k=='rad'}
        assert sorted(g)==[i for i in range(1,15016) if 15015%i==0]
        Z={i:sum(y for k,y in g.items() if i%k==0) for i in g}
        assert raw[32:]==[f'all divisors of {i} {Z[i]}' for i in g]
        if A:assert all(Z[k]<A[k] for k in Z)
        A=Z
    a=(folder/'neargcd.txt').read_text().splitlines()[321].split()
    assert a[0]=='320'
    budget=F('.0086')
    print('mode H shared, total x1e18, allowed x1e5, model failure x1e9 or -')
    for k,c in [('same',F(int(a[1]),2**80)),('near',F('.002458316396450'))]:
        for h in (1,3,5,15,105,1155,15015):
            t=A[h]+ceil(c*10**18)
            y=int((budget-F(t,10**18))*10**5)
            assert (10**13*y+t)<=8600000000000000
            d=F(y,10**5)-F('.004552321')
            f=10**9 if d<=0 else ceil((F('3.176615e-9')/d**2+F(1,2**145))*10**9)
            print(k,h,A[h],t,y,f if f<10**9 else '-')
if __name__=='__main__':
    main(Path(sys.argv[1]))
