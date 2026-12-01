"""Cross-check both portable certificates and the literal #2172 head change."""
from ast import Assign, literal_eval, parse
from copy import deepcopy
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SOURCES=HERE/'sources'


def posted_rows(src):
    target=next(n.value for n in parse(src.read_text()).body
                if isinstance(n,Assign) and n.targets[0].__class__.__name__=='Name'
                and n.targets[0].id=='rows')
    return [(literal_eval(row.elts[0]),literal_eval(row.elts[1]),
             literal_eval(row.elts[2]),int(literal_eval(row.elts[3].args[0])))
            for row in target.elts]


def persistence():
    tool=SOURCES/'2192/persistence4.py'
    assert sha256(tool.read_bytes()).hexdigest()=='71c88f97fd741fa8547407e1b1e61492765b143b40db8a519a10f39df333201c'
    fixture=run_path(str(tool))['fixture']()
    P=114399845016951322909879911366867541743002035181
    bases=(37,41,67362697,P)
    n=25000**2*(3**540+5**270+7986363-3**113-5**200)//9
    r=3*1627*prod(bases)
    assert 9*r==25000**2*(3**113-7986363)+8*5**70+1
    M=120960
    def maximal(period):
        # Use 41 as the anchor and a different update order from the tool.
        value=41**period-1
        out=[value.bit_length()]
        for p in (37,P,67362697):
            value=gcd(value,pow(p,period,value)-1)
            out.append(value.bit_length())
        return value,out
    g,g_chain=maximal(M)
    h,h_chain=maximal(2*M)
    assert [g,h]==fixture['moduli']
    extra=(257,769,23041,26881,241921)
    assert h==2*g*prod(extra)
    assert g%1024==512 and gcd(g,prod(extra))==1

    def ratio(e,m):
        top=pow(bases[0],e[0],m)
        den=prod(pow(p,a,m) for p,a in zip(bases[1:],e[1:]))%m
        return top*pow(den,-1,m)%m

    def form(d,a,m):
        z=ratio(a,m)
        return (4*n*z-(d*z-r//d)**2)%m

    left=h
    powers=[]
    for p in range(2,max(extra)+1):
        if left%p:
            continue
        m=1
        while left%p==0:
            left//=p
            m*=p
        powers.append(m)
        if left==1:
            break
    assert left==1 and prod(powers)==h and len(powers)==56
    prior=posted_rows(SOURCES/'2172-prior/verify.py')
    fixed=posted_rows(SOURCES/'2172/verify.py')
    assert [row[:3] for row in prior]==[row[:3] for row in fixed]
    for old,new in zip(prior,fixed):
        d,parent,child,w=new
        assert tuple(i%M for i in child)==parent
        assert form(d,child,h)==4*w*w%h
        assert form(d,child,h)!=4*old[-1]*old[-1]%h
        assert form(d,child,81)!=4*old[-1]**2%81
        local=[]
        for m in powers:
            f=form(d,child,m)
            local.append(next(v for v in range(m) if 4*v*v%m==f))
        rebuilt=sum(v*(h//m)*pow(h//m,-1,m) for v,m in zip(local,powers))%h
        assert rebuilt==w
        print('Current #2172 literal and rebuilt CRT root pass, earlier decimal fails mod 81, d=',d)

    # Exact CRT necessity and sufficiency at each of all 16 children,
    # a separate Cartesian check of the non-enumerative certificate.
    q=g//512
    sq={m:{4*z*z%m for z in range(m)} for m in (1024,*extra)}
    counts=[]
    for row in fixture['cases']:
        d=37*row['d0']
        w=row['root']
        assert form(d,row['parent'],g)==4*w*w%g
        kept=[]
        for lift in product((0,1),repeat=4):
            c=tuple(a+M*b for a,b in zip(row['parent'],lift))
            assert form(d,c,q)==4*w*w%q
            t=ratio(c,112)
            assert t%8==1 and t%7 in (3,5,6) and (d*t-r//d)%112==0
            v=form(d,c,1024)
            assert v in (0,256)
            if all(form(d,c,m) in sq[m] for m in (1024,*extra)):
                kept.append(c)
        assert len(kept)==row['count']
        if row['child'] is not None:
            assert tuple(row['child']) in kept
            assert any(x[2]==tuple(row['child']) and x[-1]==w for x in fixed)
        counts.append(len(kept))
        print('Cartesian fibre check',row['pr'],row['d0'],kept)
    assert counts==[0,0,2,2]
    print('Independent 41-anchor GCD paths:',g_chain,h_chain)


def zip_and_cli():
    root=SOURCES/'2185'
    archive=root/'A303656-N3-signed-ratio-verifier.zip'
    assert sha256(archive.read_bytes()).hexdigest()=='494d263cbe728e948036652c4d5e3e2ff22c2ee34e5517aba213148e4995a7d4'
    with ZipFile(archive) as z:
        assert len(z.infolist())==7
        for name in z.namelist():
            before=z.read(name)
            after=(root/name).read_bytes()
            assert after.startswith(before) if name=='README.md' else after==before

    py=[executable,'-I','-B','-O']
    src=loads((root/'samples.json').read_text())
    tool=SOURCES/'2192/persistence4.py'
    result=run(py+[str(tool),'--emit'],capture_output=True,check=True)
    actual=loads(result.stdout)
    with TemporaryDirectory(prefix='wave-260-') as tmp:
        p=Path(tmp)
        # Regenerate samples in isolation, avoiding the pinned checkout.
        gen=p/'make_samples.py'
        gen.write_bytes((root/gen.name).read_bytes())
        run(py+[str(gen)],check=True)
        assert (p/'samples.json').read_bytes()==(root/'samples.json').read_bytes()
        # These two runs hit the strict JSON key and integer tests, not assertions.
        fake=p/'case.json'
        original=(root/'samples.json').read_text()
        fake.write_text(original.replace('"model": "literal-n3"', '"model": "literal-n3", "model": "literal-n3"',1))
        rejected=run(py+[str(root/'verify.py'),str(fake),'--case','2158-37-41'],capture_output=True)
        assert rejected.returncode==1 and b'duplicate JSON key' in rejected.stderr
        src['cases'][0]['stages'][0]['count']=True
        fake.write_text(dumps(src))
        rejected=run(py+[str(root/'verify.py'),str(fake),'--case','2158-37-41'],capture_output=True)
        assert rejected.returncode==1 and b'expected integer' in rejected.stderr
        # Export/verify round trip and CLI changes to a forced rank and a lift.
        fake.write_bytes(result.stdout)
        round_trip=run(py+[str(tool),str(fake)],capture_output=True,check=True)
        assert b'children=2' in round_trip.stdout and b'children=0' in round_trip.stdout
        for which,reason in (('ranks',b'forced rank/count mismatch'),('child',b'child violates lift signs')):
            mutated=deepcopy(actual)
            r=mutated['cases'][2]
            if which=='ranks':
                r['ranks'][0]=4
            else:
                r['child'][1]+=mutated['period']
            fake.write_text(dumps(mutated))
            a=run(py+[str(tool),str(fake)],capture_output=True)
            assert a.returncode==1 and reason in a.stderr
    print('Seven-file ZIP verified; samples regenerated byte-identically; both CLIs reject four independent mutations')


if __name__=='__main__':
    persistence()
    zip_and_cli()
