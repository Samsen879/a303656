from pathlib import Path
src=Path("p16.py").read_text().split("\ndef sub(e):",1)[0]
for old,new in [
    ("p, m = 11, 11**16","p, m = 11, 11**17"),
    ("raw((1,47,9,0),v,16)","raw((1,47,9,0),v,17)"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)
exec(compile(src,"<frozen evaluator>","exec"))

v=(993464750318,333888775,62350240,12210410,1130643233)
assert all(any((a-b)%p**4 for a,b in zip(v,w)) for w in A)
assert not any(c%p**16 for c in out(v,True)[2])

def nodes(n):
    return sorted((e for e in product(range(3),repeat=n) if sum(e)<=2),
                  key=lambda e:(sum(e),e))

B={}
for e in nodes(5):
    f=list(out(tuple(x+p**4*t for x,t in zip(v,e))))
    for h in product(*(range(t+1) for t in e)):
        if h!=e:
            w=prod(comb(t,u) for t,u in zip(e,h))
            f=[x-w*y for x,y in zip(f,B[h])]
    B[e]=tuple(x%m for x in f)
assert len(B)==21

def value(z):
    return tuple(sum(f[j]*prod(comb(t,k) for t,k in zip(z,e))
                     for e,f in B.items())%m for j in range(6))

for e,f in B.items():
    assert f[0]%p**9==0 and (f[1]-6*p*f[0])%p**11==0
    assert f[2]%p**14==0 and (f[3]-7*p*f[2])%p**16==0
    if sum(e)!=1:
        assert f[0]%p**10==0 and (f[1]-6*p*f[0])%p**12==0

for j in range(5):
    e=tuple(int(i==j) for i in range(5))
    f=B[e]
    assert f[0]//p**9%p==(5,5,3,7,10)[j]
    assert ((f[1]-6*p*f[0])%m)//p**11%p==(6,6,8,4,8)[j]

for a,b,c in nodes(3):
    f=value(((-a+6*b+3*c)%p,a,b,c,0))
    g=a+b+2*c
    assert f[2]//p**14%p==4*g*(g+2)%p
    assert ((f[3]-7*p*f[2])%m)//p**16==(2+9*g+6*g*g)%p

for y,r,w in [
    (0,2,(2014385238081,333888775,62350240,21068215,8828075778)),
    (9,8,(4047480295129,333888775,62350240,17188350,19110215822)),
]:
    assert all((a-b)%p**4==0 for a,b in zip(v,w))
    z=tuple((b-a)//p**4 for a,b in zip(v,w))
    assert (z[1]+z[2]+2*z[3])%p==y
    _,x,ff=out(w,True)
    assert [(i,c) for i,c in enumerate(ff) if c]==[(29,r*p**16)]
    cols=[tuple((a-b)%m//p**16 for a,b in
                zip(original(x[:i]+(x[i]+p**16,)+x[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**16 for c in ff])),33).rank==28
    print(y,r,sha256(repr(x).encode()).hexdigest())

for g in range(11):
    P=4*g*(g+2)
    Q=2+9*g+6*g*g
    assert (P-6*(g+10)*(Q-7*P))%11==1
