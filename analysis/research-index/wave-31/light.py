"""Independent short controls. No published dense census is run."""
from bisect import bisect_left, bisect_right
from hashlib import sha256
from itertools import product
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import ast
import json

ROOT=Path(__file__).resolve().parent
N=3**540+5**270+7986363-3**113-5**200
assert N%(441*39929)==0
C=N//(441*39929)
n=N//441


def get(path):
    return (ROOT/path).read_text()


def req(ok,label):
    if not ok:
        raise ValueError(label)


def factors_and_endpoints():
    path=ROOT/'sources/1023/replay.py'
    tree=ast.parse(path.read_text())
    # Definitions only. Never run the original two interval censuses here.
    safe=[node for node in tree.body if isinstance(node,(ast.ImportFrom,ast.ClassDef,ast.FunctionDef))]
    defs={}
    exec(compile(ast.Module(body=safe,type_ignores=[]),str(path),'exec'),defs)
    mod=1009*1013
    a,L=1005,18
    ref=1
    for t in range(a,a+L):
        ref=ref*t%mod
    req(ref==0 and all(defs['fast_product'](mod,a,L,B)[0]==ref for B in (8,16,32)),
        'successful exact product can still have gcd equal to the whole modulus')
    try:
        defs['inverses']([13,17],13*17)
    except defs['Factor'] as e:
        req(e.args==(13,),'nonunit full batch exposes a proper factor on split')
    else:
        raise ValueError('did not reject composite-modulus denominator')
    D=5**180
    z=4096**2
    bounds=[(-(-k*C//(D+z)),k*C//D) for k in (1,2)]
    (lo,hi),(lo2,hi2)=bounds
    req(lo2<=2*lo<=2*hi<=hi2 and hi2-lo2+1==1978330,'original literal ratio band')
    req(all(isqrt(a-1)==isqrt(b) for a,b in bounds),'literal windows are square-free intervals')
    return {'literal_interval_length':hi2-lo2+1,'block_lengths_new_control':[8,16,32],
            'successful_product_gcd_equals_n':mod,'nonunit_batch_split_factor':13}


def cache_and_labels():
    p=11
    req(comb(5+4,4)==126 and 3*5-4>=10 and 2*5-4<10,'degree bound')
    # Y^5/11^4 under the legitimate vs a shallower free shift. This is
    # a valuation countercontrol about the truncation hypothesis.
    req((p**3)**5//p**4%p**10==0 and (p**2)**5//p**4%p**10==p**6,'Taylor truncation has a strict premise')
    rays=[(1,y,z) for y,z in product(range(p),repeat=2)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
    def g8(d):
        a,b,c=d
        return (c-a-4*b)%p==0 and d!=(1,0,1)
    def g9(d):
        a,b,c=d
        return (c-6*a-7*b)%p==0 and d!=(1,8,7)
    S,T=[{d for d in rays if g(d)} for g in (g8,g9)]
    req(len(rays)==133 and len(S)==len(T)==11 and S&T=={(1,2,9)} and (1,6,3) in S-T,'two-key projective contract')
    row=next(t for t in get('sources/1021/k96_low14.out').splitlines() if t.startswith('TOTAL14'))
    req(int(row.split()[2])==231*p**38,'fixed K9(6) scalar count')
    return {'projective_cases':len(rays),'admissible_rays_by_key':[len(S),len(T)],'common_ray':sorted(S&T),
            'weaker_shift_fifth_coefficient':p**6,'exact_Newton_nodes':126}


def staircase():
    # The clipped pair from the published literal negative control. Vary the
    # two thresholds per address and attach independent signed coefficients.
    P,Q=(106163,121283,136403),(123397,138517)
    a,b=(3,-2,7),(-5,11)
    products=sorted({p*q for p,q in product(P,Q)})
    checks=0
    def tree_sum(T):
        packet={}
        for i,p in enumerate(P):
            k=sum(p*q<=T for q in Q)
            j=0
            while k:
                step=1<<(k.bit_length()-1)
                packet.setdefault((j,j+step),[]).append(i)
                j+=step
                k-=step
        for rows in packet.values():
            req(rows==list(range(rows[0],rows[-1]+1)),'staircase row interval')
        return sum(sum(a[i] for i in rows)*sum(b[u:v]) for (u,v),rows in packet.items())
    def direct(lo,hi):
        return sum(a[i]*b[j] for i,p in enumerate(P) for j,q in enumerate(Q) if lo<=p*q<hi)
    stage=sorted({13108344640,26206873216,*products,*(x+1 for x in products)})
    for i,lo in enumerate(stage):
        for hi in stage[i:]:
            req(tree_sum(hi-1)-tree_sum(lo-1)==direct(lo,hi),'inclusion across inclusive/exclusive product endpoints')
            checks+=1
    lo,hi=13108344640,26206873216
    wanted=direct(lo,hi)
    req(wanted!=sum(a)*sum(b) and sum(lo<=p*q<hi for p,q in product(P,Q))==5,'clipped rectangle cannot substitute')
    return {'signed_endpoint_windows_tested':checks,'true_window_weight':wanted,'product_of_axis_sums':sum(a)*sum(b)}


def rank7_roots(h):
    M=5**(2*h)
    r=1
    d=5
    while d<M:
        r,=(r+d*j for j in range(5) if ((r+d*j)**2-n)%(5*d)==0)
        d*=5
    return M,(r,M-r)


def fpoly(r,M):
    req((n-r*r)%M==0,'root of literal n')
    A=(n-r*r)//M
    return lambda t:A-2*r*t-M*t*t


def square(v):
    return v>=0 and isqrt(v)**2==v


def wheel83():
    panel=(256,81,125,13,17,19,23,7,11,29,31,37,41,43,47,53,59,61)
    lengths=[lcm(*(m//gcd(m,64) for m in panel[a:b])) for a,b in zip((0,3,7,9,12,15),(3,7,9,12,15,18))]
    req(lengths==[40500,96577,77,33263,82861,190747],'period table sizes')
    residue={q:{x*x%q for x in range(q)} for q in panel}
    M,roots=rank7_roots(83)
    sample=[]
    for r in roots:
        hi=(isqrt(n)-r)//M
        lo=hi-128  # New tail window, not Wave 30's original beginning sample.
        f=fpoly(r,M)
        allowed=[]
        for w in range(lo//64,hi//64+1):
            mask=(1<<64)-1
            for q in panel:
                mask &= sum(1<<j for j in range(64) if f(64*w+j)%q in residue[q])
            allowed.extend(64*w+j for j in range(64) if mask>>j&1 and lo<=64*w+j<=hi)
        req(allowed==[t for t in range(lo,hi+1) if all(f(t)%q in residue[q] for q in panel)],'partial word masks')
        req([t for t in allowed if square(f(t))]==[t for t in range(lo,hi+1) if square(f(t))]==[],'exact tail fallback')
        sample.append([lo,hi,len(allowed)])
    return {'group_periods':lengths,'tail_windows':sample,'tail_width':129}


def crt_support(f,qs):
    P,S=1,[0]
    for q in qs:
        sq={x*x%q for x in range(q)}
        allowed=[i for i in range(q) if f(i)%q in sq]
        v=pow(P,-1,q)
        S=[a+P*((b-a)*v%q) for a in S for b in allowed]
        P*=q
    return P,S


def fibers82():
    M,roots=rank7_roots(82)
    log=[s.split() for s in get('sources/1059/independent-replay.txt').splitlines() if s.startswith(('0 ','1 '))]
    width,visits,tests,tails=[],[],[],[]
    for i,r in enumerate(roots):
        f=fpoly(r,M)
        P,L=crt_support(f,(64,27,5,7,11))
        Q,R=crt_support(f,(13,17,19,23,29,31))
        v=pow(P,-1,Q)
        B=sorted(b*v%Q for b in R)
        req((P,Q)==(665280,86822723) and len(B)==len(set(B)),'coprime original prefix periods')
        def count(t):
            q,s=divmod(t,Q)
            return q*len(B)+bisect_right(B,s)
        def fiber(lo,hi,enumerate_it=False,shard=None):
            total=0
            points=[]
            for j,a in enumerate(L):
                if shard is not None and j%3!=shard:
                    continue
                lo_k=-((a-lo)//P)
                hi_k=(hi-a)//P
                if lo_k>hi_k:continue
                shift=a*v%Q
                left,right=lo_k+shift,hi_k+shift
                total+=count(right)-count(left-1)
                if enumerate_it:
                    for q in range(left//Q,right//Q+1):
                        off=q*Q
                        points.extend(a+P*(off+b-shift) for b in B[bisect_left(B,left-off):bisect_right(B,right-off)])
            return total,sorted(points)
        hi=(isqrt(n)-r)//M
        req(r+M*hi<=isqrt(n)<r+M*(hi+1),'literal inclusive endpoint')
        count_full,_=fiber(0,hi)
        lo=hi-8192
        c,ps=fiber(lo,hi,True)
        shards=[fiber(lo,hi,True,j) for j in range(3)]
        qs=(64,27,5,7,11,13,17,19,23,29,31)
        sq={q:{x*x%q for x in range(q)} for q in qs}
        direct=[t for t in range(lo,hi+1) if all(f(t)%q in sq[q] for q in qs)]
        req(c==sum(x[0] for x in shards)==len(direct) and
            ps==sorted(t for _,z in shards for t in z)==direct,'three new CRT shards vs direct tail')
        req(not any(square(f(t)) for t in range(lo,hi+1)),'literal new tail no squares')
        tail=[lo,hi,len(ps),*[x[0] for x in shards]]
        width.append(hi+1)
        visits.append(count_full)
        row=list(map(int,log[i][:6]))
        req(row[:4]==[i,0,hi,count_full] and row[5]==0,'independent complete visit count vs signed release receipt')
        tests.append(row[4])
        tails.append(tail)
    req(sum(width)==14807057542757 and sum(visits)==14174181345 and sum(tests)==71054360,'h82 sums')
    return {'literal_widths':width,'visits_independent_complete_count':visits,'full_scan_square_tests_from_pinned_receipt':tests,
            'full_scan_roots_from_pinned_receipt':0,'new_tail_windows_and_three_shards':tails}


def k5():
    p=11
    # Radical elision is invalid: x^2+y crosses every radical line once;
    # x^2-1 has two full lines and x^2+1 has none, with the same Hessian.
    val=[sum((x*x+y)%p==0 for x,y in product(range(p),repeat=2)),
         sum((x*x-1)%p==0 for x,y in product(range(p),repeat=2)),
         sum((x*x+1)%p==0 for x,y in product(range(p),repeat=2))]
    req(val==[p,2*p,0],'Hessian with vs without radical slope')
    # Structural machine-check of the #1058 launcher setting the chart weights.
    receipt=next(s for s in get('sources/1058/m8-summary.txt').splitlines() if s.startswith('M8 ')).split()
    inc=(154*11+11*121)*p**34
    req(receipt[1:3]==['165',str(inc)] and inc==25*p**36,'165 m8 weighting')
    return {'quadratic_control_counts':val,'balanced_charts':154,'all_live_charts':11,'new':inc,'covered':209,
            'total':211,'covered_subtotal':inc+4*p**36,'fourth_degree_charts_open':2}


if __name__=='__main__':
    print(json.dumps({'1023':factors_and_endpoints(),'1021-1040':cache_and_labels(),'1032':staircase(),
                      '1051':wheel83(),'1058':k5(),'1059':fibers82()},indent=2))
