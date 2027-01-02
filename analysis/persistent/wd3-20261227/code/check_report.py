#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/check_report.py"""
from fractions import Fraction
from math import log,fsum
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import read,cyclo_pairs,mask_phi,Q,THETA,D_END

ROOT=Path(__file__).resolve().parents[1]
RECEIPTS=ROOT/'code/receipts'


def doc(stem):
    return (ROOT/(stem+'.md')).read_text(encoding='utf8')


def check_sources():
    quoted=re.findall(r'~~~~text\n(.*?)\n~~~~',doc('WD3'),re.S)
    assert len(quoted)==2
    for s,name in zip(quoted,('PAIRED','WITNESS_DENSITY')):
        assert s in doc('../wall-20261223/'+name)
    entries=re.findall('=== RESULT CARD ===\n(.*?)\n=== END CARD ===',doc('CLAIMS'),re.S)
    assert 1<=len(entries)<=100
    template=(ROOT/'../../wave4/_seed/prompts/P00_common_rules.txt').read_text()
    fields=template.split('=== RESULT CARD ===\n')[-1].split('\n=== END CARD ===')[0].splitlines()
    for k,card in enumerate(entries,1):
        rows=card.splitlines()
        assert rows[0]==f'Claim ID: P-WD3-{k:02d}'
        assert len(rows)==len(fields)
        assert all(row.startswith(f.split(':')[0]+': ') and row.split(':',1)[1].strip()
                   for row,f in zip(rows,fields))
        assert rows[3].split(': ')[-1] in fields[3].split(': ')[1].split(' | ')
    report=doc('REPORT')
    assert report.rstrip().endswith('=== RESULT CARD ===\n'+entries[17]+'\n=== END CARD ===\n~~~')
    assert len(doc('LEDGER').splitlines())<=50
    links=0
    for path in ROOT.glob('*.md'):
        t=path.read_text()
        assert t.count('$$')%2==t.count('$')%2==t.count('~~~')%2==0,path
        t=re.sub(r'(?ms)^~{3,}.*?^~{3,}\s*$','',t)
        for x in re.findall(r'\[[^\]]+\]\(([^)]+)\)',t):
            if x.startswith(('https://','http://','#')):
                continue
            assert (ROOT/x.split('#')[0]).exists(),(path,x)
            links+=1
    print('verbatim excerpts',len(quoted),'result cards',len(entries),'relative links',links)


def fmt(x):
    return format(x,'.2f')


def check_tables():
    main,details=doc('REPORT'),doc('NUMERICS')
    ds=list(read(RECEIPTS/'model_d.csv'))
    ps=list(read(RECEIPTS/'model_p.csv'))
    pairs=list(cyclo_pairs(RECEIPTS/'cyclo.csv'))
    assert all(k==1 for d,p,e,k,z in pairs)
    def match(text,values):
        needle='|'+'|'.join(map(str,values))+'|'
        assert needle in text,needle
    def prediction(bound,flag):
        return fmt(sum(int(r['exact_q64']) for r in ds if int(r['mask'])&flag
                       and int(r['sign'])==2 and int(r['d_hi'])<=bound)/Q)
    def counts(items):
        return [len(items),*(sum(e>=c for d,p,e,k,z in items) for c in (10,30))]
    def inert(items):
        return [sum(p%4==3 for d,p,e,k,z in items),sum(p%4==3 and z for d,p,e,k,z in items)]
    for D in D_END:
        sub=[x for x in pairs if x[0]<=D]
        logs=format(fsum(log(p) for d,p,e,k,z in sub),'.3f')
        more=[sum(x[2]>=100 for x in sub),max(x[2] for x in sub)]
        match(details,[D,*counts(sub),*more,logs,*inert(sub),prediction(D,1)])
        if D in (2001,100000):
            match(main,[f'至 {D}',*counts(sub),logs,*inert(sub),prediction(D,1)])
    for flag in (1,2,4,8,16,32):
        orders=sum(bool(mask_phi(d)[0]&flag) for d in range(3,100001,2))
        items=[x for x in pairs if mask_phi(x[0])[0]&flag]
        signed=[(d,p) for d,p,e,k,z in items if p%4==3 and z]
        match(details,[orders,*counts(items),*inert(items),len({d for d,p in signed}),
                       fmt(fsum(log(p) for d,p in signed)),prediction(100000,flag)])
    for t in map(Fraction,THETA):
        values=[str(t)]
        for flag,sign in ((1,1),(1,2),(8,2)):
            sub=[r for r in ps if Fraction(r['theta'])>=t and int(r['sign'])>=sign and int(r['mask'])&flag]
            values.extend([sum(int(r['observed']) for r in sub),fmt(sum(int(r['exact_q64']) for r in sub)/Q)])
        match(details,values)
        if str(t) in ('0','1/10','1/4','1/3','1/2'):
            match(main,[values[i] for i in (0,1,3,4)])
    for r in read(RECEIPTS/'repetitions.csv'):
        match(doc('DIRECTIONS'),[r[key] for key in ('primes','orders','multi','threeplus','peak','pairs')])
    print('numeric data rows verified: NUMERICS 21, REPORT 7, DIRECTIONS 4')


if __name__=='__main__':
    check_sources()
    check_tables()
    print('PASS')
