from replay import gates, power, mul, R, M, t, prod
for p,ds,b,o,rows in gates:
    d=prod(ds)
    g=power(M,p)
    initial=state=power(R,p)
    roots={8:[],9:[]}
    for j in range(d):
        z=(2*state[0]*state[1])%p
        h=(500*z**4+180*z*z)%p
        for j0 in roots:
            if (h+j0)%p==0:
                roots[j0].append(j)
        state=mul(g,state,p)
        assert state!=initial or j+1==d
    assert {o:[x[0] for x in rows],17-o:[]}==roots

def passes(k,p,o):
    v,q=0,p
    while (t(k,q)+o)%q==0:
        v+=1
        q*=p
    return v%2==0

assert [k for k in range(206) if all(passes(k,p,o) for p,_,_,o,_ in gates)]==[205]
print("PASS direct seven orbits and independent least-index enumeration")
