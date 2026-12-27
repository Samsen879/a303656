#!/usr/bin/env python3
"""A303656 W4 R01 S5. Frozen B0 referee. Python 3.10+, standard library only.
python3 -S b0_verify.py all
No files, third-party modules or network are needed. 'sharp' is the slow part.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, isqrt, lcm, prod
from time import perf_counter

# Fixed data transcribed from the candidate. Final columns are row-0 residues.
P18 = ((7,3,3,0),(11,5,5,3),(19,9,9,7),(31,15,3,2),(43,21,21,7),
       (71,35,5,1),(127,63,21,4),(211,105,35,22),(379,189,21,19),
       (631,315,35,15),(883,63,63,31),(1171,117,45,34),(5167,369,9,1),
       (7603,3801,21,16),(19531,3255,7,6),(23311,11655,315,274),
       (34651,693,315,314),(169831,9435,45,20))
P10 = ((11,5,5,0),(71,35,5,1),(7,3,3,0),(19,9,9,1),(5167,369,9,4),
       (163,81,27,7),(271,15,27,16),(1171,117,45,7),(169831,9435,45,43),
       (487,243,27,25))
CLASSES = tuple(product(range(2),repeat=2))

def prime(p):
    return p >= 2 and all(p % d for d in range(2,isqrt(p)+1))

def orbit(g,p):
    values = [1]
    v = g % p
    while v != 1:
        values.append(v)
        v = v*g % p
    return values

def val(p,c,a,b):
    return (3**c[0]*pow(9,a,p) + 5**c[1]*pow(25,b,p)) % p

def labels(data):
    return {p:val(p,(0,0),0,r) for p,_,_,r in data}

def survivors(data,c,z,a):
    """Strike one progression for each prime using its full discrete-log table."""
    length = lcm(*(v for _,_,v,_ in data))
    keep = set(range(length))
    for p,_,_,_ in data:
        offset = (z[p]-3**c[0]*pow(9,a,p)) % p
        lookup = {5**c[1]*v % p:i for i,v in enumerate(orbit(25,p))}
        if offset in lookup:
            keep.difference_update(range(lookup[offset],length,len(lookup)))
    return keep

def native():
    for p,h,k,*_ in (*P18,*P10,(31051,5175,27),(151,25,75)):
        assert prime(p) and p%4==3 and p>3
        assert (len(orbit(9,p)),len(orbit(25,p)))==(h,k)
    a = {(i,j) for i,j in product(range(9),repeat=2) if val(19,(0,0),i,j)==2}
    assert (len(a),len({(i%3,j%3) for i,j in a}),
            len(a & set(product((0,7,8),(0,4,2)))),
            sum(i%3==j%3==2 for i,j in a)) == (5,4,3,2)
    pts = {(i%3,j) for i,j in product(range(15),range(3)) if val(31,(0,0),i,j)==2}
    assert pts=={(0,0),(0,1),(2,2)}
    assert {val(7,(0,0),i,j) for i,j in pts}=={2,5,6}
    assert all(len({val(19,(0,0),i+3*d,j) for d in range(3)})==3 for i,j in pts)
    top = {11:2,31:9,71:55,211:72,331:324}
    for da,db,lo,size in [(231,385,{7:5,43:7},(5,3)),(77,1155,{7:5,43:37},(15,1))]:
        all_p = list(top)+list(lo)
        period = tuple(lcm(*(len(orbit(g,p))//gcd(len(orbit(g,p)),d) for p in all_p))
                       for g,d in ((9,da),(25,db)))
        assert period==size
        for i,j in product(range(size[0]),range(size[1])):
            low = any(val(p,(0,0),da*i,db*j)==z for p,z in lo.items())
            assert (not low) == (j==0 if size==(5,3) else i%3==0)
            if not low:
                assert sum(val(p,(0,0),da*i,db*j)==z for p,z in top.items())==1
        assert all(val(p,(0,0),1,0)!=z for p,z in (top|lo).items())
    p=31051
    H=orbit(pow(9,225,p),p)
    assert len(H)==23
    vset={v for v in orbit(25,p) if v!=1 and pow(v,3,p)==1}
    assert vset=={3087,27963}
    for v in vset:
        factors=[(pow((1+v)*h-v,23,p)-1)%p for h in H if h!=1]
        assert all(factors) and prod(factors)%p==8943
    for b_list,want in [((0,225,450),[[0],[],[]]),((0,675,1350),[[0],[0],[0]])]:
        assert [[r for r in range(23) if val(p,(0,0),225*r,b)==2] for b in b_list]==want
    assert all(val(q,(0,0),0,0)!=10 for q in (19,151,271))
    assert 3**6-1==2**3*7*13 and 5**6-1==2**3*3**2*7*31
    print('native: orders, P-proj 5/4/3/2, p31, both subgrids, p31051, M=3 OK')

def native_layers():
    """Compare full native fibres with both frozen R1 restricted grids.
    Project actual integer indices, keeping precisely the complete primary factor.
    """
    top={11:2,31:9,71:55,211:72,331:324}
    pset=(*top,7,43)
    powers={p:(orbit(9,p),orbit(25,p)) for p in pset}
    A,B=(lcm(*(len(pair[i]) for pair in powers.values())) for i in (0,1))
    assert A==B==1155 and (len(powers[331][0]),len(powers[331][1]))==(165,165)
    assert A==3*5*7*11
    # A row is stored as a bit mask in the *unpermuted* native b-coordinate.
    def hit_rows(p,z):
        aa,bb=powers[p]
        lookup={v:i for i,v in enumerate(bb)}
        b_masks=[sum(1<<i for i in range(k,B,len(bb))) for k in range(len(bb))]
        out=[]
        for x in aa:
            k=lookup.get((z-x)%p)
            out.append(0 if k is None else b_masks[k])
        return out
    whole=(1<<B)-1
    for z43 in (7,37):
        targets=top|{7:5,43:z43}
        hits={p:hit_rows(p,z) for p,z in targets.items()}
        for ell in (11,5):
            active={p for p,ab in powers.items() if any(len(o)%ell==0 for o in ab)}
            assert active==({331} if ell==11 else set(top))
            lo=set(pset)-active
            n=A//ell
            lower_A,lower_B=(lcm(*(len(powers[p][axis]) for p in lo)) for axis in (0,1))
            def projected(a,primes):
                mask=0
                for p in primes:
                    mask|=hits[p][a%len(hits[p])]
                return mask
            # Intersect all b-lifts to mark which prime-to-ell b-states fill.
            complete_b=[]
            for a0 in range(n):
                combined=whole
                for a in range(a0,A,n):
                    combined &= projected(a,active)
                bits=(1<<n)-1
                for k in range(ell):
                    bits &= combined>>(n*k)
                complete_b.append(bits)
            # The E to E_L projection is tested explicitly on its full fibres.
            D={(i,j) for i in range(n) for j in range(n) if (complete_b[i]>>j)&1}
            assert not D
            lower_surv={(i,j) for i in range(lower_A) for j in range(lower_B)
                        if not (projected(i,lo)>>j)&1}
            K={(i,j) for i in range(lower_A) for j in range(lower_B)
               if all((a,b) in D for a in range(i,n,lower_A) for b in range(j,n,lower_B))}
            escaped=sum((whole^projected(a,pset)).bit_count() for a in range(A))
            assert (escaped==0)==(lower_surv<=K)
            assert escaped>0 and (1%lower_A,0) in lower_surv and not K
            print('R1 native:',z43,'factor',ell,'D/K empty, survivors',escaped)


def resultant_check():
    """Independently verify the frozen p=31051 three-phase obstruction in
    the group ring (integer resultants), without its supplied product 8943."""
    from itertools import combinations
    M,p=23,31051
    H=orbit(pow(9,225,p),p)
    subsets=set(combinations(range(M),3))
    representatives=[]
    while subsets:
        S=min(subsets)
        family={tuple(sorted((a*r+b)%M for r in S))
                for a in range(1,M) for b in range(M)}
        assert family<=subsets
        subsets.difference_update(family)
        # Multiplication by F_S in Z[X]/Phi_23, with columns X^j F_S.
        poly=[0]*M
        for i in S:
            poly[(2*i)%M]+=3
            for j in S:
                poly[(i+j)%M]-=1
        matrix=[]
        for i in range(M-1):
            matrix.append([poly[(i-j)%M]-poly[(M-1-j)%M] for j in range(M-1)])
        # Fraction-free determinant, with row pivoting.
        d,sign=1,1
        for j in range(M-2):
            pivot=next(i for i in range(j,M-1) if matrix[i][j])
            if j!=pivot:
                matrix[j],matrix[pivot]=matrix[pivot],matrix[j]
                sign=-sign
            u=matrix[j][j]
            for i in range(j+1,M-1):
                for k in range(j+1,M-1):
                    w=matrix[i][k]*u-matrix[i][j]*matrix[j][k]
                    assert w%d==0
                    matrix[i][k]=w//d
            d=u
        determinant=sign*matrix[-1][-1]
        values=[(3*sum(x*x for x in t)-sum(t)**2)%p for t in
                ([H[(r*j)%M] for r in S] for j in range(1,M))]
        assert determinant%p==prod(values)%p!=0
        representatives.append((S,len(family),determinant%p))
    # Check all individual root triples without using orbit reduction.
    assert all((3*sum(x*x for x in t)-sum(t)**2)%p for t in combinations(H,3))
    assert sum(n for _,n,_ in representatives)==1771
    print('p31051: all 1771 triples fail the moment equation;',representatives)



def panels():
    A,B=(lcm(*(v[k] for v in P18)) for k in (1,2))
    tail=sum((F(1,max(i,j)) for p,i,j,_ in P18 if p not in (7,11,19,43)),F())
    sigma=(1-F(569,1323))*F(22,25)-tail
    assert (A,B,tail)==(19554315445665,315,F(3098101241374,19554315445665))
    assert sigma==F(26090215879394,76044560066475)>F(1,3)
    assert (ceil(sigma*B),ceil(sigma*A))==(109,6708912654702)
    z=labels(P18)
    assert not survivors(P18,(0,0),z,0)
    z[23311]=10
    assert survivors(P18,(0,0),z,0)=={274}
    assert survivors(P18,(0,0),z,1)=={b for b in range(315) if b%9}
    nine=P10[:-1]
    z=labels(P10)
    kept=survivors(nine,(0,0),z,0)
    assert len(kept)==28 and {b for b in kept if b%3!=2}=={79}
    sharp=z|{1171:val(1171,(0,0),0,2),169831:val(169831,(0,0),0,38)}
    assert len(survivors(nine,(0,0),sharp,0))==24
    B9,B10=(lcm(*(i for _,i,_,_ in data)) for data in (nine,P10))
    J=B10//123
    assert (B9,B10,J)==(950453595,2851360785,23181795)
    assert B9==3**4*5*7*13*17*37*41 and B10==3*B9
    assert A==3**3*5*7*11*13*17*31*37*41*181
    assert [i//gcd(i,J) for _,i,_,_ in P10]==[1,1,1,1,41,1,1,1,1,3]
    assert z[487]==61
    hits=lambda p,b:[j for j in range(123) if val(p,(0,0),J*j,b)==z[p]]
    assert hits(5167,4)==[0,41,82] and hits(487,25)==list(range(0,123,3))
    census=[survivors(P10,(0,0),z,J*j) for j in range(123)]
    assert [j for j,s in enumerate(census) if len({b%3 for b in s})<2]==[0]
    assert len(census[0])==27 and {b%3 for b in census[0]}=={2}
    assert [sum((F(gcd(d,k),k) for _,_,k,_ in nine if d%k),F())
            for d in (1,5)]==[F(29,27),F(23,27)]
    print('panels: sigma, 109/6708912654702, 0/1/280, 28/24, 27, 122 of 123 OK')

def phase():
    # Use the native coordinates to test the hand proof as well as the maxima.
    for c in CLASSES:
        for p,k,slope in [(7,3,2),(19,9,4),(43,21,4)]:
            assert pow(9,slope,p)==25%p
            hits=[0]*p
            chi=lambda x: 1 if pow(x,(p-1)//2,p)==1 else -1
            s,t=chi(3**c[0]),chi(5**c[1])
            for a,b in product(range(k),repeat=2):
                z=val(p,c,a,b)
                hits[z]+=1
                if z==0:
                    assert (2*a+c[0]-slope*(2*b+c[1]))%k==0
            assert hits[0] in (0,k)
            assert all(4*hits[z]==p-2-(s+t)*chi(z)+s*t for z in range(1,p))
    for c,expected in [((0,1),{2:1,10:1,19:1}),((1,0),{0:3,16:2,18:2,28:2})]:
        points={z:[] for z in range(31)}
        for a,b in product(range(15),range(3)):
            points[val(31,c,a,b)].append((a,b))
        out={z:sum(val(7,c,a,b)==0 for a,b in group)
             for z,group in points.items() if len(group)==3}
        assert out==expected
    roots={v for v in range(1,43) if pow(v,7,43)==1}
    signed=roots|{-v%43 for v in roots}
    assert len({z*v%43 for z in (1,9,38) for v in signed})==42
    for z,u,v in [(1,1,17),(9,9,0),(38,12,9)]:
        assert (pow(9,4*v,43)-pow(9,u,43))%43==z and (u-2*v)%3==0
    print('phase: character formula, common-3 slopes, 31 overlaps, 43 witnesses OK')

def masks(p,c,n):
    # One bit per actual point; one integer per original target label.
    nbytes=(n*n+7)//8
    data=[bytearray(nbytes) for _ in range(p)]
    rows=[3**c[0]*pow(9,i,p) for i in range(n)]
    cols=[5**c[1]*pow(25,j,p) for j in range(n)]
    for i,x in enumerate(rows):
        for j,y in enumerate(cols):
            b=i*n+j
            data[(x+y)%p][b//8] |= 1<<(b%8)
    return [int.from_bytes(v,'little') for v in data]

def sharp():
    expected=[(1205,43790),(1673,52878),(1701,53739),(1398,48657)]
    for c,(target3,target5) in zip(CLASSES,expected):
        # Process *all* raw labels, even equal or empty masks; no cell profiles.
        m7,m19,m43,m11,m31=(masks(p,c,315) for p in (7,19,43,11,31))
        scale=(315//63)**2
        best3=best4=best5=-1
        win3=win5=0
        first3=first5=None
        for i,a in enumerate(m7):
            for j,b in enumerate(m19):
                ab=a|b
                for k,d in enumerate(m43):
                    triple=ab|d
                    count=triple.bit_count()
                    if count>best3:
                        best3,win3,first3=count,0,(i,j,k)
                    if count==best3:
                        win3+=1
                    for l,e in enumerate(m11):
                        four=triple|e
                        best4=max(best4,four.bit_count())
                        for h,f in enumerate(m31):
                            count=(four|f).bit_count()
                            if count>best5:
                                best5,win5,first5=count,0,(i,l,j,h,k)
                            if count==best5:
                                win5+=1
        assert (best3,best5)==(scale*target3,target5)
        if c==(1,0):
            assert (first3,win3)==((0,0,0),1)
            assert (first5,win5)==((0,6,0,23,0),1)
            assert F(best4,315**2)==F(87,175)
        assert F(best4,315**2)<=F(87,175)
        print('sharp:',c,'max3/3969, max4/99225, max5/99225:',
              best3//scale,best4,best5,'number of ties (3,5):',win3,win5,flush=True)

def row_shapes():
    """Exhaust exactly the six pure prefix labels in the frozen 9/10 panels.
    Missing row hit is label -1. Mixed primes are handled by the clean-cell proof.
    Check both directions of the necessary tree shape and its two forced residues.
    """
    full=(1<<27)-1
    periods=(3,9,9,27,27,27)
    mask={k:{r:sum(1<<t for t in range(r,27,k)) for r in range(k)}
          for k in set(periods)}
    for table in mask.values():
        table[-1]=0
    digit=list(mask[3][r] for r in range(3))
    counts=[0,0]
    bad=0
    min_nine=27
    for r7,r19,r51,r16,r27 in product(*(range(-1,k) for k in periods[:-1])):
        counts[0]+=1
        nine=full^(mask[3][r7]|mask[9][r19]|mask[9][r51]|mask[27][r16]|mask[27][r27])
        min_nine=min(min_nine,nine.bit_count())
        assert nine.bit_count()>9
        for r48 in range(-1,27):
            counts[1]+=1
            left=nine & ~mask[27][r48]
            confined=left in digit
            # If survivors in one digit, the clean cell always retains >=9.
            assert left.bit_count()>=9
            valid=(min(r7,r19,r51,r16,r27,r48)>=0 and r19!=r51
                   and r19%3==r51%3!=r7 and r16%9==r27%9==r48%9
                   and r16%3==r19%3 and r16%9 not in (r19,r51)
                   and len({r16,r27,r48})==3)
            assert confined==valid
            if confined:
                bad+=1
                missing9={r for r in range(r19%3,9,3)}-{r19,r16%9}
                missing27={r for r in range(r16%9,27,9)}-{r16,r27}
                assert missing9=={r51} and missing27=={r48}
    assert (counts,min_nine,bad)==([313600,8780800],10,216)
    print('row shapes: 313600 nine, 8780800 ten; clean minimum 10; 216 exact tilings')


def fixed_row_groups():
    """All rows of six pure prefixes, for the given ten-prime target vector.
    The mixed/5-only events leave a clean mod-5 cell on every row (see report).
    """
    pure=[row for row in P10 if row[2] in (3,9,27)]
    period=lcm(*(i for _,i,_,_ in pure))
    J=23181795
    assert (period,gcd(J,period))==(49815,405)
    z=labels(P10)
    tables=[]
    for p,h,k,_ in pure:
        log={v:i for i,v in enumerate(orbit(25,p))}
        clear=[sum(1<<j for j in range(r,27,k)) for r in range(k)]
        tables.append([clear[log[y]] if y in log else 0
                       for y in ((z[p]-x)%p for x in orbit(9,p))])
    bad=set()
    full=(1<<27)-1
    digits={sum(1<<j for j in range(r,27,3)) for r in range(3)}
    for a in range(period):
        keep=full
        for table in tables:
            keep &= ~table[a%len(table)]
        if keep in digits:
            bad.add(a)
    counts=[sum((a+J*j)%period in bad for j in range(123)) for a in range(405)]
    assert max(counts)==1 and sum(counts)==len(bad) and 0 in bad
    print('fixed ten: 49815 pure rows;',len(bad),'confined;',sum(v==1 for v in counts),
          'of 405 offset classes have one, remainder zero; maximum 1')

def compare_reference(path):
    import importlib.util
    spec=importlib.util.spec_from_file_location('frozen_fibrekit',path)
    ref=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    assert ref.CLASSES==CLASSES
    for p,_,_,_ in (*P18,*P10):
        assert ref.is_inert(p) and ref.periods(p)==(len(orbit(9,p)),len(orbit(25,p)))
    for p in (7,11,19,31,43):
        h,k=ref.periods(p)
        for c in CLASSES:
            groups=[set() for _ in range(p)]
            for a,b in product(range(h),range(k)):
                groups[val(p,c,a,b)].add((a,b))
            assert [len(g) for g in groups]==ref.fibre_counts(p,c)
            for z,group in enumerate(groups):
                assert group==set(ref.fibre(p,c,z))
    print('fibrekit: 444 native fibres on 5 primes and 4 parities, plus panel orders OK')


if __name__=='__main__':
    choices={'native':native,'layers':native_layers,'resultant':resultant_check,'panels':panels,'phase':phase,'shape':row_shapes,'groups':fixed_row_groups,'sharp':sharp}
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',nargs='?',default='all',choices=['all',*choices])
    ap.add_argument("--reference",help="optional path to the supplied fibrekit.py")
    args=ap.parse_args()
    mode=args.mode
    if not __debug__:
        raise RuntimeError('Run without -O so all checks execute.')
    if args.reference:
        compare_reference(args.reference)
    for name,test in choices.items():
        if mode in ('all',name):
            start=perf_counter()
            test()
            print(name,'seconds',round(perf_counter()-start,6),flush=True)
