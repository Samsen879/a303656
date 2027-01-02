"""Here: python3 -I -B -S code/bandcheck.py | cmp - code/receipts/bandcheck.txt"""
from pathlib import Path
from fractions import Fraction
from math import ceil
R=Path(__file__).resolve().with_name("receipts")
def read(s):return (R/(s+'.txt')).read_text().splitlines()
def iv(s):return list(map(int,s.split()))
table=read('bandpivot_base')
cuts=[1,5,7,10,12,14,16,18,21,24,28,32,40,41]
aa=iv(table[0][2:])
assert sum(aa)<=2600236670233000
assert len(aa)==13
for l,h,a,line in zip(cuts[:-1],cuts[1:],aa,read('cellsharp_4096')[4:-2],strict=True):
    assert iv(line)[:3]==[l,h-1,a]
# The cells [40,41) here take the complete geometric remainder starting at 40.
bounds=iv(table[1][2:])
def group(j):
    return sum(j>=k for k in (18,21,24,28,32))
assert bounds==[group(k) for k in cuts[:-1]]
def band(j):
    return max(i for i,k in enumerate(cuts[:-1]) if j>=k)
edges=[]
bottom=3
for i,line in enumerate(table[2:]):
    label,l,h,*row=iv(line)
    assert label==(i+1 if i else 0) and l==bottom<h and len(row)==4
    allowed=range(l.bit_length()-1,(h-1).bit_length())
    if not i:
        assert h==37 and all(n%d==0 for n,d in zip(range(32,37),[2,3,2,5,2]))
        allowed=range(1,5)
    edges.append((set(map(band,allowed)),row))
    bottom=h
assert bottom==1<<40 and len(edges)==34
for c,line in enumerate(read('signprice_1024_4_12')[-4:]):
    square=iv(line)[1]
    v=sum(row[c] for _,row in edges)
    assert (square-1)*1000<v<=square*1000+34
    print('prefix',c,v,square)
tar=(200000000-369633)**2
D=10**11
old=[[30728690,22595080,9039080],[26130560,17996960,4440960],
     [23169640,15036030,1480030],[24456710,16323110,2767110]]
new=[[30859965,23065291,10261709],[26260394,18460845,5949897],
     [23298474,15547214,3582492],[24585989,16812542,4650833]]
results=read('bandpivot_verify')
limits=[]
for i,line in enumerate(read('bandpivot_plans')):
    c,a,*v=iv(line)
    assert i==3*c+a-1 and 1<=a<=3 and len(v)==52 and min(v)>=0
    assert all(sum(v[j:j+4])==D for j in range(0,52,4))
    def cost(mass,support,col):
        return max(Fraction(mass*D,v[4*j+col]) for j in support)
    f=sum(cost(row[c],ss,0) for ss,row in edges)
    g=sum(cost(y*y,[j for j in range(13) if group(cuts[j])==b],1)
          for b,y in enumerate([38860,1585083,1019090,722950,439286,5290136]))
    h=cost(293100**2,range(8,13),2)
    p=sum(cost(a*a*y,[j],3) for j,y in enumerate(aa))
    left=tar-f-g-h-p
    cap=new[c][a-1]
    assert cap>old[c][a-1] and left>0
    gaps=[left-cost(cap*10**9,[j],3) for j in range(13)]
    assert min(gaps)>0
    au=[int(left*v[4*j+3]/(D*10**9)) for j in range(13)]
    assert min(au)==cap
    assert results[2*i].split()==list(map(str,['cap',c,a,cap,'rem',int(left),'terms',*map(ceil,[f,g,h,p])]))
    assert results[2*i+1].split()==['all','in','one']+list(map(str,au))
    limits.append(int(min(gaps)))
    print('passed',c,a,cap,min(v[3::4]),limits[-1])
assert len(limits)==12 and len(results)==24
print('vertices',len(limits)*13,'min margin x1e18',min(limits))
