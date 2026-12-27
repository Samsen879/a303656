"""From here: python3 -I -B -S code/rarecheck.py .work/rare0_256.pack
Standard Python 3 with the same libzstd used to write the file.
"""
from itertools import groupby
from collections import Counter
from pathlib import Path
from math import gcd,lcm
from struct import unpack,unpack_from
import sys,ctypes as ct
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rarejoins import fk
from orient import cuts
root=Path(__file__).resolve().parent/'receipts'
lib=ct.CDLL('libzstd.so.1')
dec=lib.ZSTD_decompress
dec.argtypes=[ct.c_char_p,ct.c_size_t,ct.c_char_p,ct.c_size_t]
dec.restype=ct.c_size_t
def packed(path,plain=False):
    buf=ct.create_string_buffer(65536)
    f=Path(path).read_bytes()
    magic,lo,hi,*data=unpack_from('<75Q',f)
    offset=data[:36];count=data[36:]
    assert magic==(2026122601 if plain else 2026122602) and count[0]==0 and offset[0]==600 and offset[-1]==len(f)
    def readint():
        n=0
        for k in range(6):
            z=next(it);n+=(z%128)<<(7*k)
            if z<128:return n
        assert False
    for i in range(35):
        start=offset[i];raw=bytearray()
        if plain:raw=f[start:offset[i+1]];start=offset[i+1]
        while start<offset[i+1]:
            n,=unpack_from('<I',f,start);start+=4
            t=dec(buf,len(buf),f[start:start+n],n)
            assert 0<t<=len(buf)
            raw+=buf.raw[:t];start+=n
        assert start==offset[i+1]
        it=iter(raw)
        q=1;prev=(0,0)
        for _ in range(count[i+1]-count[i]):
            z=next(it)
            if z>=128:
                q+=2*readint()+2;m=lo//(4*q)
            m+=readint()
            p=(4*m+2)*q+1
            y,x=divmod(z%128,11)
            assert y<=10 and cuts[i]<=q<cuts[i+1] and prev<(q,p) and lo<p<=hi
            prev=(q,p)
            a=2*x+1+(2*readint() if x==10 else 0)
            b=2*y+1+(2*readint() if y==10 else 0)
            assert (p//2)%a==(p//2)%b==0
            yield p,a,b,q
        assert next(it,None) is None
def summary(archive,cluster):
    stats={};hits=set()
    for row in Path(cluster).read_text().splitlines():
        tag,*x=row.split(',');x=tuple(map(int,x))
        if tag=='cluster':stats[x[0]]=x[1:]
        else:assert tag=='hit';hits.add(x)
    out=[0]*20;med=[0]*20;small=[0]*20
    numbers=[];seen=set();checked=0;ct=Counter();sums=Counter()
    for p,a,b,q in packed(archive):
        c=gcd(a,b);d=p//2//c
        assert c>32 and d%q==0 and c<2**20
        if c>511:
            assert (d,c,q,a,b) in hits;seen.add((d,c,q,a,b))
        elif len(numbers)%4096==0:
            assert fk.is_inert(p) and fk.periods(p)==(p//(2*a),p//(2*b)) and fk.top_prime(p)==q
            checked+=1
        numbers.append((d<<20)+c)
        j=p.bit_length()-1;r=c.bit_length()-1
        ct[j,r]+=1;ct[j,r,'hi']+=int(q>97)
        sums[j,r]+=c
        out[r]+=1
        if q<=97:small[r]+=1
        if 97<q<=10000:med[r]+=1
    assert seen==hits
    print('length, high hits, sample of medium orders',len(numbers),len(seen),checked)
    if Path(archive).name=='rare0_256.pack':
        allrows=0;counts=ct.copy()
        for line in (root/'rare0_256.csv').read_text().splitlines():
            s,*v=line.split(',');v=list(map(int,v))
            if s=='range':assert v==[0,256,10575634156,len(numbers)]
            elif s=='group':
                j,b,n,h=v;allrows+=n
                if b>=5:assert (n,h)==(ct.pop((j,b)),ct.pop((j,b,'hi')))
            else:
                j,c,p,d,w=v
                for x in set((p,w)):
                    assert (x.bit_length()-1)==j and fk.is_inert(x)
                    D=lcm(*fk.periods(x))
                    if x==p:assert c*2*D==x-1
                    if x==w:assert d==D
        assert allrows==10575634156 and not ct
        print('j, count C>=33, sum C, count C>=513, sum C in each window')
        for j in range(23,39):
            lo=[sum(y[j,k] for k in range(b,20)) for b in (5,9) for y in (counts,sums)]
            print(j,*lo)
    numbers.sort()
    orders=[0]*20;pairs=[0]*20;peak=[0]*20;first=[0]*20;over=[0]*20
    for d,vals in groupby(numbers,key=lambda z:z>>20):
        t=list(vals)
        assert len(set(t))==len(t)
        for i in range(5,(t[-1]-(d<<20)).bit_length()):
            if len(t)==1:n=1
            else:n=sum(x>(d<<20)+(1<<i) for x in t)
            orders[i]+=1;pairs[i]+=n*(n-1)//2
            if n>1:over[i]+=n
            if n>peak[i]:peak[i]=n;first[i]=d
    assert set(stats)=={i for i in range(5,20) if orders[i]}
    for i in stats:
        assert stats[i]==(sum(out[i:]),orders[i],pairs[i],peak[i],first[i],sum(small[i:]),sum(med[i:]),over[i])
    print('independently decoded and reconciled',len(stats),'nested levels PASS')
if __name__=='__main__':
    a=sys.argv[1];summary(a,sys.argv[2] if len(sys.argv)>2 else root/'rareclusters0_256.csv')
