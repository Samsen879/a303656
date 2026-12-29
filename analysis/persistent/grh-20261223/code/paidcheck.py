"""Here: python3 -I -B -S code/paidcheck.py 12 | cmp - code/receipts/paidcheck12.txt"""
import contextlib,io,sys
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import reprice
from matchaudit import root,reference,grid,cells,new,base,schur
from ordpay import data
from ordgroups import ranges
from wide import cuts
from ordtrim import parts
u=10**12;Z=10**28
def slot(n):
    assert n>=2
    return min(31,max(0,n.bit_length()-18))
def cover(x,y):
    return list(range(slot(x),slot(y-1)+1))
@lru_cache(None)
def prefix(sig):
    with contextlib.redirect_stdout(io.StringIO()):
        sm,d=reprice(1024,[4,sig],'sign')
    return sm,d
@lru_cache(None)
def actual(c,w):
    files=tuple(f'exact{j}_{s}_{4 if c else 0}' for j in (226,256) for s in range(5))
    return reference(256,384,files)
@lru_cache(None)
def band(sig,c,b0):
    tag=f'match{sig}_{c}'
    rows=(root/(tag+'.txt')).read_text().splitlines()
    i,=[i for i,r in enumerate(rows) if r.startswith(f'match J b0 c fee18 schur12 256 {b0} {c} ')]
    fee,high=map(int,rows[i].split()[-2:])
    B=list(map(int,rows[i+2].split()[1:]))
    Y=list(map(int,rows[i+3].split()[1:]))
    a,U,R,m,L=actual(c,256)
    assert m==40 and U==B and Y==sorted(Y) and Y[-1]==56
    assert all(y==56 for y,b in zip(Y,B) if b>48)
    paid=0
    for l,line in zip(a[:-1],R,strict=True):
        active=[i for i,y in enumerate(Y) if y<=l]
        if active:paid+=min(line[max(active):])
    tst=(root/(tag+'_check.txt')).read_text().splitlines()
    z,=[l.split() for l in tst if l.startswith('row 256 '+str(b0)+' ')]
    assert tst[-1].endswith(' PASS') and fee==int(z[4])
    assert high==25304270327 and F(high,u)>=schur(48)
    l2=F(base(256)[Y[0]-20],Z)
    entries=[]
    for t in range(18,49):
        y=Y[min(i for i,b in enumerate(B) if b>=min(t+1,48))]
        for k in range(8*t,min(8*t+8,385)):
            # Interior knots occupy one dyadic interval. At exactly 8*t include both sides.
            allowed=[t-17] if k%8 else list(range(max(1,t-18),min(30,t-17)+1))
            v=[]
            for s in range(5,10):
                if y<4*s:continue
                v.extend((ceil(Z*grid(256,s)[k][y-4*s]),cells(256,s)[k][y-4*s]))
                if k>=8*b0+1:v.append(new(256,s,c)[k][y-4*s])
            entries.append((F(min(v),Z),allowed))
    assert len(entries)==241 and sum(x for x,l in entries)*Z==int(z[6])
    return F(paid+L,Z)+F(1,10**15)+F(1,10**24)+F(fee,10**18),[(l2,[0])]+entries
@lru_cache(None)
def big(mode):
    d=data(32,2,True)
    g={1:[(304,0),(400,0)]+[(l,e-1)for l,e in parts if l>=480],2:parts,3:[(220,0)]+parts[1:]}[mode]
    tail=F(117,2**22)+F(1,2**14) if mode==3 else F(117,2**27)+F(1,2**18)
    return tail,[(sum(d[l][j]*2**e for l,e in g)**2,cover(a,b)) for j,(a,b) in enumerate(zip(ranges,ranges[1:]))]
def verify(sig=12,path=None,late=None,early=None):
    if early is None:
        sm,d=prefix(sig)
        early=[[sm[c],F(0)]+[v*v for v in d[c][2:]] for c in range(4)]
    assert len(early)==4 and all(len(row)==35 and min(row)>=0 and not row[1] for row in early)
    lines=iter(Path(path or root/f'paidmix{sig}.txt').read_text().splitlines())
    for case in lines:
        _,_,_,s,m,v=case.split()
        mode=int(m)
        assert int(s)==sig and v==str(late)
        print('sig mode high',s,m,v)
        for col in range(4):
            record=next(lines).split()
            i,b0,oldfix,oldnorm,_,free=map(int,record[-6:])
            assert i==col and b0==[22,20,22,22][col]
            paid,items=band(sig,[0,1,0,2][col],b0)
            total=paid+sum(F(t)for t in ('.00005277','.0000011','.00000141','.000369633',
                         '.000652790895','.000192225784'))+F(1,2**22)+F(1,2**90)
            bounds={'P':[(early[i][0],[0])]+[(early[i][j],cover(cuts[j],cuts[j+1])) for j in range(2,35)],
                'R':items+[(F(late or 25304270327,u)**2,[31])],
                'A':[(F(a,10**9)**2,list(range(l,h))) for l,h,a in zip([0,1,4,7,11,15],
                  [1,4,7,11,15,32],[38860,1585083,1019090,722950,439286,5290136])],
                'B':[(F('.0002931')**2,list(range(4,32)))]}
            if mode:
                extra,bounds['H']=big(mode)
                total+=extra
            V={}
            for g in sorted(bounds):
                a,b,h,*w=next(lines).split()
                assert (a,int(b),h)==('weights',col,g) and len(w)==32
                V[g]=list(map(int,w))
                assert min(V[g])>=0
            result=F()
            for g,rows in bounds.items():
                for z,inds in rows:
                    if not z:continue
                    assert z>0 and inds and all(V[g][t]>0 for t in inds)
                    result+=z*max(F(sum(v[t] for v in V.values()),V[g][t])for t in inds)
            assert total*u<=oldfix and result*u*u<=oldnorm**2
            gap=F(1,5)-total-F(free,u)
            assert gap>0 and gap*gap>result
            charge=F(1+isqrt((10**48*result.numerator)//result.denominator),10**24)
            print(col,'x1e12',free,'slack lower x1e18',int((gap-charge)*10**18))
    print('PASS')
if __name__=='__main__':
    sig=int(sys.argv[1])
    if len(sys.argv)>2:
        from lateflat import audit
        verify(sig,sys.argv[2],audit(256,768,48,sys.argv[3]))
    else:verify(sig)
