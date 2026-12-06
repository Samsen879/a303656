#!/usr/bin/env python3
"""Fail-closed A303656 certificates, no producer imports or third-party code.

An accepted ORIGINAL_COUNTEREXAMPLE certifies the exact original finite menu.
No real such certificate is supplied in this research bundle.  RESTRICTED_NO
is a different verdict and must never be promoted to an original counterexample.
Prime proof nodes use the elementary full-factor Lucas criterion, proved in
CERTIFICATE_SPEC.md.  Probable-prime flags are not accepted.
"""
from __future__ import annotations

import argparse
import json
import sys
from math import gcd
from pathlib import Path

if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)


class Rejected(ValueError):
    pass


def natural(x, name, *, positive=False):
    if isinstance(x, bool):
        raise Rejected(name + ': boolean is not an integer')
    if isinstance(x, str):
        if not x or not x.isascii() or not x.isdecimal() or (len(x)>1 and x[0]=='0'):
            raise Rejected(name + ': noncanonical unsigned decimal')
        x=int(x)
    if not isinstance(x, int) or x < int(positive):
        raise Rejected(name + ': invalid natural integer')
    return x


def original_menu(n):
    """Independently regenerate all labels using integer multiplication only."""
    pairs=[]
    c=0
    p3=1
    while p3 < n:
        d=0
        p5=1
        while p3+p5 <= n:
            pairs.append((c,d,p3+p5))
            d+=1
            p5*=5
        c+=1
        p3*=3
    return sorted(pairs,key=lambda x:(x[2],x[0],x[1]))


def exact_v(m,p):
    if m<=0 or p<2:
        raise Rejected('valuation domain requires positive residual and base>=2')
    e=0
    while m%p==0:
        e+=1
        m//=p
    return e


class LucasVerifier:
    def __init__(self,nodes):
        if not isinstance(nodes,dict):
            raise Rejected('prime_proofs must be a dictionary')
        self.nodes=nodes
        self.done={2}
        self.used=set()

    def prove(self,p):
        if p in self.done:
            return
        if p<3 or p%2==0:
            raise Rejected('not an odd prime candidate')
        key=str(p)
        if key not in self.nodes:
            raise Rejected('missing Lucas certificate for '+key)
        node=self.nodes[key]
        if not isinstance(node,dict) or set(node)!={'a','factors'}:
            raise Rejected('wrong Lucas-node fields')
        a=natural(node['a'],'Lucas a',positive=True)
        if not 1<a<p:
            raise Rejected('Lucas witness outside (1,p)')
        factors=node['factors']
        if not isinstance(factors,list) or not factors:
            raise Rejected('empty Lucas factorization')
        product=1
        primes=[]
        for row in factors:
            if not isinstance(row,list) or len(row)!=2:
                raise Rejected('factorization row must be [q,e]')
            q=natural(row[0],'Lucas q',positive=True)
            e=natural(row[1],'Lucas e',positive=True)
            if not 2<=q<p or e>p.bit_length():
                raise Rejected('Lucas descent/size bound violated')
            if q in primes:
                raise Rejected('duplicate prime in p-1 factorization')
            primes.append(q)
            self.prove(q)
            product*=q**e
            if product>p-1:
                raise Rejected('factorization product already too large')
        if product!=p-1:
            raise Rejected('incomplete p-1 factorization')
        if pow(a,p-1,p)!=1:
            raise Rejected('Lucas Fermat condition failed')
        for q in primes:
            if gcd(pow(a,(p-1)//q,p)-1,p)!=1:
                raise Rejected('Lucas order condition failed')
        self.used.add(key)
        self.done.add(p)


def check_row(n,row,pv):
    if not isinstance(row,dict):
        raise Rejected('obstruction row is not an object')
    if 'c' not in row or 'd' not in row or 'kind' not in row:
        raise Rejected('missing row identifier')
    c=natural(row['c'],'c')
    d=natural(row['d'],'d')
    if c>n.bit_length() or d>n.bit_length():
        raise Rejected('exponent cannot be active at this height')
    s=3**c+5**d
    m=n-s
    if m<0:
        raise Rejected('negative residual is not an original failure witness')
    if m==0:
        raise Rejected('ZERO_RESIDUAL_SUCCEEDS')
    kind=row['kind']
    if kind=='INERT_ODD':
        if set(row)!={'c','d','kind','p','e'}:
            raise Rejected('wrong inert-row fields')
        p=natural(row['p'],'p',positive=True)
        e=natural(row['e'],'e',positive=True)
        if p>m or p%4!=3 or e>m.bit_length() or e%2!=1:
            raise Rejected('not a possible inert odd valuation')
        pv.prove(p)
        if exact_v(m,p)!=e:
            raise Rejected('wrong exact valuation')
    elif kind=='ODD_PART_3':
        if set(row)!={'c','d','kind','v2'}:
            raise Rejected('wrong odd-part-row fields')
        v=natural(row['v2'],'v2')
        if v>m.bit_length() or exact_v(m,2)!=v or (m//(2**v))%4!=3:
            raise Rejected('wrong 2-adic odd part')
    else:
        raise Rejected('unknown obstruction kind')
    return c,d,s


def verify(cert):
    if not isinstance(cert,dict) or cert.get('schema')!='A303656-R8-05-v1':
        raise Rejected('wrong certificate schema')
    mode=cert.get('claim')
    if mode not in {'ORIGINAL_COUNTEREXAMPLE','RESTRICTED_NO','REPRESENTATION'}:
        raise Rejected('unknown claim type')
    n=natural(cert.get('n'),'n',positive=True)
    if n<=1:
        raise Rejected('original problem requires n>1')
    if mode=='REPRESENTATION':
        if set(cert)!={'schema','claim','n','a','b','c','d'}:
            raise Rejected('wrong representation fields')
        a,b,c,d=(natural(cert.get(k),k) for k in ('a','b','c','d'))
        if max(c,d)>n.bit_length() or a*a+b*b+3**c+5**d!=n:
            raise Rejected('invalid original representation')
        return {'verdict':'ORIGINAL_REPRESENTATION','n':str(n)}
    expected={'schema','claim','n','rows','prime_proofs'}
    if mode=='RESTRICTED_NO':
        expected.add('declared_labels')
    if set(cert)!=expected:
        raise Rejected('wrong top-level fields')
    rows=cert['rows']
    if not isinstance(rows,list):
        raise Rejected('rows must be a list')
    keys=[]
    for row in rows:
        if not isinstance(row,dict):
            raise Rejected('malformed row')
        keys.append((natural(row.get('c'),'c'),natural(row.get('d'),'d')))
    if len(keys)!=len(set(keys)):
        raise Rejected('duplicate label')
    full=original_menu(n)
    full_keys={(c,d) for c,d,s in full}
    if mode=='ORIGINAL_COUNTEREXAMPLE':
        if set(keys)!=full_keys:
            raise Rejected('INCOMPLETE_OR_EXTRA_ORIGINAL_MENU')
    else:
        declared=cert['declared_labels']
        if not isinstance(declared,list) or not declared:
            raise Rejected('restricted menu must be explicit and nonempty')
        if any(not isinstance(x,list) or len(x)!=2 for x in declared):
            raise Rejected('malformed declared label')
        dk=[(natural(x[0],'c'),natural(x[1],'d')) for x in declared]
        if len(dk)!=len(set(dk)) or set(keys)!=set(dk) or not set(dk)<=full_keys:
            raise Rejected('incorrect restricted label inventory')
    pv=LucasVerifier(cert['prime_proofs'])
    for row in rows:
        check_row(n,row,pv)
    if set(cert['prime_proofs'])!=pv.used:
        raise Rejected('unreferenced or noncanonical prime proof nodes')
    return {'verdict':mode,'n':str(n),'rows':len(rows),'complete_original_menu':mode=='ORIGINAL_COUNTEREXAMPLE',
            'lucas_nodes':len(pv.used)}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path)
    args=ap.parse_args()
    try:
        result=verify(json.loads(args.file.read_text()))
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        print(json.dumps({'verdict':'REJECTED','reason':str(exc)},ensure_ascii=False))
        return 1
    print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
