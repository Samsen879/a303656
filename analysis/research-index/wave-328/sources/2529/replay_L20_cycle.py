import sys
from hashlib import sha256
from pathlib import Path

RANK="dc6e8853c16b259d6991399e4e6401c7522485ff5f6d58c168019becc5ecd7b5"
PREFIX="b1061baa1466e2697d5c03df05b25e8c26568bcaa9508de67e8989033325aef2"
BASE="c6faad4ba07aff12b5ceef830da1b89fee2f88cb0dc936b2f4165b8acb56f482"
def pin(blob, digest):
    assert sha256(blob).hexdigest()==digest
    return blob.decode()

def swap(s, old, new):
    assert s.count(old)==1,old
    return s.replace(old,new,1)

def replay(ranked, prior, base, root, stage):
    r=pin(ranked,RANK)
    p=pin(prior,PREFIX)
    b=pin(base,BASE)
    rank_env={"__name__":"audit"}
    exec(compile(r,"<pinned ranked>","exec"),rank_env)
    edits=(
        ("r(F(3,2)*(M*(1/a+1/b)+F(3,8)*T/b**2))",
         "r(F(1207107,10**6)*(M*(1/a+1/b)+F(3,8)*T/b**2))"),
        ("r(F(3,4)*Phi)","r(F(1207107,2*10**6)*Phi)"),
    )
    code="".join(f"    raw=edit(raw,{x!r},{y!r})\n" for x,y in edits)
    mark="    raw=edit(raw,"
    b=swap(b,mark,code+mark)
    b=b.encode()
    p=swap(p,BASE,sha256(b).hexdigest())
    p=swap(p,"165482743661983233,165450625939344202",
           "146404330730609780,146372213007970750")
    env={"__name__":"audit"}
    exec(compile(p,"<pinned prefix>","exec"),env)
    env["order"]=rank_env["profile"]
    env["replay"](b,root,"order",stage)

from fractions import Fraction as F
K = F(1207107,10**6)
assert (2*K-1)**2 > 2
def cycle(d,b):
    n,e=d,0
    while n%b==0:
        n//=b
        e+=1
    x=pow(b,e,d)
    orbit=[x]
    y=b*x%d
    while y!=x:
        orbit.append(y)
        y=b*y%d
    return e,orbit

def control(limit=64):
    best=F(0); fixture=(); hits=0
    def cases(k):
        return sorted(set(range(1,min(k,8)+1)) | {max(1,k//2),max(1,k-1),k,k+1,2*k-1})
    def counts(orbit,L):
        r=L%len(orbit)
        q=L//len(orbit)
        return [q+(i<r) for i in range(len(orbit))]
    def conv(d,A,B,wa,wb):
        out=[0]*d
        for a,x in zip(A,wa):
            if x:
                for b,y in zip(B,wb):
                    if y:
                        out[(a+b)%d]+=x*y
        return out
    def check_mix(d,b,e,A,L,w):
        if e==0:
            return
        k=len(A)
        mu=[0]*d
        for i in range(e+L):
            mu[pow(b,i,d)] += 1
        assert len({pow(b,i,d) for i in range(e)})==e
        assert all(mu[x]==v for x,v in zip(A,w))
        actual=sum(F(x*x,(e+L)**2) for x in mu)-F(2*L,(e+L)*k)+F(1,k)
        D=(F(sum(x*x for x in w),L*L)-F(1,k))*F(L*L,(L+e)**2)
        assert actual==D+F(e*e,(e+L)**2)*(F(1,e)+F(1,k))
    for d in range(2,limit+1):
        e,A=cycle(d,3)
        f,B=cycle(d,5)
        a,b=len(A),len(B)
        Q=conv(d,A,B,[1]*a,[1]*b)
        for L in cases(a):
            w=counts(A,L)
            check_mix(d,3,e,A,L,w)
            x=F(sum(u*u for u in w),L*L)-F(1,a)
            for M in cases(b):
                v=counts(B,M)
                check_mix(d,5,f,B,M,v)
                y=F(sum(u*u for u in v),M*M)-F(1,b)
                P=conv(d,A,B,w,v)
                D=F(sum((p*a*b-q*L*M)**2 for p,q in zip(P,Q)),(L*M*a*b)**2)
                assert D<=K*(x+y)
                hits+=1
                if x+y and D/(x+y)>best:
                    best=D/(x+y)
                    fixture=(d,L,M,e,f,a,b)
    print("native cycle cases",hits,"maximum",best,fixture,flush=True)

if __name__=="__main__":
    if sys.argv[1:]==["--controls"]:
        control()
    else:
        stage=sys.argv[5] if len(sys.argv)>5 else "full"
        replay(*(Path(arg).read_bytes() for arg in sys.argv[1:4]),
               Path(sys.argv[4]).resolve(),stage)
