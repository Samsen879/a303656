from hashlib import sha256
from pathlib import Path
import sys
root=Path(__file__).resolve().parent/"frozen-1257"
f=root/"frozen"
s=(root/"source16.py").read_text()
for old,new in [
("2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f",
 "c68ac248422db49a5ae86529fd9b936e1ac095c6c145558dd8e8f972f0a1594a"),
("origin==(9,)+(0,)*8","origin==(7,1)+(0,)*7"),
("((a-5)%11,(5*(a-5)+3*(b-7))%11)","((a-7)%11,(5*(a-7)+3*(b-4))%11)"),
("assert L==tuple((y*a+x*b)%p for a,b in zip(V1,V2))",
 "assert L==tuple((x*a+y*b)%p for a,b in zip((0,7,2,2,8,8,5,0)+(0,)*10,(3,0,9,10,6,6,1,8)+(0,)*10))")
]:
    assert s.count(old)==1
    s=s.replace(old,new)
i=s.index("    mat=((");j=s.index("    Z=(0,)*18",i)
s=s[:i]+"""    mat=((88,88,1100,440,1298),(154,154,110,44,1243),
         (1221,1221,1166,1265,616),(704,704,451,979,462),
         (1210,1210,484,726,1210))
    assert all({e:n%p**3 for e,n in g.items() if e and n%p**3}==
               {1<<(6*j):n for j,n in zip((0,1,2,3,7),r0)}
               for g,r0 in zip(U,mat))
"""+s[j:]
i=s.index("    if x or y:\n");j=s.index("    top16.append(",i)
s=s[:i]+"    if x or y:\n        j0=next(i for i,l in enumerate(L) if l)\n        t0=r.add(Z,r.unit(18,j0),-c*pow(L[j0],-1,p)%p)\n        t0=r.add(t0,E,-8*val(G,t0,5)[0]%p)\n        assert not any(val(G,t0,5))\n        Ut=evalvec(U,t0)\n        I0={1:7,64:7,4096:5,262144:2,4398046511104:117}\n        J0={1:10,64:10,4096:5,262144:2,4398046511104:8}\n        I0[0]=-sum(t0[j]*v for j,v in zip((0,1,2,3,7),(7,7,5,2,117)))\n        J0[0]=-sum(t0[j]*v for j,v in zip((0,1,2,3,7),(10,10,5,2,8)))\n        D0={}\n        for row,w in [(U[1],1),(U[2],1),(U[3],2),(I0,-p*88),(J0,-p*p*22)]:\n            for ee,rr in row.items():D0[ee]=D0.get(ee,0)+w*rr\n        D0[0]=D0.get(0,0)-Ut[1]-Ut[2]-2*Ut[3]\n        assert all(v%p**3==0 for v in D0.values())\n        gg={ee:(rr//p**3+7*I0.get(ee,0)+5*J0.get(ee,0))%p for ee,rr in D0.items()}\n        assert set(I0)|set(J0) <= set(gg)\n        assert not any(((ee>>(6*17))&63) and rr for ee,rr in gg.items())\n        Y=list({1<<(6*j):1} for j in range(18))\n        Y[4]={0:-c*pow(L[4],-1,p)%p, **{1<<(6*j):-L[j]*pow(L[4],-1,p)%p for j in range(18) if j!=4 and L[j]}}\n        ff=substitute((gg,),Y)[0]\n\n        assert not any(rr%p for rr in ff.values()), q\n        sheets.add(q)\n        print(\"SHEET\",q[:3],ab,{},flush=True)\n"+s[j:]

s=s.replace("        assert out==tuple({0:c} if c else {} for c in (1,9,1,0,3,8))","")
s=s.replace('r.digest(sorted((q,ab,c) for q,c,ab in new15))=="e51fc12edcf6bb9bdff06a2705481d34c2eb26309dd7106bbd23ebfea4fffb3b"',
            'r.digest([(q,c) for q,c,_ in new15])=="9a41037421b03952dfbe00be0f20c6e4b0b00691939c2caa3ff82d743ab909fd"')
s=s.replace("ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a",
            "ff4a3b1c68e1e562136a7c3ef76687855d0023122482ec5f95abea7c487fe107")
s=s.replace("868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2e40725a16fed6b10",
            "6246188d276db15cdf740ac873e2a89061ac9e2e099b464e8d39ff615c0a98b4")
import re
s,n=re.subn(r'(assert r\.digest\(M\)==")[0-9a-f]+',
             r'\g<1>6246188d276db15cdf740ac873e2a89061ac9e2e099b464e8d39ff615c0a98b4',s)
assert n==1
sys.argv=["second-chart",*[str(f/n) for n in (
    "family16_child.py","raw_k51.py","replay9_p16.py","replay9_p15.py","771")],
    "--representatives-only"]
exec(compile(s,"<second-chart selected replay>","exec"),{})
