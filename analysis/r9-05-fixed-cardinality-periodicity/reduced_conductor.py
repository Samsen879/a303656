#!/usr/bin/env python3
"""Parity-adaptive refinement: keep L0 and round the conductor DOWN.

No original representability is inferred from a finite palette escape.
Modular verification avoids materializing enormous signed residuals.
"""
from math import prod
import json
import finite_palette as common


def parameters(P):
    old = common.data(P)
    a = old['h0']; L0 = old['L0']; h2 = old['h2']
    E = prod(p for p in P if a[p]%2)
    N = 2**h2 * prod(p**(a[p]-a[p]%2) for p in P)
    gamma = common.vp(N,3)
    C = gamma+common.order(3,N//3**gamma)
    D = common.order(5,N)
    common.require(L0%D==0, 'reduced period')
    T = 4*prod(P)*E
    return {'P':P,'L0':L0,'a':a,'hp':old['h'],'h2':h2,'E':E,
            'N':N,'C':C,'D':D,'T':T,'old_M':old['M'],
            'c_max':C-1,'d_max':D-1+L0*(T-1)}


def low(r,z):
    k=common.vp(r,2)
    if k is not None and k<=z['h2']-2 and (r//2**k)%4==3:
        return True
    return any((k:=common.vp(r,p)) is not None and k<z['a'][p] and k%2
               for p in z['P'])


def crt(parts):
    x,M=0,1
    for r,m in parts:
        x += M*((r-x)*pow(M,-1,m)%m)
        M *= m
    return x,M


def smooth(n,c,d,z):
    r=n-3**c-5**d
    common.require(not low(r,z),'precondition')
    h2=z['h2'];L0=z['L0']
    u2=((pow(5,L0,2**(h2+2))-1)//2**h2)%4
    k=common.vp(r,2)
    if k is not None and k<=h2-2:
        t2=0
    elif k==h2-1:
        t2=(((r//2**k)%4-1)//2)%2
    else:
        t2=((r//2**h2)-1)*pow(u2,-1,4)%4
    parts=[(t2,4)];locals=[]
    for p in z['P']:
        a=z['a'][p];e=common.vp(r,p)
        pm=p**(1+a%2)
        if e is not None and e<a:
            t=0
            locals.append({'p':p,'a':a,'mode':'preserve','local_t':t,'modulus':pm})
            parts.append((t,pm));continue
        m=p**(a+2)
        g=pow(5,L0,m)
        u=((g-1)//p**a)%p
        inv=pow(pow(5,d,p)*u,-1,p)
        if a%2==0:
            t=((r//p**a)-1)*inv%p
            locals.append({'p':p,'a':a,'mode':'even_target','local_t':t,'modulus':pm})
        else:
            t0=(r//p**a)*inv%p
            rr=(r-pow(5,d,m)*(pow(g,t0,m)-1))%m
            common.require(rr%p**(a+1)==0,'first lift')
            j=((rr//p**(a+1))-1)*inv%p
            t=t0+p*j
            locals.append({'p':p,'a':a,'mode':'odd_then_lift','t0':t0,'j':j,
                           'local_t':t,'modulus':pm})
        parts.append((t,pm))
    t,T=crt(parts)
    common.require(T==z['T'] and 0<=t<T,'CRT range')
    newd=d+L0*t
    valuations={}
    for p in z['P']:
        h=z['hp'][p];m=p**(h+1)
        rr=(n-pow(3,c,m)-pow(5,newd,m))%m
        e=common.vp(rr,p)
        common.require(e is not None and e<=h and e%2==0,'odd local target')
        valuations[p]=e
    m=2**(h2+2)
    rr=(n-pow(3,c,m)-pow(5,newd,m))%m
    k=common.vp(rr,2)
    common.require(k is not None and k<=h2 and (rr//2**k)%4==1,'Q4 target')
    valuations[2]=k
    if newd<=4000:
        exact=n-3**c-5**newd
        common.require(exact!=0,'exact zero')
        common.require({p:common.vp(exact,p) for p in [2]+z['P']}==valuations,
                       'exact and modular disagree')
    return {'n':n,'c':c,'d':d,'t':t,'new_d':newd,
            'valuations':valuations,'local_lifts':locals}


def phase_cover(z):
    N=z['N'];good={r for r in range(N) if not low(r,z)}
    remaining=set(range(N));selected=[]
    for c in range(z['C']):
        for d in range(z['D']):
            s=(pow(3,c,N)+pow(5,d,N))%N
            new={r for r in remaining if (r-s)%N in good}
            if new:
                selected.append({'c':c,'d':d,'new_residues':len(new)})
                remaining-=new
    return {'covered_classes':sorted(remaining),'escape_rows':selected}


def replay():
    panels=[[],[3],[7],[3,7],[3,11],[3,7,11,19]]
    checks=0;out=[]
    for P in panels:
        z=parameters(P)
        for c,d in [(0,0),(1,2),(3,0),(2,1)]:
            for r in range(-60,61):
                if not low(r,z):
                    smooth(3**c+5**d+r,c,d,z)
                    checks+=1
        pc=phase_cover(z)
        common.require(not pc['covered_classes'],'unexpected genuine AP')
        out.append({'parameters':z,'classifier':pc})
    z=parameters([3,7,11,19])
    zero=smooth(28,1,2,z)
    common.require(z['N']==72 and z['old_M']==1386959112,'compression control')
    return {'status':'PASS','checked_lifts':checks,'panels':out,
            'all_odd_initial_depth_zero_control':zero,
            'scope':'finite-palette all-depth classification only'}


if __name__=='__main__':
    print(json.dumps(replay(),indent=2))
