# Replay here: python3 -I -B -S code/lowexception_smooth.py
from math import gcd,isqrt
from pathlib import Path
def read(path):
    r=iter(path.read_text().splitlines())
    n,*setup=next(r).split();assert n=="setup"
    R,U,E,lo,hi,S=map(int,setup)
    out={}
    for x in r:
        t,q,*vals=x.split()
        assert t in ("rough","top") and (t,int(q)) not in out
        out[t,int(q)]=list(map(int,vals))
        assert len(vals)==hi-lo+1
        assert all(u>=v>=0 for u,v in zip(out[t,int(q)],out[t,int(q)][1:]))
    assert out["rough",1]==[sum(x) for x in zip(*(v for (n,q),v in out.items() if n=="top"))]
    return (R,U,E,lo,hi,S),out
def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def verify():
    (R,U,E,lo,hi,S),data=read(Path("code/receipts/lowexception_smooth_test.txt"))
    assert (R,U,E,lo,hi,S)==(105,8,43,12,22,1<<56)
    N=(hi-1)*U+1
    A=1<<100;ratio=A//S
    B=[1,251,257,263]
    expected={("rough",w):[0]*(hi-lo+1) for w in B}
    T=[[A*(gcd(2*a+1,R)==1) for a in range(R)]]+[[0]*R for i in range(N)]
    checks=0
    for p in range(3,E+1,2):
        if not prime(p):continue
        step=(p**U).bit_length()
        H=[[0]*R for i in range(N+1)]
        for a in range(R):
            t=s=p*a%R
            n=0;d=1
            while True:
                n=n*p+T[0][t];d*=p
                t=t*p%R
                if t==s:break
            H[0][a]=n//(d-1)
        for a in range(R):
            for i in range(1,N+1):
                t=a;n=i;v=0;b=1
                while n>0:
                    t=t*p%R;n=max(n-step,0)
                    v=v*p+T[n][t];b*=p
                H[i][a]=(v+H[0][t])//b
        if p>31:
            for w in B:
                lw=(w**U).bit_length() if w!=1 else 0
                y=[H[max((j-1)*U+1-lw,0)][w%R] for j in range(lo,hi+1)]
                if w==1:expected["top",p]=y
                for i,t in enumerate(y):expected["rough",w][i]+=t
        for i in range(N+1):
            for a in range(R):T[i][a]+=4*H[i][a]//3 if p<=31 else 2*H[i][a]
    assert data.keys()==expected.keys()
    peak=0
    for t in expected:
        for x,y in zip(data[t],expected[t]):
            assert 0<=x*ratio-y<1<<61
            peak=max(peak,x*ratio-y);checks+=1
    print("test",R,U,E,checks,"units",A,"peak",peak)
    cfg,rows=read(Path("code/receipts/lowexception_smooth_full.txt"))
    assert cfg==(15015,32,241,47,95,1<<56)
    assert sorted(a for (k,a) in rows if k=="top")==[p for p in range(37,242) if prime(p)]
    assert sorted(a for (k,a) in rows if k=="rough")==[1]+[p for p in range(251,16385) if prime(p)]
    print("full",*cfg,len(rows))
    print("one",*rows["rough",1])
if __name__=="__main__":
    assert __debug__
    verify()
