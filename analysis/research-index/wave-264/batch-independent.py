"""Independent read-only verification of the updated literal M3 batch."""
from ast import Assign,Name,literal_eval,parse
from base64 import b64decode
from gzip import decompress
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources/2212-batch"


def constants(path,*names):
    nodes=parse((SRC/path).read_text()).body
    data={n.targets[0].id:literal_eval(n.value) for n in nodes
          if isinstance(n,Assign) and isinstance(n.targets[0],Name) and n.targets[0].id in names}
    assert data.keys()==set(names)
    return data


def add(P,Q,n,a):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    u,v=Q
    if x==u and (v+y)%n==0:
        return None
    if x==u:
        assert y==v
        slope=(3*x*x+a)*pow(2*y,-1,n)%n
    else:
        slope=(v-y)*pow(u-x,-1,n)%n
    w=(slope*slope-x-u)%n
    return w,(slope*(x-w)-y)%n


def right_mul(P,k,n,a):
    acc=None
    while k:
        if k&1:
            acc=add(acc,P,n,a)
        k>>=1
        if k:
            P=add(P,P,n,a)
    return acc


def ecpp():
    item=constants("verify_batch_ecpp.py","heads","tails","p56")
    small=((item["p56"],(25603,1335637)),
           (item["tails"][0],(7487,119569)),(item["tails"][1],(5835311,)),
           (item["tails"][2],(1061377333,)))
    for n,ps in small:
        assert all(p>1 and all(p%i for i in range(2,isqrt(p)+1)) for p in ps)
        d=prod(ps)
        assert d*d>n and (n-1)%d==0 and pow(2,n-1,n)==1
        assert all(gcd(pow(2,(n-1)//p,n)-1,n)==1 for p in ps)
    raw=decompress(b64decode(b"".join((SRC/"m3_batch_ecpp.b64").read_bytes().split()),validate=True))
    assert sha256(raw).hexdigest()=="27d1b70a3793b55fe41d779e21ebb517c45ce06dde759d01572aba059be4822b"
    offset=0
    def read(size):
        nonlocal offset
        block=raw[offset:offset+size]
        assert len(block)==size
        offset+=size
        return int.from_bytes(block,"big")
    for n,tail,length in zip(item["heads"],item["tails"],(5,14,13)):
        assert read(1)==length
        for _ in range(length):
            t,s,a=(read(read(1)) for _ in range(3))
            t=t//2 if t%2==0 else -(t+1)//2
            w=(n.bit_length()+7)//8
            x,y=read(w)%n,read(w)%n
            m,rem=divmod(n+1-t,s)
            assert rem==0 and (isqrt(isqrt(n))+2)**2<m<n and t*t<4*n
            b=(y*y-x*x*x-a*x)%n
            assert gcd(n,6)==gcd(4*a**3+27*b*b,n)==1
            Q=right_mul((x,y),s,n,a)
            assert Q is not None and right_mul(Q,m,n,a) is None
            n=m
        assert n==tail
    assert offset==len(raw)==2835
    return (item["p56"],*item["heads"])


def crt_sectors():
    data=constants("verify_batch_rows.py","ps","roots")
    ps,rs=data["ps"],data["roots"]
    rows=[]
    for v in product((0,1,-1),repeat=len(ps)):
        D=prod(p for p,z in zip(ps,v) if z)
        R=sum((D//p)*pow(D//p,-1,p)*a*z
              for p,a,z in zip(ps,rs,v) if z)%D
        j=0
        for i,z in enumerate(v):
            if z:
                j=3**i+2*j+(z<0)
        rows.append((j,D,R))
    rows.sort()
    assert [j for j,_,_ in rows]==list(range(729))
    return rows


def literal_row(T,D,R,steps):
    s=isqrt(T)
    A,B=D,0
    a,b=R,1
    u,Q=-R,D
    for _ in range(steps+1):
        q=(s+u)//Q
        A,a=q*A+a,A
        B,b=q*B+b,B
        u=q*Q-u
        Q,rem=divmod(T-u*u,Q)
        assert rem==0
    assert A*A-T*B*B==(-1)**(steps+1)*D*Q and gcd(A,B)==gcd(D,B)
    return A,B,Q


def main():
    primes=ecpp()
    T,rem=divmod(3**540+5**270+7986363-3**113-5**200,441)
    assert rem==0 and T%39929==0
    r,rem=divmod(25000**2*(3**113-7986363)+8*5**70+1,9)
    assert rem==0
    orient=crt_sectors()
    for (j,i),factor in [((727,13476),primes[0]*primes[1]),
                         ((660,1527),primes[2]),((704,22784),primes[3])]:
        _,D,R=orient[j]
        A,B,Q=literal_row(T,D,R,i)
        assert gcd(A,B)==1 and gcd(r,D*Q)==D and B*(r//D)<2**40334
        assert Q%factor==0 and gcd(Q//factor,factor)==1 and factor>D
    _,D,R=orient[695]
    _,B,Q=literal_row(T,D,R,564)
    assert D==r
    F=prod((5,61,2215092667,260921361413))
    A,rem=divmod(Q,9*F)
    assert rem==0 and A.bit_length()==326 and isqrt(A)**2!=A and gcd(A,F)==1
    with TemporaryDirectory(prefix="wave264-primitive-") as tmp:
        p=Path(tmp)/"scanner"
        run(["g++","-O3","-std=c++17",str(HERE/"primitive.cpp"),"-lgmpxx","-lgmp","-o",str(p)],check=True)
        raw=f"{T} {r} 729\n"+"".join(f"{D} {R}\n" for _,D,R in orient)
        lines=run([str(p)],input=raw,text=True,capture_output=True,check=True).stdout.splitlines()
    assert lines[-1]=="counts 17177783 24 14"
    rows=[tuple(map(int,line.split())) for line in lines[:-1]]
    cap=1499578102113291259989865212847
    def surviving(bound):
        return sorted((j,i) for j,i,D,Q,ok in rows if ok and Q<D*bound**2)
    assert surviving(cap)==[(660,1527),(676,20173),(715,19836),(727,13476)]
    assert set(surviving(cap+1))-set(surviving(cap))=={(695,564)}
    print("2212 batch: independently verified 32 ECPP steps, three exact prime blocks, and 17,177,783 convergents.")
    print("2212 batch: 24 entries, 14 primitive necessary rows; cap",cap,"successor (695,564).")


if __name__=="__main__":
    main()
