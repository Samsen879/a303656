"""Wave 35 exact checks; the dense coefficient generator is a separate entry."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from math import lcm
from pathlib import Path
import base64
import json
import re
import runpy
import zlib

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'sources/1081'
P = 11
KEY = (2,5,5,7,5)
CENTER = [398,214,38,7,5]

def require(x,msg):
    if not x:
        raise ValueError(msg)

def serial(x):
    return json.dumps(x,separators=(',',':'))

def digest(x):
    return sha256((serial(x)+'\n').encode()).hexdigest()

def emit(name, x):
    print(name,json.dumps(x,default=str,sort_keys=True))

def decode(path, label):
    value,=[s.split()[1] for s in path.read_text().splitlines() if s.startswith(label+' ')]
    return json.loads(zlib.decompress(base64.b64decode(value,validate=True)))

def address(anc,q):
    return tuple(map(tuple,anc)),tuple(q)

def ancestor_audit(screens, by):
    groups=defaultdict(list)
    addresses=set()
    for anc,q,W,L,cov,c0 in screens:
        key=address(anc,q)
        require(key not in addresses and key in by and by[key][3][-1]==121, 'unique screen chart')
        addresses.add(key)
        require(len(W)==2 and len(W[0])==len(W[1])==11
                and any((a*d-b*c)%P for i,(a,b) in enumerate(zip(*W))
                        for c,d in list(zip(*W))[i+1:]), 'rank-two W')
        require([sum(x*y for x,y in zip(L,col))%P for col in zip(*W)]==cov,
                'lifted covector composition')
        groups[key[0]].append((q,W,L,cov,c0))
    require(len(groups)==16 and len(addresses)==176
            and addresses=={k for k,v in by.items() if v[3][-1]==121}, 'exhaustive m8 support')
    table=[]
    exceptions=[]
    active=0
    for anc, charts in sorted(groups.items()):
        require(len(charts)==11 and len({serial(row[1:4]) for row in charts})==1,
                'common chart frame and covector')
        W,L,cov=charts[0][1:4]
        options=[]
        for j in range(len(charts[0][0])):
            vals={q[j]%P:c0 for q,*_,c0 in charts}
            if len(vals)!=P:
                continue
            # Newton interpolation from 0, 1, 2 (different from the pinned ±1 fitting).
            a=vals[0]
            second=(vals[2]-2*vals[1]+a)*pow(2,-1,P)%P
            first=(vals[1]-a-second)%P
            if all((a+first*s+second*s*s)%P==v for s,v in vals.items()):
                options.append((j,(a,first,second)))
        (j,poly),=options
        table.append((anc,W,L,cov,j,poly))
        if not any(L):
            require(poly==(0,0,0),'only flat exception in this key')
            exceptions.append(anc)
        for q,*_,c0 in charts:
            hist=Counter((c0+L[0]*x+L[1]*y)%P for x,y in product(range(P),repeat=2))
            passed=hist[0]
            require(passed in (11,121) and by[(anc,tuple(q))][-2]==passed*P**11, 'screen/ledger match')
            active+=passed
    require(len(exceptions)==1 and active==26*P*P and
            digest(table)=='fcf3e0155de574c708f5b6a47552dbb8525496c3c399a48e382a25663fa0fc40',
            'unique exception and canonical screen table')
    example,=[t for t in table if t[0][2][0]==80 and t[0][-1][0]==61]
    require((example[2],example[4],example[5])==([4,5],1,(6,6,1)), 'documented ordinary screen')
    s2=sum((s*s-1)%P==0 for s in range(P))
    require(s2==2 and P**2*s2==242, 'synthetic zero-slope, nonzero-intercept countercontrol')
    emit('ancestor',dict(screens=len(addresses),ancestors=len(table),passing_blocks=active,
                         exception=exceptions[0],screen_sha256=digest(table),example=example,
                         synthetic_partial_zero_count=P**2*s2))
    return table

def ledger():
    rows,screens=[],[]
    for g,(num,mass) in enumerate(zip((44,66,22,44,33,2),(4,6,2,14,3,2))):
        path=DATA/f'k52_g{g}.out'
        sub=sorted(decode(path,'LEDGER64'))
        screens.extend(decode(path,'SCREENS64'))
        summary,=[s.split() for s in path.read_text().splitlines() if s.startswith('K52 ')]
        n=sum(r[-2] for r in sub)*P**23
        require(summary==['K52',str(g),str(num),str(n),digest(sub),digest([r[:3] for r in sub])]
                and len(sub)==num and n==mass*P**36, 'individual batch digests')
        rows.extend(sub)
    rows.sort()
    by={}
    hist=Counter()
    for row in rows:
        anc,q,oh,sg,bins,w,nh=row
        k=address(anc,q)
        require(k not in by and anc[0]==CENTER
                and len(q)==9 and len(oh)==len(nh)==64, 'complete physical chart identity')
        by[k]=row
        passed=w//P**11
        hist[sg[-1],passed]+=1
        require(sum(n for _,n in bins)==sg[-1]
                and sum(v*n for v,n in bins)==w and all(v in (0,P**11) for v,n in bins),
                'ledger field-block histogram')
    require(hist=={(121,11):165,(121,121):11,(11,11):33,(1331,121):2}, 'exact coverage categories')
    old=Counter()
    old_total=None
    for line in (ROOT/'inputs/p13-classes.out').read_text().splitlines():
        if line.startswith(f'CLASS {KEY} '):
            s,num=line[len(f'CLASS {KEY} '):].rsplit(' ',1)
            old[literal_eval(s)[-2]]+=int(num)
        if line.startswith(f'TOTAL {KEY} '):
            old_total=list(map(int,line.split()[-5:-1]))
    n13=((211-2)*P**10+2*P**11)*P**23
    require(old=={():1010,((8,121),):176,((9,11),):33,((8,1331),):2}
            and old_total==[1221,211,P**33,n13], 'independent #972 categories and olds')
    old_sha=digest([r[:3] for r in rows])
    new_sha=digest(rows)
    require(old_sha=='30848cf8f59dda76cf390bae6b114fef6356c2cbf286aeb39f7fbd8e72de1785'
            and new_sha=='696946f4ce8f4597866c404a5c108b596f98db12d237a38c343cadeea4889124',
            'full old and new canonical digests')
    n=sum(r[-2] for r in rows)*P**23
    require(n==31*P**36,'true p14 normalized count')
    table=ancestor_audit(screens,by)
    emit('k52',dict(key=KEY,charts=len(rows),p13=n13,p14=n,old_address_sha256=old_sha,sha256=new_sha))
    raw_api=runpy.run_path(str(ROOT/'inputs/raw-stack/cross.py'))
    raw,source,closure,env=raw_api['chart'](14)
    alpha=(1,47,9,0)
    anchor=raw_api['head'](alpha,closure,env,14)
    probes=[]
    for v,expected in [((19762113054,648101272,121276853,23627336,2272759),((14,6),(15,7))),
                       ((20778989068,648101272,121276853,23627336,501198),())]:
        x,a=raw_api['probe'](raw,source,alpha,v,14,(0,1),expected)
        require(raw_api['key_from_physical'](x,anchor,closure['fc'])==KEY and x[0]==1,'actual key from coordinates')
        probes.append(a)
    emit('original',probes)
    staged=(ROOT/'receipts/k52-g2-actual.stdout').read_text().splitlines()
    require(len(staged)==3 and staged==(DATA/'k52_g2.out').read_text().splitlines()[:3],
            'bounded live replay matched cache and two physical output lines')
    points=[]
    for line,kind,expected in zip(staged[1:],('False','True'),(((14,5),(15,8),(28,10)),())):
        require(line.startswith(f'RAW90 {kind} '),'live stage control type')
        q,t,v,h,tail,x=re.findall(r'\([^()]*\)|[0-9a-f]{64}',line)
        point,rep=raw_api['probe'](raw,source,alpha,literal_eval(v),14,(0,1),expected,h)
        require(point==literal_eval(x) and raw_api['key_from_physical'](point,anchor,closure['fc'])==KEY,
                'live stage original equation control and coordinates')
        points.append(rep)
    emit('g2 staged originals',points)
    return table

def avg(seq):
    return sum(seq,F(0))/len(seq)

def projected_row(p,k,x):
    x%=p**k
    if x==0:
        return F(1,p) if k%2 else F(1)
    # Strip pairs p^2 first, then test the remaining odd-valuation gate.
    while x%(p*p)==0:
        x//=p*p
    return F(p+1,p) if x%p else F(0)

def order(base,p):
    v,i=base%p,1
    while v!=1:
        v=v*base%p
        i+=1
    return i

def kernels():
    B=[7,11,19,23,31,43]
    ords=[order(9,p) for p in B]
    escape=1-sum(F(1,i) for i in ords)
    require(ords==[3,5,9,11,15,21] and escape==F(521,3465),'six common-phase union budget')
    emit('hybrid',dict(orders=ords,unit_lane_fraction=escape,uniform_mass=F(2,3)*escape))
    for p in (7,11):
        previous=[F(1)]
        depth=4 if p==7 else 3
        for k in range(1,depth+1):
            width=p**k
            profile=[projected_row(p,k,x) for x in range(width)]
            require([avg(profile[i::width//p]) for i in range(width//p)]==previous,'target conditional tower')
            previous=profile
        for j in range(depth):
            h=p**j
            actual=avg([w*profile[(x+h)%len(profile)] for x,w in enumerate(profile)])
            exact=(1-F(1,p*p))*sum(F(1,p**i) for i in range(j+1))
            # At depths close to j one needs room for the next odd divisibility test.
            if j+2<=depth:
                require(actual==exact,'exact valuation-dependent prime-power kernel')
            emit('kernel',dict(p=p,depth=depth,valuation=j,energy=actual,full_limit=exact))
    for r,d,n0,n2 in ((10,1,4474,2458),(14,0,7214,5198)):
        h=(3+5**d)%343
        require(pow(3,294,343)==pow(5,294,343)==1 and n0%24==n2%24==r
                and projected_row(7,1,n0-h)==projected_row(7,1,n2-h)==F(1,7)
                and projected_row(7,3,n0-h)==0 and projected_row(7,3,n2-h)==F(8,7),
                'actual concentrated exponent posterior')
        emit('cylinder',dict(slice=r,label_residue=h,zero=n0,positive=n2))

def power_lanes(base, parity, p, q, T):
    return Counter((pow(base,e,p),pow(base,e,q)) for e in range(parity,T,2))

def posterior():
    p=7
    expected={(10,11):F(15143,571725),(14,11):F(15143,571725),
              (10,19):F(146617,5526549),(14,19):F(146579,5526549)}
    for r,q in product((10,14),(11,19)):
        T=lcm(42,q-1)
        c=power_lanes(3,1,49,q,T)
        d=power_lanes(5,int(r==10),49,q,T)
        # Convolve multiplicities in the joint residue ring; never multiply marginals.
        joint=Counter()
        for (a,u),i in c.items():
            for (b,v),j in d.items():
                joint[(a+b)%49,(u+v)%q]+=i*j
        N=sum(joint.values())
        H=[sum(joint[z,x] for x in range(q)) for z in range(49)]
        native,relaxed=[],[]
        alarms=0
        for x in range(q):
            w=[sum(F(joint[z,t],N)*projected_row(q,1,x-t) for t in range(q)) for z in range(49)]
            total=sum(w)
            for t in range(p):
                # Lift all seven second digits of the exact same target.
                A=sum(w[t::p])
                U=F(8,7)*(total-A)
                old=U+A/p
                lifted=[sum(w[z]*projected_row(p,2,v-z) for z in range(49))
                        for v in range(t,49,p)]
                require(avg(lifted)==old,'conditional mean with full prior history of finite panel')
                var=avg([(z-old)**2 for z in lifted])
                require(var<=A*A/p,'absolute mass variance budget')
                require(min(lifted)>=U,'predictable lower bound and one-sided loss')
                if U:
                    a=A/total
                    u=U/total
                    require(avg([old/z for z in lifted]) <= 1+a*a/(p*u*(u+a/p)),
                            'conditional inverse budget')
                    if U>=old/2:
                        require(avg([1/z for z in lifted])-1/old<=2*A*A/(p*old**3),
                                'safe stopped-inverse increment')
                native.append(A*A)
                relaxed.append((total*F(sum(H[t::p]),N))**2)
                alarms+=U<old/2
        result=avg(native)
        reference=avg(relaxed)
        require(result==expected[r,q] and alarms==0 and
                ((result==reference) if q==11 else (result>reference)), 'native and decoupled moments')
        emit('posterior',dict(slice=r,q=q,E_A2=result,decoupled=reference,alarms=alarms,
                              fibers=p*q,refinement_values=p*p*q))

def main():
    for meta in json.loads((ROOT/'source-map.json').read_text()):
        data=(ROOT/meta['file']).read_bytes()
        require(sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==meta['blob'],meta['file'])
    for name,h in json.loads((ROOT/'manifest.json').read_text()).items():
        require(sha256((ROOT/name).read_bytes()).hexdigest()==h,name)
    table=ledger()
    if (ROOT/'ancestor-table.json').exists():
        require(json.loads(serial(table))==json.loads((ROOT/'ancestor-table.json').read_text()),'saved coefficients')
    kernels()
    posterior()

if __name__=='__main__':
    main()
