"""Here: python3 -I -B -S code/urange.py 1024 3"""
from pathlib import Path
from math import floor,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ufront import root,price,sq,load,booked,ledger,old_to_first,slices,F
def cost(n,stop):
    assert n in (1024,1536,2048) and 2<=stop<=16
    old=ledger(35)
    first=old_to_first()
    keys=booked(n)
    count=booked(1024)
    charge=[]
    batches=[(256,512)]+[(i,i+512) for i in range(512,n,512)]
    parts={i:slices(i,j) for i,j in batches}
    tag,first2,_,_,_,_=load(root/f'tiny0_{n}_0_2.csv')
    assert tag==('fused',0,n,0,2)
    print('endpoint',n<<31,'full through',stop-1,'delta versus 2^39 x1e18, lower upper')
    for s in range(35):
        by=256
        if s<2:
            b=first2[s];by=n
            assert b['new']==keys[s]
        elif s<stop:
            tag,g,_,_,_,_=load(root/f'sign0_1024_{s}_{s+1}.csv')
            assert tag==('fused',0,1024,s,s+1)
            b=g[s];by=1024
            assert b['new']==count[s]
        elif s<8:b=first[s];by=512
        l0,u0=old[s]
        l,u=old[s] if by==256 else (price(b,'L'),price(b,'U'))
        todo=[x for i,j in batches if i>=by for x in parts[i][s]]
        if by>256:assert b['new']+sum(x['new'] for x in todo)==keys[s]
        lo=l-l0+sum(price(x,'L') for x in todo)
        y=sum(sq(price(x,'U')) for x in todo)
        hi=u-u0+2*sq(u)*y+y*y
        assert 0<=lo<=hi
        if by==1024 and 2<=s<stop:
            lower=price(first[s],'L') if s<8 else l0+sum(price(x,'L') for x in parts[256][s])
            upper=sq(price(first[s],'U')) if s<8 else sq(u0)+sum(sq(price(x,'U')) for x in parts[256][s])
            assert lower+sum(price(x,'L') for x in parts[512][s])<=l
            assert u<=(upper+sum(sq(price(x,'U')) for x in parts[512][s]))**2
        charge.append((lo,hi))
        print(s,by,floor(lo*10**18),ceil(hi*10**18))
    L=floor(10**18*sum(t[0] for t in charge));U=ceil(10**18*sum(t[1] for t in charge))
    print('increment',L,U)
    print('W5 interval',4660129639390045+L,4660129692166913+U)
    print('W5 sufficient',34158390296083964-U)
if __name__=='__main__':cost(*map(int,sys.argv[1:]))
