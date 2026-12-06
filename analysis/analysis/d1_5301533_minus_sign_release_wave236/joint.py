from pathlib import Path

# Load the previous exact setup and skip its final search dispatch.
exec(Path("six.py").read_text().rsplit("\nif len(sys.argv)==1:",1)[0])

mode = sys.argv[1]
focus = mode == "focus"
target = 5501 if focus or mode == "controls" else int(mode)
want = set(T5)|{target}
M = 384*P0*target*(1181 if focus else 1)
ALL = 384*prod(F)

def window(P,R):
    W = 2*V-2*R
    delta = isqrt(W*W-4*P*P)
    return isqrt(ceil(W-delta,2)-1)+1,isqrt((W+delta)//2)

def plus_records():
    menu,d0 = right
    t0,rem = divmod(S//C,d0*prod(q**e for q,e in menu))
    assert not rem
    bot,top = window(S,A)
    bot,top = logs(bot)[0],logs(top)[1]
    powers = [pow(3,k,ALL) for k in range(N+1)]
    items = [(e,logs(q),[pow(q,i,ALL) for i in range(e+1)])
             for q,e in reversed(menu)]
    tail = [0]*(len(items)+1)
    for i in range(len(items)-1,-1,-1):
        e,(_,h),_ = items[i]
        tail[i] = tail[i+1]+e*h

    def walk(i,d,t,lo,hi,code):
        if lo>top or hi+tail[i]+N*Q<bot:
            return
        if i==len(items):
            k0 = max(1,ceil(bot-hi,Q))
            k1 = min(N-1,(top-lo)//Q)
            for k in range(k0,k1+1):
                x,y = d*powers[k]%ALL,t*powers[N-k]%ALL
                yield code*(N+1)+k,(x*x+y*y)%ALL
            return
        e,(l,h),pp = items[i]
        for j in range(e+1):
            yield from walk(i+1,d*pp[j]%ALL,t*pp[e-j]%ALL,
                            lo+j*l,hi+j*h,code*(e+1)+j)
    return dict(walk(0,d0%ALL,t0%ALL,*logs(d0),0))

seed_a = [v[1] for v in rows]
K0 = K//gcd(K,P0*P1)
for ix,l,r,tag in (
    (4,8864762,4286858,3856145243),
    (1,9240582,9921798,3453682843),
    (5,12651520,5927212,2542542235),
):
    b = ix%4
    k = K0*prod(p for j,p in enumerate((P0,P1)) if b>>j&1)
    a = k*product_at(half[0],l)*product_at(half[1],r)
    d = rows[bool(ix//4)][3]
    assert ((a*a+(A//a)**2+d*d+(S//d)**2)//2)%2**32==tag
    seed_a.append(a)

items = active[:32 if focus else 28]
halves = [items[::2],items[1::2]]
G0 = prod(q**e for q,e in items)
cuts = []
for a in seed_a:
    k = a//gcd(a,G0)
    k //= gcd(k,P0*P1)
    cuts.extend(k*j for j in (1,P0,P1,P0*P1))
assert len(set(cuts))==28
if focus:
    cuts = [cuts[i] for i in (2,4,6,7,25)]

def certify(i,l,r,dc):
    a = cuts[i]*product_at(halves[0],l)*product_at(halves[1],r)
    d = seed(right,dc)
    s,t = A//a,S//d
    assert a*s==A and d*t==S and (s-a)%2==(t-d)%2==0
    x,y = (s-a)//2,(t-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U==a*a+s*s+d*d+t*t and (U%64,U%3)==(27,2)
    if not B<U<=V:
        return None
    assert sum(q*q for q in twice_mul(x,y,x+a,y+d))==U*U-B*B
    assert sum(q*q for q in twice_mul(x+a,y,x,y+d))==U*U-C*C
    full = tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    bad = tuple(p for p in I if any((U*U-pow(3,e,p))%p==0 for e in E))
    return U,a,d,full,bad

if mode=="controls":
    for i,l,r,dc,tag,full,bad in (
        (2,2462,5459,30968905746,3574642075,T5,()),
        (15,12929,16253,34989976148,2964039003,T5,()),
        (20,353,8100,35436135962,749130907,T5,()),
        (6,4726,12920,34308075221,3249125339,(P0,P1),()),
        (15,11914,14275,30801878797,1670766299,(P0,P1),()),
        (6,3048,7908,32323034801,1425077851,(73,5501,53,P0),(19,23)),
        (7,3584,11555,30803710273,1767791131,
         (73,29,5501,53,P0),(7,11)),
        (7,14391,1040,30230454599,3716674843,
         (73,29,5501,53,P0),(7,19,23)),
    ):
        U,a,d,pp,bb = certify(i,l,r,dc)
        assert (U%2**32,pp,bb)==(tag,full,bad)
        assert all(a not in (a0,s0) and d not in (d0,t0)
                   for _,a0,s0,d0,t0 in rows)
        print(tag,pp,bb)
    raise SystemExit

plus = plus_records()
assert len(plus)==435899
keys,m = crt([310],384,[-2,2],P0)
keys,m = crt(keys,m,[-2,2],target)
if focus:
    keys,m = crt(keys,m,[-2,2],1181)
assert m==M and all(0<=r<m for r in keys)

lines = [f'{M} {len(plus)} {len(keys)}',' '.join(map(str,keys))]
lines.extend(f'{t%M} {c}' for c,t in plus.items())
for side in halves:
    lines.append(str(len(side)))
    for q,e in reversed(side):
        lo,hi = logs(q)
        lines.append(f'{e} {pow(q,2,M)} {lo} {hi}')

meta = []
bot,top = window(A,S)
lines.append(str(len(cuts)))
for k in cuts:
    j,rem = divmod(A,k*G0)
    assert not rem and val(k,2)==1 and k%3
    lo,hi = logs(ceil(bot,k))[0],logs(top//k)[1]
    meta.append((pow(k,2,ALL),pow(j,2,ALL)))
    lines.append(f'{pow(k,2,M)} {pow(j,2,M)} {lo} {hi}')

cp = run(['./joint'],input='\n'.join(lines)+'\n',
         capture_output=True,text=True,check=True)
sizes = [tuple(map(int,x.split()))[1:] for x in cp.stderr.splitlines()]
print('join',*[sum(v) for v in zip(*sizes)])

pq = {(q,k):pow(q,2*k,ALL) for q,e in items for k in range(e+1)}
cnt,hist = Counter(),Counter()
accepted = set()
for line in cp.stdout.splitlines():
    i,l,r,dc = map(int,line.split())
    aa,ss = meta[i]
    for side,idx in zip(halves,(l,r)):
        for q,e in side:
            idx,j = divmod(idx,e+1)
            aa = aa*pq[q,j]%ALL
            ss = ss*pq[q,e-j]%ALL
        assert idx==0
    U = ((aa+ss+plus[dc])%ALL)//2
    assert U%P0 in (1,P0-1) and U%target in (1,target-1)
    opts = {p for p in F if U%p in (1,p-1)}
    hist[len(opts)] += 1
    fullbase = want<=opts
    cnt['base'] += fullbase
    if target==5501 and len(opts)>=5:
        assert want-opts==({73} if focus else {1181})
        cnt['near'] += 1
    if not (fullbase or target==P1 or (target==5501 and len(opts)>=5)):
        continue
    out = certify(i,l,r,dc)
    if out is None:
        continue
    U,a,d,full,bad = out
    cnt['exact height checked'] += 1
    if want<=set(full):
        cnt['physical'] += 1
        if not bad:
            cnt['inert'] += 1
            accepted.add(U)
    print('literal',i,l,r,dc,U%2**32,full,bad)
print(dict(cnt),dict(hist),'distinct accepted',len(accepted))
