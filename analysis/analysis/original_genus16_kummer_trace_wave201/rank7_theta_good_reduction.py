"""Exact finite Jacobian character and 2-primary order constraints."""
import rank7_theta_trace_corestriction as c

ps = (29,37)
factors = {
    29: [(24,1),(22,19,1),(15,15,9,27,1),(9,22,20,1,26,4,22,1),
         (27,1,3,10,24,26,27,21,7,1,4,19,25,8,20,6,14,17,10,1)],
    37: [(14,1),(23,1),(24,1),(27,1),(36,1),(13,0,1),(28,1,3,18,1),
         (17,8,16,30,33,1),(5,28,30,25,6,26,21,1),
         (34,31,29,1,33,3,22,1,24,19,1)],
}
# Obtained by hyperellcharpoly; see the self-contained GP input in this folder.
counts={29:211625269628628265701120,37:11206447986102837091433472}
expect={
    29: (20,[3,15,30,30,12],8,12,32),
    37: (423,[504,114,68,33,1011,507,951,753,881,464],256,84,4),
}

def product(polys,p):
    z=[1]
    for h in polys:
        z=c.trim(c.mul(z,h),p)
    return z

def character(a,b,p):
    value=c.power(a,(p**(len(b)-1)-1)//2,b,p)
    assert value in ([1],[p-1])
    return int(value==[p-1])

F=c.mul(c.g,c.J)
for p in ps:
    fs=factors[p]
    a=-F[0]%p
    assert a and p%4==1
    f=[-F[33-i]*pow(a,32-i,p)%p for i in range(34)]
    assert f==product(fs,p)
    assert len(set(fs))==len(fs)
    assert all(c.degrees(b,p)==[len(b)-1] for b in fs)

    # Degree-zero class of the full branch fiber of fs[j], based at infinity.
    # At that factor use the complementary factor. Signs are squares here.
    words=[]
    for j,b in enumerate(fs):
        comp=product(fs[:j]+fs[j+1:],p)
        words.append(sum(character(comp if i==j else b,h,p)<<i
                         for i,h in enumerate(fs)))
    target=sum(character([0,1],h,p)<<i for i,h in enumerate(fs))
    image={0}
    for w in words:
        image|={u^w for u in image}
    assert target not in image

    m=min((m for m in range(1<<len(fs))
           if (m&target).bit_count()%2 and
           not any((m&w).bit_count()%2 for w in words)),
          key=lambda m:(m.bit_count(),m))
    r=len(fs)-1
    assert len(image)==1<<(r-1)
    n=counts[p]
    two=n&-n
    top=two//(1<<(r-1))
    assert top>=4
    assert (target,words,len(image),m,top)==expect[p]
    print(p, "word",target,"torsion words",words,
          "annihilator mask",m,"forced 2-part",top)

assert counts[29]%512==256 and counts[37]%2048==1024