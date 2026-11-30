"""Read the frozen physical charts and cross-test the original rows."""
from ast import literal_eval
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

P=11
ROOT=Path(__file__).resolve().parent
LABELS=(1740,1722,1688,1362)
TAIL=(14,15,28,29,30,31)


def require(value, label):
    if not value:
        raise ValueError(label)


def digest(x):
    return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()


def conv(left, right):
    coeff=[0]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            coeff[i+j]+=a*b
    return coeff


def raw32(x,m):
    polys=[conv(w,w) for i,k in enumerate(LABELS) for w in [(k,*x[8*i:8*i+8])]]
    low=[sum(a*b[j] for a,b in zip((705,-571,-189,55),polys)) for j in range(1,17)]
    for k,c in enumerate((405,25,91125),1):
        polys[k][0]-=c
    A,B,K=([Fraction(sum(a*b[j] for a,b in zip(row,polys[1:])),-22560)
            for j in range(17)] for row in ((100,-120,20),(-728,648,80),(-18100,-6480,2020)))
    H=conv(A,B)
    H[:17]=[h-k for h,k in zip(H,K)]
    C=[609]
    for j in range(1,17):
        C.append((H[j]-sum(C[i]*C[j-i] for i in range(1,j)))/1218)
    square=conv(C,C)
    rows=low+[H[i]-square[i] for i in range(17,33)]
    return tuple(q.numerator*pow(q.denominator,-1,m)%m for q in rows)


def original(x,m,gauge):
    slot,value=gauge
    return raw32(x,m)+((x[slot]-value)%m,)


def chart(index):
    start=ROOT/'sources/701/rankzero_sixth.py'
    data=start.read_bytes()
    require(sha256(data).hexdigest()=='ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5','section pin')
    argv=sys.argv
    env={}
    sys.argv=[str(start),str(ROOT/'sources/205')]
    try:
        exec(compile(data.decode().split('\n    C = {}',1)[0]+'\n    return raw,F\n',str(start),'exec'),env)
    finally:
        sys.argv=argv
    raw,source=env['build'](index)
    closure={name:cell.cell_contents for name,cell in zip(raw.__code__.co_freevars,raw.__closure__)}
    return raw,source,closure,env


def head(alpha, closure, env, index):
    u,*s=alpha
    lower=env['r'].shift((u,u+6 if index==12 else 2*u,0,0,0),closure['D'].right,s)
    return tuple(closure['x1'][j]+P*t for j,t in zip(closure['fc'],lower))


def key_from_physical(x, anchor, free):
    delta=tuple(x[j]-h for j,h in zip(free,anchor))
    require(all(t%P**2==0 for t in delta),'actual free coordinates lie in the fixed mod-121 parent')
    return tuple((t//P**2)%P for t in delta)


def replace(x,j,value):
    return (*x[:j],value,*x[j+1:])


def rank(rows):
    a=[[t%P for t in row] for row in rows]
    r=0
    for j in range(len(a[0])):
        pick=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pick is None:
            continue
        a[r],a[pick]=a[pick],a[r]
        unit=pow(a[r][j],-1,P)
        a[r]=[t*unit%P for t in a[r]]
        for k in range(r+1,len(a)):
            c=a[k][j]
            if c:
                a[k]=[(x-c*y)%P for x,y in zip(a[k],a[r])]
        r+=1
    return r


def probe(raw,F,alpha,v,level,gauge,expected,expected_hash=None):
    m=P**level
    q=m//P
    tail,x=raw(alpha,v,level)
    f=original(x,m,gauge)
    require(f==F(x,m) and tail==tuple(f[i] for i in TAIL),'independent 33-row equality')
    require(not any(z%q for z in f),'parent root')
    actual=tuple((i,z//q) for i,z in enumerate(f) if z)
    if expected is not None:
        require(actual==expected,'digit fixture')
    if expected_hash:
        require(digest(x)==expected_hash,'original point digest')
    columns=[]
    for j,t in enumerate(x):
        g=original(replace(x,j,t+q),m,gauge)
        columns.append(tuple((a-b)%m//q for a,b in zip(g,f)))
    J=list(zip(*columns))
    r,a=rank(J),rank([(*row,z//q) for row,z in zip(J,f)])
    require(r==27 and a==(28 if actual else 27),'ranks')
    return x,dict(alpha=alpha,V=v,V_mod_11=tuple(t%P for t in v),modulus_power=level,
        nonzero_digits=actual,ranks=(r,a),children=0 if a!=r else P**(32-r),physical_sha256=digest(x),
        zero_gradient_rows=[i for i,_ in actual if not any(J[i])])


def charts14(log,source,expected,anchor,free):
    got=[]
    for line in log.read_text().splitlines():
        if not line.startswith('RAW14 '):
            continue
        h,x=re.search(r' ([a-f0-9]{64}) (?:\[[^\]]*\] )?(\([^)]*\))$',line).groups()
        point=literal_eval(x)
        require(digest(point)==h,'published raw point digest')
        f=original(point,P**14,(0,1))
        require(f==source(point,P**14) and not any(v%P**13 for v in f),'same original equations')
        key=key_from_physical(point,anchor,free)
        require(key==expected,'#1040 physical first key')
        got.append(dict(physical_sha256=h,key=key,nonzero_digits=tuple((i,t//P**13) for i,t in enumerate(f) if t)))
    require(len(got)==3,'one lettered source chart control set')
    return got


def main():
    gauges={12:(1,2),14:(0,1)}
    alpha={12:[(8,5+2*j,j,0) for j in (0,1,6)],14:[(1,47,9,0)]}
    parents={}
    env={}
    for index,gauge in gauges.items():
        raw,F,c,e=chart(index)
        env[index]=(raw,F,c,e)
        physical=tuple(t for row in e['cat'][index][0] for t in row[1:])
        require(all(t<P for t in physical),'catalogue mod 11 coordinates')
        families=[]
        for a in alpha[index]:
            x=raw(a,(0,)*5,2)[1]
            anchor=head(a,c,e,index)
            require(tuple(t%P for t in x)==physical,'original catalogue reduction')
            require(tuple(x[j] for j in c['fc'])==tuple(t%P**2 for t in anchor),'free map mod 121')
            require(original(x,P**2,gauge)==F(x,P**2)==(0,)*33,'parent original equations')
            families.append(dict(alpha=a,physical_mod_121=x,free_anchor=anchor))
        parents[index]=dict(gauge=gauge,physical_mod_11=physical,mod121_parents=families,
                            free_indices=c['fc'],unit_pivot_columns=c['pi'],pivot_rows=c['rs'])
    r12, f12, c12, e12=env[12]
    r14, f14, c14, e14=env[14]
    old=[]
    for v,level,expect,h in [
        ((136154666670,66889116676,23808,6893,55917),14,(),None),
        ((132939098083,20001487085,13402,1690,11994),14,None,None)]:
        x,q=probe(r12,f12,alpha[12][0],v,level,gauges[12],expect,h)
        require(q['V_mod_11']==(0,8,4,7,4),'#771 first key')
        require(key_from_physical(x,head(alpha[12][0],c12,e12,12),c12['fc'])==q['V_mod_11'],'#771 physical key readback')
        old.append((x,q))
    require((14,1) in old[1][1]['nonzero_digits'] and 14 in old[1][1]['zero_gradient_rows'],'#771 original row 14 veto')
    new=[]
    for v,expected,h in [
        ((284773845,101285746,30873908,4957809,861529),((14,10),(15,2)), '54b32b6027b2238214fbfae09de6878b0cff083d63eac53961be6c750db9614c'),
        ((345274087,122998712,37265491,6099565,956030),(),'92c0b6ef208acfab7993584151364d7e5dffdaaac2434299a2b2633552b42281')]:
        x,q=probe(r14,f14,alpha[14][0],v,15,gauges[14],expected,h)
        require(q['V_mod_11']==(4,1,10,10,9),'K9(4) first key')
        require(key_from_physical(x,head(alpha[14][0],c14,e14,14),c14['fc'])==q['V_mod_11'],'K9(4) physical key readback')
        new.append((x,q))

    # Test only literal substitution and the natural parameter-scaling subgroup.
    crossings=[]
    for i,j,x in ((12,14,old[0][0]),(14,12,new[1][0])):
        slot,value=gauges[j]
        direct=original(x,P,gauges[j])
        changed=original(replace(x,slot,value),P,gauges[j])
        require(not any(direct[:32]) and direct[32]!=0 and changed[32]==0 and any(changed[:32]),'gauge replacement counterexample')
        crossings.append(dict(from_index=i,to_index=j,normalized_x0_x1=(x[0]%P,x[1]%P),
            unchanged_point_failed=[[32,direct[32]]],
            forced_slot=slot,forced_value=value,nonzero_original_rows_after_forcing=[[i,z] for i,z in enumerate(changed[:32]) if z]))
    x,y=(parents[i]['physical_mod_11'] for i in (12,14))
    scales=[]
    for u in range(1,P):
        z=tuple(t*pow(u,j%8+1,P)%P for j,t in enumerate(x))
        require(raw32(z,P)==(0,)*32,'weighted scaling preserves ungauged equations')
        if z==y:
            scales.append(u)
    require(not scales,'these seeds have no matching unit scaling')
    thin_keys=((0,8,4,7,4),(0,4,4,3,10),(4,5,2,7,0))
    for family,a,k in zip(parents[12]['mod121_parents'],alpha[12],thin_keys):
        x=r12(a,k,3)[1]
        require(original(x,P**3,gauges[12])==(0,)*33,'thin key physical p3 control')
        require(key_from_physical(x,head(a,c12,e12,12),c12['fc'])==k,'thin physical key')
        family['p3_first_key']=k
    b=head(alpha[14][0],c14,e14,14)
    inspect={i:charts14(ROOT/f'sources/1040/k9{i}_low14.out',f14,
                        tuple(k%P for k in (i,5-i,4-4*i,-3*i,9)),b,c14['fc']) for i in (8,9)}
    print(json.dumps(dict(labels=LABELS,twist=1,shared_raw_rows=32,changed_gauge_row=32,
        parents=parents,controls771=[q for _,q in old],controls1035=[q for _,q in new],
        controls1040=inspect,crossings=crossings,unit_scalings_tested=list(range(1,P)),matching_unit_scalings=scales),indent=2))


if __name__=='__main__':
    main()
