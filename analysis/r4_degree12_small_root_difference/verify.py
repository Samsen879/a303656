"""Complete F11 obstruction for determinant degree <=6 and deg(y1-y2)<=3."""
from itertools import product
import rank8_poly as p

def add(a,b): return p.add(a,b)
def sub(a,b): return p.add(a,b,-1)
def sc(a,c): return p.scale(a,c)
def sq(a): return p.mul(a,a)
def divc(a,c): return sc(a,pow(c,-1,11))
def deg(a): return len(a)-1

def divisors(f,c0):
    fac=p.factor(f)
    for powers in product(*(range(e+1) for _,e in fac)):
        d=[1]
        for g,e in zip((g for g,_ in fac),powers):
            for _ in range(e): d=p.mul(d,g)
        yield sc(d,c0*pow(d[0],-1,11))

def root(f,c0):
    if not f or f[0]!=c0*c0%11 or deg(f)%2 or deg(f)>12:return None
    x=[c0]
    for j in range(1,deg(f)//2+1):
        x.append((f[j]-sum(x[i]*x[j-i] for i in range(1,j)))*pow(2*c0,-1,11)%11)
    return x if sq(x)==f else None

cnt=0
hits=[]
tight=[]
for tail in product(range(11),repeat=3):
    if tail != min(tuple(z*pow(u,j+1,11)%11 for j,z in enumerate(tail)) for u in range(1,11)):
        continue
    t=p.trim([1,*tail])
    fh=sub([1],sc(sq(t),2))
    for fm in divisors(fh,9):
        fp=p.div(fh,fm)
        y0=divc(add(fm,fp),2)
        y2=add(t,divc(sub(fp,fm),2))
        y1=add(y2,t)
        if max(map(deg,(y0,y1,y2)))>6:continue
        cnt+=1
        P=sub(divc(sub(sq(y1),sq(y2)),20),[19])
        J=sub(divc(sub(sc(sq(y1),5),sq(y2)),4),[500])
        ff=p.mul(add(sq(add(y1,y2)),[1600]),add(sq(t),[1600]))
        for vm in divisors(ff,136820%11):
            vp=p.div(ff,vm)
            if max(deg(vm),deg(vp))>12:continue
            C=divc(sub(vp,vm),160)
            U=divc(add(vm,vp),160)
            A=divc(sub(U,divc(sub(P,[101]),4)),2)
            B=add(P,sc(A,4))
            K=add(J,sc(A,101))
            assert (A[0],B[0],C[0]) == (450%11,7578%11,609%11)
            assert sub(p.mul(A,B),sq(C))==K
            def determinant(a,b):
                return add(sub(sub(K,sc(A,b)),sc(B,a)),[a*b])
            assert [determinant(a,b) for a,b in [(1,9),(5,81),(25,1)]]==list(map(sq,(y0,y1,y2)))
            for sign in (1,-1):
                y3=root(determinant(125,729),sign*1362%11)
                if y3 is None:continue
                item=(max(map(deg,(y0,y1,y2,y3))), min(deg(vm),deg(vp)),sign)
                hits.append(item)
                if item[1]<=6: tight.append(item)
assert cnt == 499, cnt
assert all(a==0 for a,_,_ in tight), tight
assert sorted(hits)==[(0,0,-1),(0,0,1),(6,8,-1),(6,8,1)],hits
print('PASS:',cnt,'first-three tuples,',sorted(hits))
