"""Here: bash code/frames.sh"""
import sys,subprocess,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wide import cuts
from windows import fk
def read(path):
    buf=Path(path).read_bytes()
    n=len(cuts)
    v,l,h,*ab=struct.unpack_from('<'+str(3+2*n)+'Q',buf)
    z=v==2026122602
    assert v in (2026122601,2026122602) and h>l
    pos,r=ab[:n],ab[n:]
    assert pos[0]==8*(3+2*n) and not r[0] and pos[-1]==len(buf)
    data=[];num=0
    for a,b in zip(pos,pos[1:]):
        assert a<=b
        if not z or a==b:data.append(buf[a:b]);continue
        blocks=[]
        while a<b:
            s=struct.unpack_from('<I',buf,a)[0];a+=4
            assert 0<s<=b-a
            blocks.append(buf[a:a+s]);a+=s;num+=1
        assert a==b
        data.append(subprocess.check_output(['zstd','-dq','-c'],input=b''.join(blocks)))
    print('version',v,'rows',r[-1],'frames',num,'bytes',len(buf))
    return l,h,r,data
def check(x):
    l,h,r,data=x
    samples=0;edges=[]
    for start,stop,a,b,s in zip(cuts,cuts[1:],r,r[1:],data):
        raw=iter(s);q=1;i=0;prev=None
        def get():
            z=0
            for bit in range(0,42,7):
                n=next(raw)
                z+=(n&127)<<bit
                if n<128:return z
            assert False
        for j in range(a,b):
            f=next(raw)
            if f>=128:
                q+=2*get()+2;i=l//(4*q);f-=128
            i+=get()
            A=f%11;B=f//11
            if A==10:A+=get()
            if B==10:B+=get()
            p=(4*i+2)*q+1;M=p//2
            assert l<p<h and start<=q<stop and M%(2*A+1)==M%(2*B+1)==0
            assert not prev or prev<(q,p)
            prev=q,p
            if p<l+4000 or p>h-4000:edges.append(p)
            if j%1009==0 or j in (a,b-1):
                assert fk.is_inert(p) and fk.periods(p)==(M//(2*A+1),M//(2*B+1)) and fk.top_prime(p)==q
                samples+=1
        assert next(raw,None) is None
    assert sorted(edges)==[p for x in (l,h-4000) for p in range(x+3,x+4000,4) if fk.is_inert(p)]
    print('checked',samples,'fibrekit labels,',len(edges),'edge primes')
a=read('.work/raw39.pack')
b=read('.work/sample39.pack')
assert a==b
check(a)
