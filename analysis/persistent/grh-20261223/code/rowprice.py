"""Here: python3 -I -B -S code/rowprice.py 1024"""
import csv,sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ufront import booked,profile,root
from windows import fk
from cost39 import cuts
def upper(t):return (10**18*t+2**72-1)>>72
def info(n,stop=11):
    base=profile(256,root)
    large=booked(n)
    header,*rows=csv.reader(open(root/f'row256_{n}_{stop}.csv'))
    assert header==['row','256',str(n),str(stop),'42','72'] and len(rows)==stop
    names='n distinct repeated max extra N2 G2 A2 Gclip G1 G31 G127 unit unit1 Aclip'
    print('2^39 to',n<<31,'upper x1e18')
    print('s',names)
    cs=[0]*15
    for i,row in enumerate(rows):
        j,n0,k,g,m,c,*prices=map(int,row)
        assert j==i and n0==large[i]-base[i]['labels']
        assert 0<=c<=n0 and 0<=k<=n0<=k*m and g<=k
        assert 0<=g<=sum(l>=cuts[i] for l in fk.primes_upto(cuts[i+1]-1))
        assert n0==0 or g>0 and 1<=m<=n0-k+1
        a,b,h,y,z,e,f,s,t,aa=prices
        assert 0<=a<=b<=h and b>=y>=z>=e>=f>=0 and h>=aa>=y and s>=y and s>=t>=z
        v=[n0,k,n0-k,m,c,*prices]
        cs=[max(x,w) if j==3 else x+w for j,(x,w) in enumerate(zip(cs,v))]
        print(i,*v[:5],*map(upper,prices))
    print('total',*cs[:5],*map(upper,cs[5:]))
if __name__=='__main__':info(*map(int,sys.argv[1:]))
