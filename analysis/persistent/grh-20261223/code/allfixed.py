"""Here: python3 -I -B -S code/allfixed.py | cmp - code/receipts/allfixed.txt"""
from itertools import product

def projective(l):
    v=list(product(range(l),repeat=2))
    lines=[(1,b) for b in range(l)]+[(0,1)]
    return v,lines,[{(0,0)}]+[{(x,y) for x,y in v if (a*x+b*y)%l==0}
                                  for a,b in lines]+[set(v)]

def check(l):
    v,lines,spaces=projective(l)
    t=set(product(range(1,l),(-1,1)))
    def mul(a,b):
        return (a[0]*b[0]%l,a[1]*b[1])
    # Generate all subgroups, including diagonal ones.
    ss={frozenset([(1,1)])}
    for s in t:
        z=(1,1)
        group=set()
        while z not in group:
            group.add(z);z=mul(z,s)
        ss.update([frozenset(mul(a,b)for a in h for b in group)for h in ss])
    def reps(universe,subgroup,law):
        rest=set(universe)
        while rest:
            a=min(rest)
            yield a
            rest.difference_update(law(a,b)for b in subgroup)
    stats=[0,0,0,0]
    for h in ss:
        m=len({z[0]for z in h})
        k=(1,-1) in h
        R=list(reps(t,h,mul))
        assert m*(1+k)==len(h) and len(R)*len(h)==len(t)
        for w in spaces:
            ws=[(a,b)for a,b in lines if all((a*x+b*y)%l==0 for x,y in w)]
            # A translate of the complement by (1,2).
            u=[((x+q*1)%l,(y+q*2)%l,q) for q,_ in R
               for x,y in reps(v,w,lambda a,b:((a[0]+b[0])%l,(a[1]+b[1])%l))]
            assert len(u)*len(h)*len(w)==len(t)*len(v)
            stats[0]+=1
            if not k and any(e<0 for _,e in h):stats[1]+=1
            for (x,y),(r,e) in product(v,t):
                direct=0
                if (r,e) in h:
                    for c,d,q in u:
                        dx=(x+(r-1)*c-q*(1-r))%l
                        dy=(y+(r-1)*d-q*2*(1-r))%l
                        direct+=((dx,dy)in w)
                layer=sum(l*((a*x+b*y)%l==0)-1 for a,b in ws)
                layer*=(l-1)*(r==1)*(1 if k else 1+e)
                assert m*(direct-((r,e) in h)*len(R))==layer
                stats[2]+=1
                stats[3]+=direct
    assert stats[3]==stats[0]*len(v)*len(t)
    return stats

def residues(l):
    v,lines,spaces=projective(l)
    assert len(set(map(frozenset,spaces)))==l+3
    n=0
    for x,y in v:
        z=[(a*x+b*y)%l for a,b in lines]
        assert sum(l*(a==0)-1 for a in z)==l*l*(x==y==0)-1
        for q in (1,-1):
            assert sum(q*(l*(a==0)-1) for a in z[1:-1])==q*(l*(x==0)-1)*(l*(y==0)-1)
        n+=1
    for a,b in lines:
        assert sum((a+t*b)%l==0 for t in range(1,l))==(a*b!=0)
    return n

if __name__=='__main__':
    print('l subgroups diagonal fixed-counts total-fixed')
    for l in (3,5,7,11):
        print(l,*check(l),flush=True)
    print('residues',sum(residues(l)for l in (3,5,7,11,13,17,19,23,29,31,37,41,43,47)))
