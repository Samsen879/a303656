#!/usr/bin/env python3
"""R6 P3 short replay. Python >=3.8, standard library only.

Recomputes all 16 ramified first gates, the formal IV obstruction, an actual
11^5 determinant point, its whole-root-ball weighted obstruction, and integer
positive/negative controls. This is NOT a full residue census. The report gives
the parity descent argument and the separate complete-census commands.
"""
from itertools import product
import json, time

P=11
AA=(1,5,25,125); BB=(9,81,1,729)
KK=(1740,1722,1688,1362)
ANCHOR=(450,7578,609,*KK)

def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): out[i+j]+=u*v
    return out

def difference(*terms):
    out=[0]*max(len(q) for z,q in terms)
    for z,q in terms:
        for i,v in enumerate(q):out[i]+=z*v
    return out

def determinant(F):
    a,b,c,*ys=F
    out=[]
    for ai,bi,y in zip(AA,BB,ys):
        u=a[:];v=b[:];u[0]-=ai;v[0]-=bi
        out.append(difference((1,conv(u,v)),(-1,conv(c,c)),(-1,conv(y,y))))
    return out

def rref(M, nvars, certificates=False):
    R=[[v%P for v in row] for row in M]
    L=[[int(i==j) for j in range(len(R))] for i in range(len(R))] if certificates else None
    piv=[]
    for c in range(nvars):
        k=len(piv)
        h=next((h for h in range(k,len(R)) if R[h][c]),None)
        if h is None:continue
        R[h],R[k]=R[k],R[h]
        if L is not None:L[h],L[k]=L[k],L[h]
        u=pow(R[k][c],-1,P)
        R[k]=[(u*v)%P for v in R[k]]
        if L is not None:L[k]=[(u*v)%P for v in L[k]]
        for h in range(len(R)):
            if h==k or not R[h][c]:continue
            u=R[h][c]
            R[h]=[(v-u*w)%P for v,w in zip(R[h],R[k])]
            if L is not None:L[h]=[(v-u*w)%P for v,w in zip(L[h],L[k])]
        piv.append(c)
    free=[i for i in range(nvars) if i not in piv]
    ker=[]
    for j in free:
        v=[0]*nvars;v[j]=1
        for i,c in enumerate(piv):v[c]=-R[i][j]%P
        ker.append(v)
    return R,piv,ker,L

def slots(odd):
    return [(i,j) for i,degree in enumerate((8,8,8,4,4,4,4))
            for j in (range(degree) if odd else range(1,degree+1))]

def jacobian(F,odd):
    a,b,c,*ys=F
    cols=[]
    rows=range(16) if odd else range(1,17)
    for i,j in slots(odd):
        col=[]
        for k in range(4):
            if i==0:q=b[:];q[0]-=BB[k]
            elif i==1:q=a[:];q[0]-=AA[k]
            elif i==2:q=[-2*z for z in c]
            elif i==k+3:q=[-2*z for z in ys[k]]
            else:q=[]
            col.extend(q[h-j]%P if j<=h<j+len(q) else 0 for h in rows)
        cols.append(col)
    return [list(z) for z in zip(*cols)]

def odd_polys(v):
    fs=[[0]*d for d in (8,8,8,4,4,4,4)]
    for (i,j),x in zip(slots(True),v):fs[i][j]=x
    return fs

def lin_comb(cs,basis):
    return [sum(c*v[j] for c,v in zip(cs,basis))%P for j in range(len(basis[0]))]

def actual_seed(seed,eta,sign):
    F=[seed[z][:] for z in ('A','B','C')]+[y[:] for y in seed['y']]
    F=[[x*pow(eta,j,P)%P for j,x in enumerate(f)] for f in F]
    F[-1]=[sign*x%P for x in F[-1]]
    for i,f in enumerate(F):f[0]=ANCHOR[i]*(sign if i==6 else 1)
    return F

def gate(seed,eta,sign):
    F=actual_seed(seed,eta,sign)
    res=determinant(F)
    assert all(c%P==0 for f in res for c in f)
    H=[f[j]//P%P for f in res for j in range(1,17)]
    Jo=jacobian(F,True);Je=jacobian(F,False)
    Ro,po,ko,_=rref(Jo,40)
    Re,pe,ke,L=rref(Je,40,True)
    left=L[len(pe):]
    assert all(all(sum(v[i]*Je[i][j] for i in range(64))%P==0 for j in range(40)) for v in left)
    survival=[]; proofs=[]
    for cs in product(range(P),repeat=len(ko)):
        v=lin_comb(cs,ko);O=odd_polys(v)
        ao,bo,co,*oyo=O
        Q=[]
        for o in oyo:
            z=difference((1,conv(ao,bo)),(-1,conv(co,co)),(-1,conv(o,o)))
            z=[0]+z+[0]*17
            Q.extend(z[j]%P for j in range(1,17))
        rhs=[(-h-q)%P for h,q in zip(H,Q)]
        clash=next(((i,sum(u*v for u,v in zip(row,rhs))%P) for i,row in enumerate(left)
                    if sum(u*v for u,v in zip(row,rhs))%P),None)
        if clash is None:survival.append(cs)
        else:proofs.append({'odd_coordinates':cs,'left_index':clash[0],'nonzero':clash[1]})
    return {'odd_rank':len(po),'even_rank':len(pe),'odd_dimension':len(ko),
            'even_dimension':len(ke),'odd_survivors':survival,'odd_kernel':ko,
            'even_left_kernel':left,'inconsistencies':proofs}


def vector_polys(v, odd):
    fs=[[0]*(d+(not odd)) for d in (8,8,8,4,4,4,4)]
    for (i,j),z in zip(slots(odd),v):fs[i][j]=z
    return fs

def plus(F,V,mult=1):
    return [[x+mult*y for x,y in zip(a,b)] for a,b in zip(F,V)]

def linear_system(J):
    R,piv,k,L=rref(J,40,True)
    def solve(rhs):
        b=[sum(x*y for x,y in zip(row,rhs))%P for row in L]
        if any(b[len(piv):]):return None
        v=[0]*40
        for i,j in enumerate(piv):v[j]=b[i]
        return v
    return solve,k,L[len(piv):]


def derivative(F,V):
    a,b,c,*ys=F;u,v,w,*zs=V;out=[]
    for ai,bi,y,z in zip(AA,BB,ys,zs):
        ea=a[:];eb=b[:];ea[0]-=ai;eb[0]-=bi
        out.append(difference((1,conv(ea,v)),(1,conv(eb,u)),(-2,conv(c,w)),(-2,conv(y,z))))
    return out

def pure_quad(V):
    a,b,c,*ys=V
    return [difference((1,conv(a,b)),(-1,conv(c,c)),(-1,conv(y,y))) for y in ys]

def compute(seed):
    E0=actual_seed(seed,1,1)
    Je=jacobian(E0,False)
    norm=[int(i==3 and j==1)-int(i==4 and j==1) for i,j in slots(False)]
    Je.append(norm)
    solve,ker,left=linear_system(Je)
    R0=determinant(E0)
    u=solve([-z//P%P for f in R0 for z in f[1:]]+[0])
    if u is None:return {'lifts121':False}
    assert len(ker)==1
    E1=plus(E0,vector_polys(u,False),P)
    V=vector_polys([P*x for x in ker[0]],False)
    coefficients=[determinant(E1),derivative(E1,V),pure_quad(V)]
    assert all(z%(P*P)==0 for coefficient in coefficients for f in coefficient for z in f)
    coefficients=[[z//(P*P)%P for f in coeff for z in f[1:]]+[0] for coeff in coefficients]
    primitive=[[sum(v*w for v,w in zip(row,col))%P for col in coefficients] for row in left]
    return {'lifts121':True,'particular':u,'kernel':ker[0],
            'left_kernel':left,'primitive':primitive,
            'nonzero':[(i,f) for i,f in enumerate(primitive) if any(f)]}


SEED_ROOTS = [[[2, 2, 7, 0, 8], [6, 1, 5, 7, 3], [5, 1, 4, 2, 8], [9, 6, 8, 7, 6]], [[2, 10, 10, 5, 3], [6, 9, 6, 5, 10], [5, 3, 0, 4, 4], [9, 9, 7, 0, 5]], [[2, 10, 6, 4, 3], [6, 9, 0, 8, 3], [5, 3, 0, 5, 8], [9, 7, 6, 10, 5]], [[2, 3, 0, 1, 5], [6, 2, 1, 10, 9], [5, 4, 9, 8, 8], [9, 8, 0, 1, 7]]]

CONTROL = [[1740, 56080, 113230, 65648, 104420, 15466, 75482, 47553, 41745], [1722, 56079, 106727, 62, 2170, 18843, 31405, 54571, 34001], [1688, 155915, 89170, 42165, 88613, 26257, 18348, 6292, 242], [1362, 1216, 8, 117, 6, 0, 0, 0, 0]]


def lin(cs,fs,m):
    out=[0]*max(map(len,fs))
    for c,f in zip(cs,fs):
        for i,a in enumerate(f):out[i]+=c*a
    return [x%m for x in out]

def reconstruct(y,m):
    e=len(y[0])-1
    assert all(len(z)==e+1 for z in y)
    q=[conv(z,z) for z in y]
    for i in range(4):q[i][0]-=AA[i]*BB[i]
    A=[x*pow(1128,-1,m)%m for x in lin([-5,6,-1],q[1:],m)]
    B=[x*pow(2820,-1,m)%m for x in lin([91,-81,-10],q[1:],m)]
    K=[x*pow(1128,-1,m)%m for x in lin([905,324,-101],q[1:],m)]
    h=lin([1,-1],[conv(A,B),K],m)
    C=[609%m]
    for j in range(1,2*e+1):
        C.append((h[j]-sum(C[k]*C[j-k] for k in range(1,j)))*pow(1218,-1,m)%m)
    F=[A,B,C,*y]
    assert all(x%m==0 for f in determinant(F) for x in f)
    assert [f[0]%m for f in F]==[x%m for x in ANCHOR]
    return F

def make_seeds():
    seeds=[]
    for y in SEED_ROOTS:
        a,b,c,*_=reconstruct(y,11)
        seeds.append({'y':y,'A':a,'B':b,'C':c})
    return seeds

def check_first_gate(seeds):
    rows=[]
    for i,seed in enumerate(seeds):
        for eta,sign in product((1,2),(1,-1)):
            z=gate(seed,eta,sign)
            assert z['odd_rank']==(38 if i==1 else 39)
            assert len(z['odd_survivors'])==(11 if i==1 else 0)
            if i==1:
                E=actual_seed(seed,eta,sign)
                D=[(j+1)*E[k][j+1]%11 for k,j in slots(True)]
                dline={tuple(c*x%11 for x in D) for c in range(11)}
                survive={tuple(lin_comb(cs,z['odd_kernel'])) for cs in z['odd_survivors']}
                assert survive==dline
            rows.append([i+1,eta,sign,z['odd_rank'],len(z['odd_survivors'])])
    print('PASS: 16 full-matrix pi^3 gates; IV survivors are exactly the derivative line.')
    return rows

def check_ordinary(seeds):
    z=[compute(seed) for seed in seeds]
    assert [q['lifts121'] for q in z]==[False,True,False,False]
    polynomials=[f for _,f in z[1]['nonzero']]
    f=[10,4,10];g=[7,6,6] # ascending coefficients
    assert f in polynomials and g in polynomials
    identity=difference((1,conv([10,2],f)),(1,conv([0,4],g)))
    assert [x%11 for x in identity]==[1,0,0,0]
    assert all(any(sum(c*pow(a,j,11) for j,c in enumerate(h))%11 for h in (f,g)) for a in range(11))
    print('PASS: formal IV obstruction (2z+10)f+4z g=1; no normalized quartic-root/degree-eight-matrix mod1331 lift.')
    return {'f':f,'g':g,'bezout':[[10,2],[0,4]]}

def valuation(x):
    if x==0:return 10**6
    n=0
    while x%11==0:x//=11;n+=1
    return n

def weight(f,shift):
    out=[]
    for j,x in enumerate(f):
        v=2*valuation(x)+shift-j
        assert v>=0
        out.append(0 if v else x//(11**((j-shift)//2))%11)
    return out

def trim(f):
    f=[x%11 for x in f]
    while f and not f[-1]:f.pop()
    return f

def rem(f,g):
    f=trim(f);g=trim(g)
    while len(f)>=len(g):
        a=f[-1]*pow(g[-1],-1,11)%11;j=len(f)-len(g)
        for k,c in enumerate(g):f[j+k]=(f[j+k]-a*c)%11
        f=trim(f)
    return f

def gcd(f,g):
    while trim(g):f,g=g,rem(f,g)
    f=trim(f)
    return [x*pow(f[-1],-1,11)%11 for x in f]

def check_control():
    F=reconstruct(CONTROL,11**5)
    # This mutation uses a genuine highest root coefficient, not a constant.
    bad=[y[:] for y in CONTROL];bad[0][8]+=11**4
    try:reconstruct(bad,11**5)
    except AssertionError:pass
    else:raise AssertionError('negative mutation passed')
    Z=[weight(y,4) for y in CONTROL]
    assert [z[4::2] for z in Z]==[[8,9,4],[3,6,6],[8,7,2],[6,0,0]]
    GA,GB=weight(F[0],8),weight(F[1],8)
    assert GA[:8]==GB[:8]==[0]*8
    U,V=GA[8:],GB[8:]
    assert U==[1,0,5,0,10,0,1,0,7]
    assert V==[4,0,3,0,6,0,4,0,1]
    factors=[[3,0,1],[1,-4,3,1],[-1,-4,-3,1]]
    assert [7*x%11 for x in conv(conv(factors[0],factors[1]),factors[2])]==U
    for f in factors[1:]:
        assert all(sum(c*pow(a,j,11) for j,c in enumerate(f))%11 for a in range(11))
        assert rem(V,f)
    assert gcd(U,V)==[3,0,1]
    # First, the conservative full-polynomial weighted obstruction at 11^9.
    assert min(2*3+4-j for j in range(9))==2
    assert 2*9+16-32==2
    # Sharper: roots mod11^3 fix C mod11^3, since 2*C(0) is a unit.
    cb=[min(valuation(c%1331),3) for c in F[2]]
    assert cb[8]==0 and F[2][8]%11==2
    ab=[max(0,(j-7)//2) for j in range(17)]
    for degree in (24,23):
        assert min(ab[i]+ab[degree-i] for i in range(17) if 0<=degree-i<17)>=4
    # Degree24 first isolates 2*C8*C16; degree23 then isolates 2*C8*C15.
    for degree,unknown in ((24,16),(23,15)):
        others=[cb[i]+cb[degree-i] for i in range(17) if 0<=degree-i<17
                and sorted((i,degree-i))!=[8,unknown]]
        assert min(others)>=4
        cb[unknown]=4
    assert all(2*v+8-j>=0 for j,v in enumerate(cb))
    uv=[x%11 for x in conv(U[::2],V[::2])]
    W=[2]
    for j in range(1,5):
        W.append((uv[j]-sum(W[i]*W[j-i] for i in range(1,j)))*pow(4,-1,11)%11)
    assert W==[2,3,2,3,6]
    assert conv(W,W)[5]%11==4 and uv[5]==6
    # s^5 corresponds to X^26; a mod11^6 error is invisible there.
    assert 2*6+16-26==2>0
    print('PASS: actual mod11^5 determinant point and rejected highest-coefficient mutation.')
    print('PASS: entire D16/e8 root-mod11^3 ball is empty at mod11^6; mod11^5 is sharp.')
    print('PASS: separate full-factor nonsquare certificate also gives the weaker mod11^9 bound.')
    return {'positive_modulus':11**5,'ball_modulus':11**3,'excluded_modulus':11**6,'U':U,'V':V,'W':W}

FINITE_GRAM = {'modulus': 1331, 'source_det_modulus': 161051, 'A': [450, 895, 556, 1009, 323, 554, 935, 819, 958, 550, 297, 968, 1210, 0, 0, 0, 0], 'B': [923, 994, 817, 120, 254, 786, 495, 1027, 1280, 539, 1122, 1210, 726, 0, 0, 0, 0], 'C': [609, 147, 502, 471, 187, 669, 1085, 28, 552, 1287, 275, 363, 242, 0, 0, 0, 0], 'roots': [[409, 178, 95, 429, 602, 825, 946, 968, 484], [391, 177, 247, 62, 839, 209, 792, 0, 726], [357, 188, 1324, 904, 767, 968, 1045, 968, 242], [31, 1216, 8, 117, 6, 0, 0, 0, 0]], 'rows': [{'row': 0, 'frame': [[20, 406, 559, 842, 490, 352, 330, 0, 242], [7, 330, 186, 684, 371, 429, 1034, 1210, 968], [0, 574, 431, 1099, 12, 165, 561, 605, 726], [87, 174, 668, 885, 1171, 0, 0, 0, 0]], 'determinant_sign': 1, 'first_cell': [0, 0, 0, 0], 'second_kernel_dimension': 4, 'verified_modulus': 1331}, {'row': 1, 'frame': [[21, 542, 1180, 1103, 291, 330, 33, 605, 1089], [2, 855, 81, 621, 619, 143, 1023, 968, 363], [21, 1088, 118, 470, 670, 385, 1133, 1210, 605], [84, 954, 608, 735, 688, 0, 0, 0, 0]], 'determinant_sign': 1, 'first_cell': [0, 0, 0, 0], 'second_kernel_dimension': 4, 'verified_modulus': 1331}, {'row': 2, 'frame': [[19, 896, 1264, 492, 639, 1144, 451, 484, 726], [8, 174, 201, 779, 99, 649, 1210, 1089, 0], [59, 129, 224, 595, 519, 1023, 825, 1210, 726], [-64, 1151, 916, 1272, 990, 0, 0, 0, 0]], 'determinant_sign': -1, 'first_cell': [0, 0, 0, 0], 'second_kernel_dimension': 4, 'verified_modulus': 1331}, {'row': 3, 'frame': [[17, 764, 19, 1101, 616, 858, 1177, 847, 242], [6, 461, 302, 69, 439, 275, 1001, 605, 484], [57, 71, 529, 1201, 1199, 803, 660, 1089, 363], [-60, 281, 741, 1088, 9, 0, 22, 0, 363]], 'determinant_sign': -1, 'first_cell': [0, 0, 2, 0], 'second_kernel_dimension': 4, 'verified_modulus': 1331}], 'scope': 'Explicit finite Gram coordinate identity only; exact local path excluded by weighted gate.'}

DEEP_FINITE_GRAM = {'modulus': 14641, 'A': [450, 216605, 1353072, 565221, 693917, 60713, 498751, 1709779, 477313, 1190376, 353925, 807675, 27951, 1537305, 439230, 966306, 0], 'B': [7578, 1270284, 575787, 492469, 1130240, 1005196, 1586431, 278744, 505861, 1701997, 1402995, 180048, 1446797, 175692, 790614, 644204, 0], 'C': [609, 669684, 1512639, 487188, 436150, 1398659, 565682, 46118, 1346314, 806355, 257367, 1290586, 547041, 937024, 395307, 1127357, 0], 'roots': [[1740, 457129, 1232007, 765094, 1070495, 471438, 1597926, 1597442, 1514678], [1722, 1394152, 1760203, 1726941, 5327, 1735536, 548372, 826309, 1328338], [1688, 462694, 1714882, 142353, 156219, 156629, 847, 242, 5324], [1362, 666, 668, 7, 6, 66, 0, 0, 0]], 'rows': [{'row': 0, 'frame': [[20, 3761, 6752, 9301, 14009, 12210, 7260, 3751, 9317], [7, 9955, 5268, 1487, 4353, 6435, 2178, 0, 2662], [0, 11530, 4127, 747, 3411, 5390, 6050, 10164, 1331], [87, 1747, 1416, 1226, 1919, 0, 0, 0, 0]], 'determinant_sign': 1}, {'row': 1, 'frame': [[21, 12268, 5701, 10739, 14305, 11869, 1089, 10890, 5324], [2, 9523, 5009, 2854, 8209, 12078, 7139, 13310, 11979], [21, 11307, 2032, 9237, 11604, 6105, 5324, 11132, 13310], [84, 2120, 1422, 11658, 2657, 0, 0, 0, 0]], 'determinant_sign': 1}, {'row': 2, 'frame': [[19, 6770, 131, 10183, 11749, 4103, 10164, 13189, 5324], [8, 11185, 7175, 14034, 2497, 11495, 5324, 6655, 0], [59, 8687, 7935, 5380, 2939, 11891, 13189, 9075, 10648], [-64, 12954, 3237, 2856, 5126, 0, 0, 0, 0]], 'determinant_sign': -1}, {'row': 3, 'frame': [[17, 3492, 4705, 13707, 2057, 12364, 11132, 4356, 3993], [6, 2056, 7199, 1873, 6544, 4488, 6413, 5445, 2662], [57, 10906, 727, 8857, 13882, 11176, 10043, 7381, 13310], [-60, 14416, 7517, 7853, 9, 88, 0, 242, 5324]], 'determinant_sign': -1}], 'elapsed_s': 3.518754752003588, 'scope': 'fixed supplied determinant point, finite Gram audit only'}
DEEP_CONTROL = [[1740, 457129, 1232007, 765094, 1070495, 471438, 1597926, 1597442, 1514678], [1722, 1394152, 1760203, 1726941, 5327, 1735536, 548372, 826309, 1328338], [1688, 462694, 1714882, 142353, 156219, 156629, 847, 242, 5324], [1362, 666, 668, 7, 6, 66, 0, 0, 0]]

def check_finite_gram(d=FINITE_GRAM, roots=CONTROL):
    m=d["modulus"]
    F=reconstruct(roots,m)
    assert [[c%m for c in d[k]] for k in ("A","B","C")]==F[:3]
    assert [[c%m for c in r] for r in d["roots"]]==[[c%m for c in r] for r in F[3:]]
    anchors=((20,7,0,87),(21,2,21,84),(19,8,59,-64),(17,6,57,-60))
    for row in d["rows"]:
        i=row["row"];u,v,w,z=row["frame"]
        assert tuple(f[0] for f in (u,v,w,z))==anchors[i]
        assert all(len(f)<=9 for f in (u,v,w,z))
        a=F[0][:];b=F[1][:];a[0]-=AA[i];b[0]-=BB[i]
        tests=[difference((1,conv(u,u)),(1,conv(v,v)),(-1,a)),
               difference((1,conv(w,w)),(1,conv(z,z)),(-1,b)),
               difference((1,conv(u,w)),(1,conv(v,z)),(-1,F[2])),
               difference((1,conv(u,z)),(-1,conv(v,w)),(-row["determinant_sign"],F[i+3]))]
        assert all(c%m==0 for f in tests for c in f)
    assert len(d["rows"])==4
    print(f"PASS: four explicit degree<=8 anchored Gram frames, including oriented roots, modulo{m}.")

def check_deeper_control():
    reconstruct(DEEP_CONTROL,11**6)
    assert all(row[8]%(11**3)==0 for row in DEEP_CONTROL)
    top=[row[8]//(11**3)%11 for row in DEEP_CONTROL]
    assert top==[5,8,4,0]
    assert (top[0]**2+top[1]**2-2*top[2]**2)%11==2
    check_finite_gram(DEEP_FINITE_GRAM,DEEP_CONTROL)
    bad=json.loads(json.dumps(DEEP_FINITE_GRAM))
    bad['rows'][0]['frame'][0][8]+=1
    try:check_finite_gram(bad,DEEP_CONTROL)
    except AssertionError:pass
    else:raise AssertionError('Gram coordinate mutation passed')
    print('PASS: separate actual det11^6 point, four Gram11^4 frames, and rejected coordinate mutation.')
    print('PASS: its whole root-mod11^4 ball fails mod11^7 by the highest cofactor coefficient.')

def check_integers():
    exact=[[450],[7578],[609],*[ [c] for c in KK]]
    assert all(x==0 for f in determinant(exact) for x in f)
    columns=[((20,7),(0,87)),((21,2),(21,84)),
             ((19,8),(59,-64)),((17,6),(57,-60))]
    for i,(u,v) in enumerate(columns):
        assert sum(x*x for x in u)+AA[i]==450
        assert sum(x*x for x in v)+BB[i]==7578
        assert sum(x*y for x,y in zip(u,v))==609
    n=1169118
    rows=[(6,4,500,958),(8,5,714,806),(4,6,376,1006),(10,7,390,938)]
    for c,d,a,b in rows:assert a*a+b*b+3**c+5**d==n
    crossed=n-3**4-5**4
    assert crossed==1168412 and crossed%49==7
    print('PASS: exact constant Gram coordinates, four actual integer representations, crossed-label v7=1.')
    return {'n':n,'rows_c_d_a_b':rows,'crossed_remainder':crossed}

def main():
    start=time.perf_counter();seeds=make_seeds()
    rows=check_first_gate(seeds)
    ordinary=check_ordinary(seeds)
    control=check_control();check_finite_gram();check_deeper_control();integers=check_integers()
    print(json.dumps({'ramified_rows':rows,'ordinary_IV':ordinary,
      'finite_control':control,'integer_controls':integers,
      'elapsed_seconds':round(time.perf_counter()-start,6)},ensure_ascii=False))
    print('Scope: finite algebra plus the report\'s parity-descent argument; no root<=6 census claim.')

if __name__=='__main__':main()
