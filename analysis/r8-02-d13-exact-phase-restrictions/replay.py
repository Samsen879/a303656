"""Cold exact verification of the joint-root power-lattice certificates.

Every integer row is accepted through its expansion in q-P(z), with exact
divisibility by M**(s-i).  No reduction algorithm or floating point is used.
"""
from datetime import datetime, timezone
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path
from time import perf_counter, process_time
import json
import sys

from source_data import build, exact, hs, val
if not __debug__:
    raise SystemExit('Run with assertions enabled; do not use -O.')

def asint(x):
    return int(x,16) if isinstance(x,str) else x

def need(ok, why):
    if not ok:
        raise AssertionError(why)

def mul(a,b,M):
    ans=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            ans[i+j]=(ans[i+j]+x*y)%M
    return ans

def constant_in_row_span(rows,p):
    """Return independently reconstructed coefficients for 1, or None."""
    if not rows:
        return None
    m,n=len(rows),len(rows[0])
    a=[[x%p for x in row] for row in rows]
    transform=[[int(i==j) for j in range(m)] for i in range(m)]
    pivots=[];rank=0
    for col in range(n):
        hit=next((i for i in range(rank,m) if a[i][col]),None)
        if hit is None:
            continue
        a[rank],a[hit]=a[hit],a[rank]
        transform[rank],transform[hit]=transform[hit],transform[rank]
        inv=pow(a[rank][col],-1,p)
        a[rank]=[x*inv%p for x in a[rank]]
        transform[rank]=[x*inv%p for x in transform[rank]]
        for i in range(m):
            if i==rank:
                continue
            v=a[i][col]
            if v:
                a[i]=[(x-v*y)%p for x,y in zip(a[i],a[rank])]
                transform[i]=[(x-v*y)%p for x,y in zip(transform[i],transform[rank])]
        pivots.append(col);rank+=1
        if rank==m:
            break
    target=[1]+[0]*(n-1);coeff=[0]*m
    for i,col in enumerate(pivots):
        u=target[col]
        target=[(x-u*y)%p for x,y in zip(target,a[i])]
        coeff=[(x+u*y)%p for x,y in zip(coeff,transform[i])]
    if any(target):
        return None
    result=[sum(v*row[j] for v,row in zip(coeff,rows))%p for j in range(n)]
    need(result==[1]+[0]*(n-1),'independent constant combination')
    return dict(prime=p,coefficients=coeff,rank=rank)

def finite_zero_check(rows,mons,p,zdata):
    """Further exact contradiction, after all rows became integer zero."""
    q_unit=zdata['alpha']//zdata['g']%p!=0
    w_unit=(3*zdata['N'])%p!=0
    qvals=list(range(1 if q_unit else 0,p))
    zvals=sorted({w*w%p for w in range(1 if w_unit else 0,p)})
    reduced=[[v%p for v in row] for row in rows]
    maxq=max(i for i,j in mons);maxz=max(j for i,j in mons)
    possible=[]
    for q in qvals:
        qp=[pow(q,i,p) for i in range(maxq+1)]
        for zz in zvals:
            zp=[pow(zz,j,p) for j in range(maxz+1)]
            v=[qp[i]*zp[j]%p for i,j in mons]
            if all(sum(a*b for a,b in zip(row,v))%p==0 for row in reduced):
                possible.append((q,zz))
    return dict(prime=p,q_nonzero_required=q_unit,w_nonzero_required=w_unit,
                z_required_square=True,points_tested=len(qvals)*len(zvals),
                surviving_pairs=possible)

def contract(d,z):
    branch=d['branch'];r0=d['r0'];rmax=d['rmax'];K=d['K']
    degree=d['degree'];s=d['power'];t=d['shift']
    need(branch in ('F','G'),'stock branch')
    physical_max=4732 if branch=='F' else 4729
    need(0<r0<=rmax<=physical_max<z['m']//2,'original phase interval')
    need(d['m']==z['m'],'wrong m')
    need(degree>=1 and s>=1 and t>=0,'power-lattice index range')
    c0=3**r0*z['G'];c=c0 if branch=='F' else 13*c0
    H=(isqrt(z['L0']**2+z['alpha'])-z['L0'])//z['g']
    a0=exact(z['alpha'],z['g']);M=3**K
    need(3**4732*z['G']<=z['t1']<3**4733*z['G'],'F physical maximum')
    need(3**17880*z['F']*z['N']<z['t0']<=3**17881*z['F']*z['N'],'G physical maximum')
    if branch=='F':
        lo=(z['t0']+c0-1)//c0;hi=z['t1']//c0
        taus=(r0,rmax)
    else:
        D=exact(z['S'],c0)
        lo=(D+z['t1']-1)//z['t1'];hi=D//z['t0']
        taus=(z['m']-rmax,z['m']-r0)
    need((d['tau_min'],d['tau_max'])==taus,'wrong tau transformation')
    need((asint(d['lo']),asint(d['hi']))==(lo,hi),'two true endpoints')
    need(1<=lo<=hi,'nonempty positive box')
    need(K<=2*(z['m']-rmax) and K<=2*z['m'],'unpaid opposite-axis or quartic term')
    need(asint(d['U'])==z['U'] and asint(d['a0'])==a0,'fixed U/a0')
    need(asint(d['c'])==c and asint(d['mod'])==M,'original c/M')
    need(asint(d['qbound'])==H,'integer height from original L window')
    need(asint(d['Lbound'])==-z['L0'],'L bound')
    need(asint(d['Mbound'])==isqrt(z['L0']**2+z['alpha']),'M bound')
    P=list(map(asint,d['coeffs']))
    need(len(P)==degree+1,'P polynomial length')
    identity=mul(mul(P,P,M),[104*z['U']%M,-4*c*c%M],M)
    identity[0]=(identity[0]-a0*a0)%M
    need(not any(identity),'polynomial inverse-square identity')
    need(P[0]%3==2 and all(v%3==0 for v in P[1:]),'unique 3-adic root')
    fullmons=[(i,j) for i in range(s+1) for j in range(degree*(s-i)+t+1)]
    mons=[tuple(v) for v in d['monomials']]
    need(bool(mons) and mons[0]==(0,0),'constant monomial must be first')
    need(mons==sorted(set(mons)),'duplicate or unordered monomials')
    need(all(v in fullmons for v in mons),'monomial exceeds declared power support')
    W=[H**i*hi**(2*j) for i,j in mons]
    need(list(map(asint,d['weights']))==W,'all integer box weights')
    return dict(branch=branch,r0=r0,rmax=rmax,K=K,degree=degree,s=s,t=t,
                H=H,lo=lo,hi=hi,M=M,P=P,mons=mons,W=W,taus=taus,
                full_support=(mons==fullmons))

def verify(d,z):
    c=contract(d,z)
    s,M,P,mons,W=c['s'],c['M'],c['P'],c['mons'],c['W']
    matrices=[];norms=[];bound=M**s
    need(len(d['certificate'])>0,'missing proof rows')
    powers={}
    for i in range(s):
        modulus=M**(s-i)
        pp=[[1]]
        for e in range(1,s-i+1):
            pp.append(mul(pp[-1],P,modulus))
        powers[i]=(modulus,pp)
    for record in d['certificate']:
        row=list(map(asint,record['coefficients']))
        need(len(row)==len(mons),'row monomial count')
        # Taylor expansion in f=q-P(z), without factorial divisions.
        for i in range(s):
            modulus,pp=powers[i]
            terms={}
            for coefficient,(a,b) in zip(row,mons):
                if a<i or not coefficient:
                    continue
                u=coefficient*comb(a,i)%modulus
                for j,v in enumerate(pp[a-i]):
                    terms[b+j]=(terms.get(b+j,0)+u*v)%modulus
            need(not any(terms.values()),f'row fails f^{i} divisibility')
        norm=sum(abs(v)*w for v,w in zip(row,W))
        need(asint(record['norm'])==norm,'reported full-box norm changed')
        # Long exploration rows have no logical force and are never used.
        if norm<bound:
            matrices.append(row);norms.append(norm)
    need(bool(matrices),'no row paid by the real integer box')
    mode=None;proof=None
    for p in (101,103,107,109,113):
        proof=constant_in_row_span(matrices,p)
        if proof is not None:
            mode='independent_constant_row_combination'
            break
    if mode is None:
        for p in (2,5,7,11,17,19,23,31,37,47,101):
            proof=finite_zero_check(matrices,mons,p,z)
            if not proof['surviving_pairs']:
                mode='finite_field_empty_zero_set_after_integer_height'
                break
    need(mode is not None,'short rows do not certify a contradiction')
    Si=sum(i for i,j in mons);Sj=sum(j for i,j in mons)
    # Necessary determinant gate for ANY all-short full-rank certificate
    # in this exact triangular module; passing it is not a proof alone.
    determinant_gate_left=M**Si
    determinant_gate_right=c['H']**Si*c['hi']**(2*Sj)
    return dict(branch=c['branch'],depth_interval=[c['r0'],c['rmax']],
        tau_interval=list(c['taus']),K=c['K'],degree=c['degree'],power=s,shift=c['t'],
        ambient_monomials=len(mons),proof_rows=len(matrices),norm_bits=[v.bit_length() for v in norms],
        modulus_power_bits=bound.bit_length(),
        min_margin_bits=bound.bit_length()-max(v.bit_length() for v in norms),
        exact_strict_binary_margin=min(((bound-1)//v).bit_length()-1 for v in norms if v),
        proof_mode=mode,independent_modular_contradiction=proof,
        Si=Si,Sj=Sj,all_original_endpoint_and_integer_conditions_retained=True,
        full_module_determinant_necessary_gate=(determinant_gate_left>determinant_gate_right if c['full_support'] else None),
        full_triangular_support=c['full_support'],
        conclusion='No original simultaneous integer roots in the declared original stock depth interval.')

def coverage(rows,branch):
    top=4732 if branch=='F' else 4729
    intervals=[r['depth_interval'] for r in rows if r['branch']==branch]
    frontier=top
    while True:
        eligible=[lo-1 for lo,hi in intervals if lo<=frontier<=hi]
        if not eligible:
            break
        new=min(eligible)
        if new>=frontier:
            break
        frontier=new
    return dict(branch=branch,original_physical_max_depth=top,
                certified_excluded_contiguous_depths=[frontier+1,top] if frontier<top else [],
                necessary_max_remaining_depth=frontier,
                no_statement_below_this_depth=True)

def run(paths):
    start=datetime.now(timezone.utc).isoformat();tw,tc=perf_counter(),process_time()
    z=build();receipts=[]
    for path in paths:
        raw=Path(path).read_bytes();d=json.loads(raw)
        r=verify(d,z);r.update(file=Path(path).name,sha256=sha256(raw).hexdigest())
        receipts.append(r)
    return dict(started_utc=start,finished_utc=datetime.now(timezone.utc).isoformat(),
                wall_seconds=perf_counter()-tw,cpu_seconds=process_time()-tc,
                source_U_hex_sha256=hs(z['U']),certificates=receipts,
                coverage=[coverage(receipts,b) for b in ('F','G')])

def global_coset_scope(z):
    """Arithmetic premises for the proved global coset theorem.

    The component-map lemma and geometric automorphism argument are in
    proofs/GLOBAL_COSET_QUANTIFIERS.md and GENUS2_AUTOMORPHISM_AUDIT.md.
    No group-basis, rank, saturation or rational-point oracle is used.
    """
    from itertools import product
    a=z['anchors'][0];L,M,T,V=[a[k] for k in ('L','M','T','V')]
    alpha,beta,gamma=z['alpha'],z['beta'],z['gamma']
    W=M-L;X=-2*L*W;Y=4*W**3*T*V
    need(X>0 and Y>0 and X+alpha==W*W,'actual rational Qplus')
    need(Y*Y==(X+alpha)*(X*X-4*beta*(X+alpha))*(X*X-4*gamma*(X+alpha)),
         'Qplus genus-two equation')
    need(X*X==4*(X+alpha)*L*L,'Qplus common x')
    need(X*Y==8*(X+alpha)**2*(-L*T*V),'Qplus E2 image is -P2')
    need((X+2*alpha)*Y==8*(X+alpha)**2*M*T*V,'Qplus E4 image is P4')
    n=2*z['m'];anchor=(val((V+T)**2,3),val((V-T)**2,3))
    need(anchor==(6248,38972),'actual anchor components')
    Dplus=(-anchor[0]%n,anchor[1]);target=tuple(-35*k%n for k in Dplus)
    need(Dplus==(38972,38972) and target==(37800,37800),'actual coset representative')
    hits=[]
    for branch,phases in [('F',range(4733)),('G',range(17881,z['m']+1))]:
        for tau in phases:
            for e2,e4 in product((-1,1),repeat=2):
                kappa=(0,0) if tau in (0,z['m']) else (-2*e2*tau%n,-2*e4*tau%n)
                if kappa==target:
                    hits.append(dict(branch=branch,tau=tau,depth=min(tau,z['m']-tau),
                                     signs_mod3=[e2%3,e4%3]))
    need(hits==[dict(branch='F',tau=3710,depth=3710,signs_mod3=[1,1]),
                dict(branch='G',tau=18900,depth=3710,signs_mod3=[2,2])],
         'all original phase matches')
    old={tuple(e*v%n for e,v in zip(signs,anchor)) for signs in product((-1,1),repeat=2)}
    new={tuple(e*v%n for e,v in zip(signs,target)) for signs in product((-1,1),repeat=2)}
    need(old.isdisjoint(new),'automorphism orbits')
    counts=[]
    for roots in [(0,beta%59,gamma%59),(beta%59,-alpha%59,gamma%59)]:
        need(len(set(roots))==3,'good reduction at 59')
        count=1
        for x in range(59):
            rhs=1
            for r in roots:rhs=rhs*(x-r)%59
            count+=1 if rhs==0 else 2 if pow(rhs,29,59)==1 else 0
        counts.append(count)
    need(counts==[72,60],'independent ordinary/supersingular counts')
    return dict(representative='-35[eta(Q_anchor)-infinity]',
                representative_is_rational_Jacobian_class=True,
                representative_is_not_asserted_to_be_a_curve_point=True,
                target_components=list(target),all_original_phase_matches=hits,
                automorphism_orbits_disjoint=True,good_reduction_counts_at_59=counts)

def mutation_checks(paths):
    from copy import deepcopy
    z=build();base=json.loads(Path(paths[0]).read_text());out=[]
    def reject(label,edit):
        d=deepcopy(base);edit(d)
        try:
            verify(d,z)
        except (AssertionError,ArithmeticError,ValueError) as exc:
            out.append(dict(mutation=label,rejected=True,reason=str(exc)))
        else:
            raise AssertionError('Rejected-data control was accepted: '+label)
    def alter_hex(d,key,amount):d[key]=format(asint(d[key])+amount,'x')
    reject('lower_endpoint_changed',lambda d:alter_hex(d,'lo',-1))
    reject('upper_endpoint_changed',lambda d:alter_hex(d,'hi',-1))
    reject('integer_q_height_understated',lambda d:alter_hex(d,'qbound',-1))
    reject('receiver_changed',lambda d:alter_hex(d,'U',2))
    reject('Hensel_polynomial_changed',lambda d:d['coeffs'].__setitem__(0,format(asint(d['coeffs'][0])+3,'x')))
    reject('coefficient_changed',lambda d:d['certificate'][0]['coefficients'].__setitem__(0,format(asint(d['certificate'][0]['coefficients'][0])+1,'x')))
    reject('norm_changed',lambda d:d['certificate'][0].__setitem__('norm',format(asint(d['certificate'][0]['norm'])-1,'x')))
    reject('reverse_axis_precision_unpaid',lambda d:d.__setitem__('K',2*(z['m']-d['rmax'])+1))
    def constant_row(d,value):
        d['certificate']=[dict(coefficients=[format(value,'x')]+['0']*(len(d['monomials'])-1),norm=format(value,'x'))]
    reject('zero_polynomial_has_no_contradiction',lambda d:constant_row(d,0))
    reject('norm_equals_modulus_is_not_strict',lambda d:constant_row(d,3**(d['K']*d['power'])))
    return out

def main():
    import argparse
    parser=argparse.ArgumentParser(description='Exact standard-library R8-02 replay; no LLL needed.')
    parser.add_argument('--all',action='store_true',help='Verify all phase intervals, not only the selected global coset.')
    parser.add_argument('--mutations',action='store_true',help='Run rejection controls after the mathematical replay.')
    args=parser.parse_args()
    here=Path(__file__).resolve().parent;certdir=here/'certificates'
    names=['power_F3710_d4_s2_t0_one_row.json','power_G3708_d4_s2_t0_one_row.json']
    paths=sorted(certdir.glob('*_one_row.json')) if args.all else [certdir/n for n in names]
    result=run(paths);scope=global_coset_scope(build())
    for hit in scope['all_original_phase_matches']:
        need(any(r['branch']==hit['branch'] and r['depth_interval'][0]<=hit['depth']<=r['depth_interval'][1]
                 for r in result['certificates']),'coset phase is not covered by an authenticated interval')
    result['selected_global_coset']=scope
    result['original_integer_intersection_of_selected_coset']='PROVED_EMPTY'
    result['does_not_prove_all_original_stock_axes_absent']=True
    if args.all:
        caps={v['branch']:v['necessary_max_remaining_depth'] for v in result['coverage']}
        start=max(caps.values())+1;start+=start%2
        rr=list(range(start,4733,2));inverse=pow(1562,-1,11305)
        need(inverse==5363,'global representative inverse')
        for r in rr:need(((r//2*inverse)%11305)*38972%45220==(-2*r)%45220,'family representative')
        result['additional_nonempty_global_cosets_excluded']=dict(
            even_depths=[start,4732],count=len(rr),representative='((5363*r/2) mod 11305) Dplus',
            scope='Original integer intersection only; no assertion of a rational curve point in each coset.')
    if args.mutations:result['rejection_controls']=mutation_checks(paths)
    result['completed_utc']=datetime.now(timezone.utc).isoformat()
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()

