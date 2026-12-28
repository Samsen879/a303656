"""Here: python3 -I -B -S code/exactsum.py | cmp - code/receipts/exactsum.txt"""
from pathlib import Path
root=Path(__file__).resolve().parent/'receipts'
def fees(names):
    f={}
    for name in names:
        a=b=k=0
        for line in (root/(name+'.txt')).read_text().splitlines():
            parts=line.split()
            if parts[0]=='gain':
                l,q,j,x,y,z=map(int,parts[1:])
                assert (l,q,j) not in f and x==y+z and min(x,y,z)>=0
                f[l,q,j]=x,y
                a+=x;b+=y;k+=int(y<x)
            else:assert parts==['old','new','improved',str(a),str(b),str(k)]
    return f
def check():
    before=fees('tap01 tap27 tap284a tap284b tapdeep tapalign tapdeep284 tapalign284'.split())
    t,u=(fees([f'exact{i}_{z}_{c}' for i in (226,256) for z in range(5)]) for c in (0,4))
    assert len(t)==4640 and t.keys()==u.keys()==before.keys()
    files=set();terms=rows=checked=0
    for i in range(8):
        for row in (root/f'extcheck{i}.txt').read_text().splitlines():
            name,h,r,a,k,b,g,ok=row.split()
            assert (h,a,b,ok)==('rows','checked','terms','PASS') and name not in files
            files.add(name);rows+=int(r);terms+=int(g);checked+=int(k)
    assert files=={f'anchor_{i}_{l}_{h}' for l,h in [(226,256),(256,284)] for i in range(20)}
    assert rows==len(t) and checked==960
    print('files',len(files),'rows',rows,'checked',checked,'terms',terms)
    assert all(t[i][0]==u[i][0]==before[i][0] and t[i][1]<=u[i][1]<=before[i][1] for i in before)
    for l,h in [(226,256),(256,284),(226,284)]:
        idx=[i for i in t if l<=i[2]<h]
        amounts=[sum(r[i][1] for i in idx) for r in (before,t,u)]
        k=[sum(r[i][1]<before[i][1] for i in idx) for r in (t,u)]
        print(l,h,'rows',len(idx),'improved',*k,'old sign10 all',*amounts)
    for j,cr0,cr1 in [(226,629674,612881),(236,291138,339881),(246,134657,191108),(256,62309,109767)]:
        separate=[None]*4;peak=[None]*4
        for c in (0,1,2,4):
            file=(root/f'exactcap{c}_check.txt').read_text().splitlines()
            assert file[-1].endswith(' PASS')
            if j==226:print(c,file[-1])
            r=peak if c==4 else separate
            line,=[x.split()[3:] for x in file if x.startswith(f'best {j} 3072 ')]
            assert len(line)==8
            for i,x in enumerate(line[::2]):
                if x=='NA':
                    assert line[2*i+1]=='NA'
                    continue
                assert r[i] is None and (c==4 or c==(0,1,0,2)[i])
                r[i]=int(x),int(line[2*i+1])
        assert all(0<y[0]<=x[0] for x,y in zip(separate,peak))
        print(j,'matched',*(x for x,b in separate),'b',*(b for x,b in separate))
        print(j,'common',*(x for x,b in peak),'b',*(b for x,b in peak))
        print(j,'ordinary',*(x+cr0-cr1 for x,b in separate))
        if j<240:print(j,'clipped',*(x+cr0-cr1-5211-(13889 if j==226 else 13298) for x,b in separate))
if __name__=='__main__':check()
