"""Exact Wave 36 verification from declared fixed inputs."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import base64
import json
import re
import runpy
import zlib

ROOT=Path(__file__).resolve().parent
D=ROOT/'sources/1092'
P=11
K53=(3,4,1,4,5)
CENTER=[245,136,23,4,5]

def require(t,msg):
    if not t:
        raise ValueError(msg)

def js(x):
    return json.dumps(x,separators=(',',':'))

def sha(x):
    return sha256((js(x)+'\n').encode()).hexdigest()

def emit(label,value):
    print(label,json.dumps(value,default=str,sort_keys=True))

def rational_inverse(M):
    # Exact inversion by choosing a nonzero pivot in every column.
    A=[[F(x) for x in row]+[F(i==j) for j in range(len(M))] for i,row in enumerate(M)]
    width=len(A)
    for k in range(width):
        r=next(r for r in range(k,width) if A[r][k])
        A[r],A[k]=A[k],A[r]
        div=A[k][k]
        A[k]=[x/div for x in A[k]]
        for i,r0 in enumerate(A):
            if i!=k:
                A[i]=[x-r0[k]*y for x,y in zip(r0,A[k])]
    return [row[width:] for row in A]

def qr():
    C,U,W=20186395111860173428050,696150,156026934144900
    K=C-U*(127*103*131*151+1)//2
    def log_bounds(n,d):
        q=F(n-d,n+d)
        lo=sum((2*q**(2*j+1)/ (2*j+1) for j in range(96)),F(0))
        return lo,lo+2*q**193/(193*(1-q*q))
    l2,u2=log_bounds(2,1)
    a3,b3=log_bounds(3,2)
    a5,b5=log_bounds(5,4)
    ls=(l2+a3,2*l2+a5)
    us=(u2+b3,2*u2+b5)
    e=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),
       (0,U//2),(K//2,0),(0,(U+W)//2))
    exp=[(sum(e[j][0] for j in ix),sum(e[j][1] for j in ix))
         for ix in combinations_with_replacement(range(len(e)),6)]
    v=sorted((a*ls[0]+b*ls[1],a*us[0]+b*us[1]) for a,b in exp)
    require(len(v)==924 and all(y[0]-x[1]>38000*u2 for x,y in zip(v,v[1:])),'independent rational log spacing')

    lines=(ROOT/'sources/1090/basis-rounded.out').read_text().splitlines()
    require(lines[-1]=='det=5^170000' and len(lines)==11,'archive shape only')
    M=[list(map(int,row.split())) for row in lines[:-1]]
    inv=rational_inverse(M)
    require(all(sum(a*b for a,b in zip(M[i],col))==int(i==j)
                for j,col in enumerate(zip(*inv)) for i in range(10)),'exact rational inverse check')
    bound=max(sum(map(abs,row)) for row in inv)
    require(bound<F(1,2**400) and bound/(1-10*bound)<1,'perturbation protects exact basis exclusion')
    T=(U+W)//2+2*36800+170000+2
    require(170000<U//2 and 2*36800<min(U//2,W//2)
            and T==78013467664127<C//2,'low-valuation degeneration and strict range')
    for u in range(-4,5):
        for w in range(-4,5):
            require((u,w)==(0,0) or sum(a!=0 for a in (u+w,u,w))>=2,'pencil rank control')
    actual=(754,730,34)
    residues=((1,6),(6,5),(26,-9))
    require([h+x*x+y*y for h,(x,y) in zip(actual,residues)]==[791]*3
            and actual[0]<791<=2*actual[0],'small same-real integer positive')
    emit('qr',dict(spaced=924,rounded_inverse_lt_pow2_minus400=True,
                   degree_bound=3,coefficient_exponent=18000,depth=170000,
                   valuation_upper_exclusive=T,positive_n=791))

def ident(a,q):
    return tuple(map(tuple,a)),tuple(q)

def decode(path,name):
    line,=[s.split()[1] for s in path.read_text().splitlines() if s.startswith(name+' ')]
    return json.loads(zlib.decompress(base64.b64decode(line,validate=True)))

def k53():
    rows,records,coord=[],[],[]
    for j,(count,mass) in enumerate(zip((33,33,55,55,33,2),(3,3,15,5,3,2))):
        f=D/f'k53_g{j}.out'
        r=sorted(decode(f,'LEDGER64'))
        records+=decode(f,'SCREENS64')
        txt=f.read_text().splitlines()
        coord.extend(s[6:] for s in txt if s.startswith('COORD '))
        witness,=[s.split() for s in txt if s.startswith('K51 ')]
        require(len(r)==count and sum(v[-2] for v in r)*P**23==mass*P**36 and
                witness==['K51',str(j),str(count),str(mass*P**36),sha(r),sha([v[:3] for v in r])],
                'each fixed batch summary and count')
        rows+=r
    for i in (2,3):
        actual=(ROOT/f'receipts/k53-staged-{i}.stdout').read_text().splitlines()
        require(len(actual)==2 and actual==(D/f'k53_g{i}.out').read_text().splitlines()[:2],
                'new actual cache and COORD match')
    rows.sort()
    lookup={ident(r[0],r[1]):r for r in rows}
    require(len(lookup)==len(rows)==211 and all(v[0][0]==CENTER for v in rows),'full chart identity')
    require(sha([v[:3] for v in rows])=='d62f6b652a07b74ec0fa7afe2d015d25e4a41384f93820b11cd7130cfb1345ef'
            and sha(rows)=='ec9765794fb7854517791db7d1166253065cc008a62175833600415f9ebe4bab','full ledger')
    require(Counter((v[3][-1],v[-2]//P**11) for v in rows)=={(11,11):33,(121,11):165,(121,121):11,(1331,121):2}
            and sum(v[-2] for v in rows)*P**23==31*P**36,'field weight counts')
    old=Counter()
    for s in (ROOT/'inputs/p13-classes.out').read_text().splitlines():
        prefix=f'CLASS {K53} '
        if s.startswith(prefix):
            expr,n=s[len(prefix):].rsplit(' ',1)
            old[literal_eval(expr)[-2]]+=int(n)
    require(old=={():1010,((8,121),):176,((9,11),):33,((8,1331),):2},'#972 fixed p13 categories')

    groups=defaultdict(list)
    keys=set()
    for anc,u,W,L,cov,c0 in records:
        a,b=ident(anc,u)
        require((a,b) not in keys and (a,b) in lookup and lookup[a,b][3][-1]==121,'screen coverage by actual address')
        keys.add((a,b))
        require(len(W)==2 and len(W[0])==len(W[1])==11 and
                any((a*d-b*c)%P for (a,b),(c,d) in combinations(zip(*W),2)),'independent rank-two quotient')
        require(cov==[(L[0]*a+L[1]*b)%P for a,b in zip(*W)],'ambient covector match')
        vals=Counter((c0+L[0]*i+L[1]*j)%P for i,j in product(range(P),repeat=2))
        require(vals[0]*P**11==lookup[a,b][-2],'screen to count')
        groups[a].append((u,W,L,cov,c0))
    require(len(keys)==176 and len(groups)==16,'exact m8 ancestry')

    special={(9,6),(80,12),(94,0)}
    atlas=[]
    examples={}
    for a,g in sorted(groups.items()):
        require(len(g)==11 and len({js(t[1:4]) for t in g})==1,'shared within ancestor')
        tag=(a[2][0],a[-1][0])
        W,L,cov=g[0][1:4]
        def slot(u):
            if tag in special:
                return (u[1]+u[2])%P
            return u[0 if tag==(101,6) else 1]%P
        bins={slot(u):c for u,*_,c in g}
        require(len(bins)==11,'chosen chart index')
        a0=bins[0]
        a2=(bins[2]-2*bins[1]+a0)*pow(2,-1,P)%P
        a1=(bins[1]-a0-a2)%P
        require(all((a0+a1*t+a2*t*t)%P==c for t,c in bins.items()),'Newton independent quadratic fit')
        if tag in special:
            witnesses=[]
            for i in range(9):
                found=next(((u,v,c,d) for (u,*_,c),(v,*_,d) in combinations(g,2)
                            if u[i]%P==v[i]%P and c!=d),None)
                require(len({u[i]%P for u,*_ in g})<11,'no single coordinate serves as index')
                if tag in ((9,6),(94,0)):
                    require(found is not None,'no single-coordinate intercept factorization')
                witnesses.append(found)
            examples[str(tag)]=witnesses
        require(bool(any(L))==(tag!=(55,10)) and (any(L) or (a0,a1,a2)==(0,0,0)),'one flat exception')
        # Independently verify L'=L M^-1 on every quotient point under a nontrivial basis.
        Lp=(L[0],(L[1]-3*L[0])*pow(2,-1,P)%P)
        require(all((L[0]*x+L[1]*y-Lp[0]*(x+3*y)-Lp[1]*(2*y))%P==0
                    for x,y in product(range(P),repeat=2)), 'invariant screen with changed quotient basis')
        atlas.append((a,W,L,cov,(a0,a1,a2)))
    require(sha(atlas)=='aca8844fa597fcd28d21f78e8bbf898331410bed0e9337422eca4cf3dde264ef','full atlas')
    carry=[]
    for line in coord:
        a,q,old,other,first,other_digits,L,L1=map(literal_eval,re.findall(r'\(\(.*?\)\)|\([^()]*\)',line))
        R,C,J,z=first
        require(first[-1]==other_digits[-1]==(C-R*J)%P and J==other_digits[2]==0,
                'fixed recorded reps yield same corrected screen')
        if (a[2][0],a[-1][0]) in ((30,10),(30,15)):
            k=-C*pow(R,-1,P)%P
            v=((C+k*R)%P,(J+k)%P)
            require(v[0]==0 and -R*v[1]%P==z!=0,'literal bare-constant veto failure')
            carry.append((R,C,J,z,k))
    require(sorted(carry)==[(1,5,0,5,6),(7,9,0,9,5)],'two actual equivalent-screen countercontrols')
    emit('k53',dict(charts=211,m8=176,ancestors=16,p14=31*11**36,renormalized_carry=carry,
                    no_single_slot=list(examples),atlas=sha(atlas)))
    proof=runpy.run_path(str(ROOT/'inputs/raw-stack/cross.py'))
    raw,F_,closure,env=proof['chart'](14)
    a=(1,47,9,0)
    anchor=proof['head'](a,closure,env,14)
    out=[]
    for v,expected in [((13570074752,568256517,105878356,20897331,809671),((14,10),(15,5),(28,9))),
                       ((4236399042912,6733549794,1254682848,247566026,9525059),()),
                       ((19063968047,123170139,22883576,4515328,304254),((14,2),(15,9),(28,5))),
                       ((1461970322552,3921735723,728670526,143713486,9642550),())]:
        x,c=proof['probe'](raw,F_,a,v,14,(0,1),expected)
        require(x[0]==1 and proof['key_from_physical'](x,anchor,closure['fc'])==K53,'original physical key')
        out.append(c)
    emit('k53 raw',out)
    return dict(atlas=atlas,collision_witnesses=examples)

def main():
    for entry in json.loads((ROOT/'source-map.json').read_text()):
        b=(ROOT/entry['file']).read_bytes()
        require(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==entry['blob'],entry['file'])
    for name,hex_ in json.loads((ROOT/'manifest.json').read_text()).items():
        require(sha256((ROOT/name).read_bytes()).hexdigest()==hex_,name)
    runpy.run_path(str(ROOT/'geometry.py'))['main']()
    qr()
    atlas=k53()
    if (ROOT/'atlas.json').exists():
        require(json.loads(js(atlas))==json.loads((ROOT/'atlas.json').read_text()),'saved countercontrol witnesses')

if __name__=='__main__':
    main()
