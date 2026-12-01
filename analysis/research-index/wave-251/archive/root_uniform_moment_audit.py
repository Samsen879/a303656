"""Independent exact audit: dense polynomials and coupon-state recurrences.
Only pinned input data are shared with the producer; no producer imports.
"""
from fractions import Fraction as Q
from pathlib import Path
import csv,gzip,hashlib,json,sys
from math import prod
D=Path(__file__).resolve().parent/'agent_endpoint'
raw=(D/'sf35803_extension_certificate.json.gz').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540'
ledger=json.loads(gzip.decompress(raw))
R=int(sys.argv[1]) if len(sys.argv)>1 else 9
assert 1<=R<=12
KP=int(sys.argv[2]) if len(sys.argv)>2 else R
GRID=10**32
def ceilq(v): return (v.numerator+v.denominator-1)//v.denominator
def row_bound(p,q):
    return (Q(p-1,p)**R)*(1+Q(q,p)*(Q(q,q-1)**R-1))
def coupon_bound(ell,ps):
    # DP state = number of distinct freshly excluded native coordinates.
    weights=[1];den=1
    for p in ps:
        nxt=[0]*(len(weights)+1)
        for j,v in enumerate(weights):
            nxt[j]+=v*(p-ell+j)
            nxt[j+1]+=v*(ell-j)
        weights=nxt;den*=p
    assert sum(weights)==den and len(ps)<ell
    factor=prod(Q(p-1,p) for p in ps)**R*ell**R
    return factor*sum(Q(v,den*(ell-j)**R) for j,v in enumerate(weights))
def pencil_bound(C):
    ell=C['ell'];h=C['survivors_lower'];ps=C['rows']
    capacity={a['p']:a['nonzero_max'] for a in C['mixed']}
    poly=[1];den=1
    for p in ps:
        v=[0]*(ell+1)
        if p in capacity:
            m=capacity[p]; assert 1<=m<=ell
            v[0]+=p*m-m-ell*ell+ell
            v[m]+=ell*ell-ell
            v[ell]+=m
            unit=p*m
        else:
            v[0]=p-ell;v[ell]=ell;unit=p
        assert min(v)>=0 and sum(v)==unit
        assert sum(j*a for j,a in enumerate(v))*p==ell*ell*unit
        nxt=[0]*(len(poly)+ell)
        for j,a in enumerate(poly):
            if a:
                for k,b in enumerate(v):
                    if b: nxt[j+k]+=a*b
        poly=nxt;den*=unit
    assert sum(poly)==den
    moment=Q(0)
    for j,a in enumerate(poly):
        if not a: continue
        if j<=ell*ell-h: term=Q(1,(ell*ell-j)**R)
        else: term=Q(h+R*(j-ell*ell+h),h**(R+1))
        moment+=a*term
    factor=prod(Q(p-1,p) for p in ps)**R*ell**(2*R)*moment/den
    assert factor>=1
    return factor

old=GRID;grouped=GRID;seed=[];blocks=[];normal_groups=0
for move in reversed(ledger['moves']):
    inert=sorted(p for p in move['rows'] if p%4==3)
    if not inert: continue
    if len(seed)<5:
        assert len(inert)==1 and 'block' not in move
        seed+=inert
        continue
    if 'block' in move:
        v=pencil_bound(move['certificate']); blocks.append([move['certificate']['ell'],str(ceilq(v*GRID))])
        old=ceilq(old*v);grouped=ceilq(grouped*v)
    else:
        ell=move['ell'];assert len(inert)<ell
        for j,p in enumerate(inert): old=ceilq(old*row_bound(p,ell-j))
        grouped=ceilq(grouped*coupon_bound(ell,inert));normal_groups+=1
assert seed==[7,19,31,11,71]
minimum=Q(1095*3220063,1575*2268000)
M_old=Q(old,GRID)/minimum**R
M_group=Q(grouped,GRID)/minimum**R
if R==9: assert M_old<125

# Rebuild each frozen serialized histogram independently and retain the joint kappa.
tables=[[] for _ in range(216)];summed=0;mass=0
with (D/'winner_bitset.csv').open() as f:
 for a in csv.DictReader(f):
    s=int(a['slice']);j=int(a['phase']);k=int(a['k']);w=int(a['count']);kap=int(a['kappa'])
    assert 0<=j<36 and 1095<=k<=1575 and w>0
    n8=(s-pow(3,j//18,8)-pow(5,j%18,8))%8
    assert kap==(1,2,2,0,1,2,0,0)[n8] and kap in (1,2)
    tables[s].append((1576*j+k,w))
    summed+=w*ceilq(GRID*Q(1095,k)**R/kap**KP);mass+=w
hasher=hashlib.sha256()
for t in tables:
    assert sum(v for k,v in t)==3220063
    assert len(set(k for k,v in t))==len(t)
    hasher.update((''.join(str(k)+':'+str(v)+';' for k,v in sorted(t))+'\n').encode())
assert hasher.hexdigest()=='265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0'
assert mass==216*3220063
H=Q(summed,mass*GRID)
if R==9:
    assert H<Q(1,25)
    assert M_old*H<5
    assert M_group<30
if R==10:
    assert M_group*H<Q(24,5)
if R==11:
    assert M_group<1515 and H<Q(127,5000)
    assert M_group*H<Q(77,2)
output={'r':R,'kappa_power':KP,'rounding_grid':str(GRID),'pencils_upper_ticks':blocks,'normal_groups':normal_groups,
'M_original_upper_ticks':str(ceilq(M_old*GRID)),
'M_coupon_upper_ticks':str(ceilq(M_group*GRID)),
'physical_joint_upper_ticks':str(ceilq(H*GRID)),
'K_original_upper_ticks':str(ceilq(M_old*H*GRID)),
'K_coupon_upper_ticks':str(ceilq(M_group*H*GRID))}
Path(__file__).with_name('root_uniform_moment_r'+str(R)+'_k'+str(KP)+'.json').write_text(json.dumps(output,indent=2)+'\n')
print('r =',R,'original M =',float(M_old),'coupon M =',float(M_group))
print('physical H =',float(H))
print('original K <',float(M_old*H),'coupon K <',float(M_group*H))
print('PASS: all calculations exact with upward rounding')
