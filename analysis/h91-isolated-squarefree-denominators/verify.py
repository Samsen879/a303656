from math import gcd, isqrt

w=145136801226917022041956472894336429954
A,B=39480499,2496966
assert A*A-250*B*B==1
seeds={1:[(1,0)],6:[(16,1)],26:[(174,11)],31:[(1091,69)],39:[(17,1),(2767,175)],41:[(1929,122)],
       71:[(111,7)],74:[(18,1)],79:[(427,27)],86:[(1344,85)],89:[(33,2)],106:[(16934,1071)]}
filters={1:(59,103),6:(7,103),26:(7,59),31:(7,59),39:(19,41),41:(37,),71:(71,),74:(103,131),
         79:(37,241),86:(7,103),89:(59,103),106:(19,)}
def F(d,a,b):
    z=a*b+w*d
    return 11*z*z+(200*b*b+36*d)*z-16*d*d
def orbit(d,a,b,p):
    i=0; x,y=a%p,b%p; start=(x,y)
    qr={j*j%p for j in range(p)}; ok=set()
    while True:
        if F(d,x,y)%p in qr: ok.add(i)
        i+=1
        x,y=(A*x+250*B*y)%p,(B*x+A*y)%p
        if (x,y)==start: return i,ok
        assert i<p*p+1
for d in range(1,107):
    if any(d%(q*q)==0 for q in range(2,isqrt(d)+1)): continue
    ps=[]
    for b in range(isqrt((A-1)*d//500)+1):
        x=250*b*b+d;a=isqrt(x)
        if a*a==x and gcd(a,b)==1: ps.append((a,b))
    assert ps==seeds.get(d,[]),(d,ps)
    for a,b in ps:
        for s in set((b,-b)):
            x=[orbit(d,a,s,p) for p in filters[d]]
            if len(x)==1: assert not x[0][1]
            else:
                g=gcd(x[0][0],x[1][0])
                assert not ({i%g for i in x[0][1]}&{i%g for i in x[1][1]})
assert len(seeds)==12
a,b=587981808231016,37187234735087
assert a*a-250*b*b==6 and gcd(a,b)==1
assert (F(6,a,b)%59,F(6,a,b)%103)==(21,23)
assert 27*27%59==21 and 34*34%103==23
assert [x for x in range(71) if (x*x-250)%71==0]==[26,45]
assert {(2750+200*x)%71 for x in (26,45)}=={69,35}
assert all(pow(x,35,71)==70 for x in (69,35))
print("All 12 nonempty squarefree cases to 106 and all denominators divisible by 71 pass the exclusion replays.")
