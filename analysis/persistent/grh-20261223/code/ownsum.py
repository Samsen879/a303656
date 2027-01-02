"""Here: python3 -I -B -S code/ownsum.py | cmp - code/receipts/ownsum.txt"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from matchaudit import new,extra,root
def read(label,c):
    lines=(root/f'{label}{c}_check.txt').read_text().splitlines()
    assert lines[-1].endswith(' PASS')
    return {tuple(map(int,q[1:3])):list(zip(q[3::2],q[4::2])) for q in map(str.split,lines) if q[0]=='best'},lines[-1]
def calc():
    seen=set();data={}
    for c in (0,1,2,4):
        cells=0;lower=0;most=0
        for y in range(5,10):
            path=root/f'ownmany_{y}_{c}_5.txt'
            for v in path.read_text().splitlines()[1:5]:
                a,b=v.split()[3:5]
                assert a not in seen and b not in seen and a!=b
                seen.update((a,b))
            for (j,t,k),x in extra(y,c).items():
                p=new(j,y,c)[k][t-4*y]
                assert 0<x and 0<p
                lower+=int(x<p);cells+=1
                most=max(most,(p-x)*10**9//p)
        assert cells==5*4*241*6
        a,L=read('owncap',c)
        b,_=read('exactcap',c)
        assert a.keys()==b.keys()
        print('c',c,'cells lower gain_ppb',cells,lower,most,L)
        for pos in {0:(0,2),1:(1,),2:(3,),4:()}[c]:
            for j,n in a:
                v,d=a[j,n][pos]
                x,i=b[j,n][pos]
                assert (j,n,pos) not in data
                data[j,n,pos]=(int(v),int(d),int(x),int(i))
    print('level hash pairs',len(seen)//2)
    assert len(data)==4*4*7 and len(seen)==2*20*4
    for j,g,h in ((226,629674,612881),(236,291138,339881),(246,134657,191108),(256,62309,109767)):
        for n in sorted({n for u,n,c in data}):
            a=[data[j,n,pos] for pos in range(4)]
            r=[max(v,x) for v,d,x,i in a]
            print(j,n,'only',*(v for v,d,x,i in a),'b',*(d for v,d,x,i in a),
                  'gain',*(v-x for v,d,x,i in a),'both',*r)
            if n==3072:
                print(j,'both ordinary',*(v+g-h for v in r))
                if j<240:print(j,'both clipped',*(v+g-h-5211-(13889 if j==226 else 13298) for v in r))
if __name__=='__main__':calc()
