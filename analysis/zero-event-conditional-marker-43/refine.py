from hashlib import sha256
from pathlib import Path
import sys

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1"
)
src = raw.decode("utf-8")

def replace(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

replace("def cert_linear(T,M,d,b,m):", """def sharp_inverse(V,ell):
    assert V>=0 and 0<ell<=1
    return 1+V/(ell*(1+V/(1-ell))) if ell<1 else F(1)
def marker_inverse(V,ell,H,n):
    if ell==1:
        return F(1)
    b=1+V/(1-ell)
    p=43
    den=(p-1)*n*b.denominator
    num=[max(0,p*(n-int(h))*b.denominator-(p-1)*n*b.numerator) for h in H]
    assert sum(map(int,H))==n
    cut=(1-ell/b)/(ell*b*b)*F(sum(v*v for v in num),p*den*den)
    ans=sharp_inverse(V,ell)-cut
    assert ans>=1
    return ans
def up_score(x):
    return (R*x.numerator+x.denominator-1)//x.denominator
def envelope(m,J):
    A=1+alpha
    k=beta/A
    U=F(7,4)*m
    c=(U-m)/(U*J-1)
    assert 0<c<=m<U and m*J>=1
    v=(U-m)/(U-c)
    f=lambda s: (alpha+beta/s)/(1+alpha+beta/s)
    return v*f(c)+(1-v)*f(U)
def cert_linear(T,M,d,b,m):""")

replace("    q=np.zeros((len(T),4),dtype=np.int64)", """    assert pow(3,2*21,43)==pow(5,18*7,43)==1
    H43=TT.astype(np.int32)@np.array([
        np.bincount(lat[u,::5,0],minlength=43) for u in range(21)
    ],dtype=np.int32)
    q=np.zeros((len(T),8),dtype=np.int64)""")

replace("""        q[good[j]]=[rounded(alpha+beta*K5*d0*F(1575,k)*(1+v/ell),t!=1)
                    for t,v in enumerate((old,min(a,old),min(b,old),b))]""",
"""        first=[rounded(alpha+beta*K5*d0*F(1575,k)*(1+v/ell),t!=1)
               for t,v in enumerate((old,min(a,old),min(b,old),b))]
        m=F(k,1575)/d0
        V=min(b,old)
        J0=K5*(1+V/ell)/m
        J1=K5*sharp_inverse(V,ell)/m
        extra=[rounded(alpha+beta*J1),up_score(envelope(m,J0)),up_score(envelope(m,J1))]
        assert all(v<=first[2] for v in extra) and extra[2]<=min(extra[:2])
        J2=K5*marker_inverse(V,ell,H43[j],7*k)/m
        final=up_score(envelope(m,J2))
        assert J2<=J1 and final<=extra[2]
        q[good[j]]=first+extra+[final]""")

replace("vals=[0]*4", "vals=[0]*8")
replace("for col in range(4):", "for col in range(8):")
replace("        assert frac==(", "        if col<4: assert frac==(")
assert sha256(src.encode()).hexdigest() == (
    "087f37b95ef38f88c489b0ec98fa5ffc38dfbd47c3e87722ef9c227e67788115"
)
exec(compile(src, "refined_367_replay.py", "exec"))
