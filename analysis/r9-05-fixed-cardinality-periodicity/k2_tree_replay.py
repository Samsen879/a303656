#!/usr/bin/env python3
"""Standalone verification of the complete K=2 cyclotomic tree.

No symbolic algebra dependency and no imports from the theorem producer.
"""
from math import gcd,lcm,isqrt,prod
import json


def check(x,msg):
    if not x:raise ArithmeticError(msg)


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def val(x,p):
    if x==0:return None
    e=0
    while x%p==0:x//=p;e+=1
    return e


def order(b,m):
    if m==1:return 1
    check(gcd(b,m)==1,'nonunit order')
    y=b%m;k=1
    while y!=1:y=y*b%m;k+=1
    return k


def powval(b,k,p):
    e=0;M=p
    while pow(b,k,M)==1:e+=1;M*=p
    return e


def jacobsthal(R):
    if R==1:return 1
    units=[x for x in range(R) if gcd(x,R)==1]
    return max(b-a for a,b in zip(units,units[1:]+[units[0]+R]))


def node(P):
    L=lcm(*(order(5,p) for p in P)) if P else 1
    a={p:powval(5,L,p) for p in P};E=prod(p for p in P if a[p]%2);R=prod(P)
    h2=2+val(L,2);N=2**h2*prod(p**(a[p]-a[p]%2) for p in P)
    gamma=val(N,3);C=gamma+order(3,N//3**gamma);D=order(5,N)
    j=jacobsthal(R);B=D-1+L*(4*E*j-1);Delta=4*L*R*E
    def bad(x):
        e=val(x,2)
        if e is not None and e<=h2-2 and (x//2**e)%4==3:return True
        return any((e:=val(x,p)) is not None and e<a[p] and e%2 for p in P)
    Z=[]
    for n in range(N):
        if all(bad(n-pow(3,c,N)-pow(5,d,N)) for c in range(C) for d in range(D)):
            Z.append(n)
    check(not bad(0),'zero residual semantics')
    aliases=[]
    for c,d in ((1,2),(3,0)):
        cc=c if c<gamma else gamma+(c-gamma)%(C-gamma)
        dd=d%D
        check((pow(3,cc,N)+pow(5,dd,N))%N==28%N,'original28 phase transfer')
        aliases.append({'original_label':[c,d],'phase_label':[cc,dd],'shift':28})
    return {'P':P,'L0':L,'a':a,'N':N,'C':C,'D':D,'R':R,'E':E,
            'jacobsthal':j,'B':B,'Delta':Delta,'Z':Z,'shift28_labels':aliases}


factors72={2:5,3:3,7:1,13:1,19:1,31:1,37:1,73:1,313:1,601:1,
           829:1,5167:1,543097:1,390001:1,6597973:1,1503418321:1}
check(prod(p**e for p,e in factors72.items())==5**72-1,'complete product')
check(all(prime(p) for p in factors72),'full deterministic primality')
check(5**4-1==2**4*3*13,'root factor4')
check(5**8-1==2**5*3*13*313,'root factor8')
check(all(prime(p) for p in (2,3,13,313)),'root primality')
inert=[p for p in factors72 if p%4==3]
check(inert==[3,7,19,31,5167],'complete inert support')
nodes=[node(P) for P in [[],[3],[3,7],[3,19],[3,31],[3,5167]]]
check(nodes[0]['Delta']==4 and nodes[1]['Delta']==72,'branch periods')
check(all(not z['Z'] for z in nodes),'nonempty global obstruction')
for z in nodes:
    k=2-len(z['P']);z['k']=k;z['height_c_exponent']=z['C']-1
    z['height_5_exponent']=z['B']+k*z['Delta']
check([z['height_5_exponent'] for z in nodes]==[11,119,503,12299,2231,3348203],
      'height exponents')
check(all(z['height_c_exponent']<=3 for z in nodes),'height comparison')
check(nodes[-1]['height_c_exponent']==3,'largest exact height')
result={'status':'PASS','K':2,'tree_node_count':6,'full_factorization_5_pow72_minus1':factors72,
        'nodes':nodes,'tail_modulus':lcm(*(z['N'] for z in nodes)),
        'tail_residue_union':[],'generic_tail_height':'27+5^3348203',
        'finite_interval_below_generic_height_executed':False,
        'scope':'All prime values unbounded; complete original active menu; at most2 explicit inert primes plus Q4.'}
from pathlib import Path
Path(__file__).with_name('k2_tree_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
