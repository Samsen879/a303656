from pathlib import Path
src=Path("p16.py").read_text().split("\ndef sub(e):",1)[0]
for old,new in [
    ("p, m = 11, 11**16","p, m = 11, 11**17"),
    ("raw((1,47,9,0),v,16)","raw((1,47,9,0),v,17)"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)
exec(compile(src,"<frozen evaluator>","exec"))

# 前三列是 q 的非零槽，其余槽均为零。
data="""
27 22 9 993464750318 333888775 62350240 12210410 1130643233
30 27 10 623285479340 2518695146 470319527 92056616 21943759095
1 1 0 1856442614825 1080363427 201737763 39482358 2741883952
10 15 3 1903105612756 1446737028 270149469 52881777 1668743906
29 18 9 2163777418480 2236396580 417608176 81729992 3503254551
32 29 10 380996746115 2541459360 474570257 92889338 10664256828
21 14 6 1142737042707 234161785 43728582 8560203 301439550
21 18 6 2659104371623 259950757 48542930 9507391 602631540
34 23 10 3277368760068 2512645630 469192291 91827684 21885297582
19 14 5 405638362961 1283904908 239746888 46923616 4573917606
5 0 0 1585713818960 1519972762 283827672 55543293 4990520606
23 18 6 462416184919 696137607 129992870 25445995 1437555861
19 13 4 1120288415341 1910753394 356798779 69829884 12495312197
16 16 3 2861596391793 1269634894 237080532 46406220 4067231195
38 21 10 2917579018086 1240539234 231653077 45333918 3753638278
29 16 7 1648377479613 2424300747 452695998 88593838 2791313299
33 19 8 298261716782 764293398 142722433 27930730 2582070782
30 24 7 1098877105245 562386506 105017744 20560136 1247839114
34 21 8 1914609713166 995281309 185854577 36373626 3994277754
22 15 4 414629441596 2364769594 441577671 86421646 15025640360
27 22 9 142105268664 803940016 150126786 29402090 2008124948
27 22 9 1216156097999 993716658 185560668 36325952 2892368143
27 22 9 780818130275 2804264705 523648220 102492140 22587336194
"""

def nodes(n):
    return sorted((e for e in product(range(3),repeat=n) if sum(e)<=2),
                  key=lambda e:(sum(e),e))

def key(v):
    return tuple(t%p**4 for t in v)

keys={key(v) for v in A}
assert len(keys)==11
ledger=[]
for line in data.strip().splitlines():
    row=tuple(map(int,line.split()))
    q,v=row[:3],row[3:]
    i,j,l=q
    al,be=(8*i+7*j+6*l)%p,(5*j+l)%p
    x,y=(al-5)%p,(5*(al-5)+3*(be-7))%p
    assert (x or y) and x*y==0
    assert key(v) not in keys
    keys.add(key(v))
    assert not any(c%p**16 for c in out(v,True)[2])

    B={}
    for e in nodes(5):
        f=list(out(tuple(o+p**4*t for o,t in zip(v,e))))
        for h in product(*(range(t+1) for t in e)):
            if h!=e:
                w=prod(comb(t,u) for t,u in zip(e,h))
                f=[r-w*s for r,s in zip(f,B[h])]
        B[e]=tuple(r%m for r in f)
    assert len(B)==21

    for e,f in B.items():
        assert f[0]%p**9==0 and (f[1]-6*p*f[0])%p**11==0
        assert f[2]%p**14==0 and (f[3]-7*p*f[2])%p**16==0
        if sum(e)!=1:
            assert f[0]%p**10==0 and (f[1]-6*p*f[0])%p**12==0

    for j in range(5):
        f=B[tuple(int(i==j) for i in range(5))]
        assert f[0]//p**9%p==(5,5,3,7,10)[j]
        assert ((f[1]-6*p*f[0])%m)//p**11%p==(6,6,8,4,8)[j]

    R=(0,(8*x+6*y)%p,4)
    S=((2*x*x+10*y*y)%p,(9*x+3*y)%p,6)
    for a,b,c in nodes(3):
        z=((-a+6*b+3*c)%p,a,b,c,0)
        f=tuple(sum(B[e][j]*prod(comb(t,u) for t,u in zip(z,e))
                    for e in B)%m for j in range(6))
        g=a+b+2*c
        assert f[2]//p**14%p==sum(r*g**j for j,r in enumerate(R))%p
        assert ((f[3]-7*p*f[2])%m)//p**16==sum(
            r*g**j for j,r in enumerate(S))%p
    ledger.append((q,(x,y),key(v),R,S))

assert len(ledger)==23 and len(keys)==34
assert len({xy for _,xy,*_ in ledger[:20]})==20
print(sha256(repr(sorted(ledger)).encode()).hexdigest())
