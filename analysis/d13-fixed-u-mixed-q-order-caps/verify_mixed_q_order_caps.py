#!/usr/bin/env python3
"""Exact prime-size and order bounds on the genuine mixed q branches."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from hashlib import sha256
import sys

seed_bytes = Path(sys.argv[1]).read_bytes()
assert sha256(seed_bytes).hexdigest() == "80b740dca360bc8301cae56cf9a93b4eab715e3d7ab598a83a5b1e4c014f45e1"
with ZipFile(BytesIO(seed_bytes)) as seed:
    interpolation_bytes = seed.read("D13_fixed_U_interpolated_phases.zip")
assert sha256(interpolation_bytes).hexdigest() == "5c036d84a2fa4d31dd3099d928d08a97d636aeede084e242f066267719b466a6"
with ZipFile(BytesIO(interpolation_bytes)) as seed:
    phase_bytes = seed.read("D13_fixed_U_mixed_and_phase49.zip")
    reference = seed.read("verify_fast_phases.py").decode()
read_phase = "\nraw=Path(sys.argv[1]).read_bytes()\n"
reference = reference.split('if __name__=="__main__":')[0]
assert reference.count(read_phase) == 1
exec(reference.replace(read_phase, "\nraw=phase_bytes\n"))

def check_signed_controls():
    e = 6065816916062199861209125813070686788456503315399162885777
    k, rem = divmod(N,e)
    assert rem == 0 and EL <= e <= EU and lo <= k <= hi
    assert gcd(e,R) == q*p3 and v["x"]["phase_e"](e) == 2
    signed_R = g*k-13*H*e
    left = sigma-signed_R**2
    right = left+52*A
    assert min(signed_R,left,right) > 0 and k%f[25] == 0
    def is_local(value,p):
        valuation = 0
        while value%p == 0:
            value //= p
            valuation += 1
        return valuation%2 == 0 and (value%8 == 1 if p == 2 else pow(value%p,(p-1)//2,p) == 1)
    assert all(is_local(value,p) for p in (2,3,13,17,19,f[25]) for value in (left,right))
    assert all(isqrt(value)**2 != value for value in (left,right))
    step = 32*3**5
    assert reference_check(R//q,e//q-step*37,step,80,16) == [(37,p3)]
    _,a,b,n = next(limbs(47,1))
    assert n > 20493 and not reference_check(R,a,b,20493,256)
    print("SIGNED_NEGATIVE_AND_J47_PREFIX",e,37,p3,20493,flush=True)

check_signed_controls()

def check_unit(m,a,b,n,d,digest):
    assert 0 < n and n//d <= d+1 and d*d+d < cutoff+1
    value,hits = run_lane(m,a,b,n,d)
    assert not hits and gcd(value,m) == 1
    assert sha256(format(value,"x").encode()).hexdigest() == digest

initial_end = isqrt(EU//(q*p2))
final_end = isqrt(isqrt(EU//q))
assert (initial_end, final_end) == (20205053355,296728550908)
assert final_end**4 <= EU//q < (final_end+1)**4
residual = R//(q*F0)
assert R == q*F0*residual and gcd(residual,q*F0) == 1
reduce_block = {i:v["red"][i]//gcd(v["red"][i],q*F0) for i in orders}
assert prod(reduce_block.values()) == residual
size_tables = (
    (cutoff+1,initial_end,"""29 6525659 4096 a51d9cd3f7c0b66cffa2d2f26207aa306ff2cff1b291c4a401bc7dabed73ffb8
30 5838747 4096 bbe24e35a45470c41ff3f47945daffab45364a8885e92baa2d9d8c1608d23a7d
31 3091101 2048 b7c4c32ab4b14bea8bf196ad65e01ae8a9ff5c422ae014b0dce708a273a5daa8
32 2175219 2048 81143cce936b4be2c5f6e3b5f61ac757ee26429baf1204fb09ec3f35dc0bc6ae
33 1946249 2048 c6135a11d8ab55caad41674f231aedf071efd862ce3557b2fb5b93cad02df1ae
35 343456 1024 aa6dd146905f0dd759e9d5cbd82e9ac9a1f5a8283e62df345dbb38042ce35e4a"""),
    (initial_end+1,final_end,"""29 112958945 16384 d7c8a09c400744aee71aaa26e76c5426b9e75815a88dcec2c8de5d9655028ffb
30 101068530 16384 dccc48540d7cde894e184907c4df815df055f0b19378b4df92522709459b8b3f
31 53506869 16384 0c0d33aabef7e9bdcc6cbf98cad4c1891e8c73fad6767c87652c9afd3b929cd2
32 37652982 16384 af46211f26c9a9bafce93b9fe851bea58b70ed187cbcc588d75f8e6cda42d446
33 33689510 16384 ce052c464ce1f9db5b223c8a05baa30871b7d84b282559d29427a56d60c5066a
35 5945207 16384 d4aafa340af5f41efd5ba297eb8d88e1df01f79dae5bfcc20df60bfa16ae1de0"""),
)
for lower, upper, rows in size_tables:
    table = [s.split() for s in rows.splitlines()]
    assert [int(row[0]) for row in table] == list(orders)
    for i0,n0,d,digest in table:
        i,d = int(i0),int(d)
        M = orders[i]
        a = 1+M*ceil(lower-1,M)
        n = (upper-a)//M+1
        assert n == int(n0)
        check_unit(reduce_block[i],a,M,n,d,digest)
        print("ORDER_PRIME_SIZE",lower,upper,i,M,a,n,d,digest,flush=True)

pmin = final_end+1
assert pmin**4 > EU//q and pmin**2 > EU//(q*p2) and pmin**3 > EU//(q*p3)
for F,kmax in ((q,3),(q*p2,1),(q*p3,2)):
    assert pmin**kmax <= EU//F < pmin**(kmax+1)
    print("Q_MULTIPLICITY_CAP",F,kmax,[(k, EU//(F*pmin**k)) for k in range(1,kmax+1)],flush=True)

def known_divisors(U):
    vals=[1]
    for p,a in known:
        vals=sorted(s*p**k for s in vals for k in range(a+1) if s*p**k<=U)
    return vals
for i in (22,23,24):
 F=q*f[i]
 assert pmin*pmin>EU//F and p2>EU//F
 sopts=known_divisors(EU//(F*pmin))
 assert all(f[i]%s!=0 for s in sopts[1:])
 rcount=Counter();jcount=Counter();scount=set();countsum=0;dg=sha256()
 for d in sopts:
   for idx,M in orders.items():
    L,U=max(ceil(EL,F*d),pmin),EU//(F*d)
    if L>U:continue
    pass17,pass19=symbols(F*d)
    if (M%17==0 and not pass17) or (M%19==0 and not pass19):continue
    v0=True
    for j in range(1,22):
       for side,a,b,n in limbs(j,F*d):
        if not n:continue
        delta=gcd(b,M)
        if (1-a)%delta:continue
        m=M//delta
        start=a+b*((1-a)//delta*pow(b//delta,-1,m)%m)
        step=b*m
        start+=ceil(L-start,step)*step
        n=max(0,(U-start)//step+1)
        if n:
          dg.update(f"{i}:{d}:{idx}:{j}:{side}:{n}\n".encode())
          scount.add(d);jcount[j]+=1
          rcount[idx]+=int(v0);v0=False
          countsum+=n
 expected = {
    22:(61,40,103,899,8635082414404,14,"4dffc7928d9a63709008733959ac1d3f8285707291287954ee1ac32e5517f388"),
    23:(61,35,81,788,70989905022,12,"a47b6b01f84188e2e3201c2fc821e4c8c472fab3cb886a87ecf12dbd19d84a46"),
    24:(53,28,70,652,35951049106,13,"00bab6876a0714f94353e52228a2f6cf5e9814abf1560b842085d7918d60f8aa"),
 }
 observed=(len(sopts),len(scount),sum(rcount.values()),sum(jcount.values()),countsum,max(jcount),dg.hexdigest())
 assert observed == expected[i]
 print("LARGE_Q_ORDER_LEDGER",i,observed,flush=True)

expected={}
for row in """qp2 11 1 2853034 2048 6e4cb6e9afc99ba21b85648dc5f8dade78429f7e61651db4f25c3361c9905ebc
qp2 11 17 2853034 2048 80aaac79b3dfdddc52c266fa5b527cb8f98ad47fc8d74db9ea9a098068fea3b0
qp2 12 1 317004 1024 5b99ed1fb00a2e6520816bda9e649205f863dcffed0c8d900ebdf933cc3a8955
qp2 12 17 317004 1024 8c7249b350ba9399ff9dd77559fcd1a7e6d876fb7b3b53c1e4e2d4f3f10995c7
qp2 13 1 35223 256 e9caa515e198127505d56e34489a63ae1857ddfe72e0328dd66f86d21ffa8fd9
qp2 13 17 35222 256 210cd27b2603292fb2259303f7c268768543729cb494d3af5b121975dcca0b9b
qp2 14 1 3914 64 3ef53721135d5b42b677a31b9169417f0550ca3e309c376f183fcf45f9afbdf7
qp2 14 17 3914 64 ffdd9ec862b29b1d50a557213dcfb529581528467bfabe1868e9c569bc557c3f
qp2 15 1 435 32 029444d48a321ae08e17dace29c949d4afe19ad4fe7f75eb0c0cefefa0801248
qp2 15 17 435 32 27ed8b3033fe00841c774bb56f9d9722f51fee19058b23ba477e261524cb7334
qp2 16 1 49 8 cd329741f479abe2163487ee6c89ba2575cb525e6f71d5daf7c39e105dd7213e
qp2 16 17 48 8 f25d1367fc7cb5e5d9f9124c446b78653d799774eeac78efb67ff11b95d3aca6
qp2 17 1 5 2 ef33e26497f7f25614222add4a1be7588f0a9667789f610d508546360bb83d18
qp2 17 17 5 2 007df48e7da47d79f4f3dbcf071fba702e779eb86b09933472675f3d245d84df
qp2 18 1 1 1 ab0180248224d51f0e96f4e739ea1f28000bcd9b64d295e561a9c32054f8607d
qp2 18 17 1 1 60439cad69a3916569aebd81e0ec107e0683b8e4f54a6bb62786e5b761481af9
qp3 20 1 2522756 2048 6022bac1ddf25377f5cff2f3cc082254515a2a560ae7e6b3cb53c0aa5f86cb38
qp3 20 17 2522756 2048 4fe398b5685e4e2772d6c62b587ffb3ee48cabb9303217ea28f884c2e74a3909
qp3 21 1 280306 1024 35f7639bc250d32456dab7cf17417d595dd6c8c239cddbf2205ce469e3314376
qp3 21 17 280306 1024 5722019fa630a56d258bc542a3f927d8888ef439b0be3e4cb777dbd8b81531ec
qp3 22 1 31145 256 f7568b46f8b7ddd26b62325832633cd2a7aa9425d739f651a37aceab523e115d
qp3 22 17 31145 256 fb7045e68f6965e152f98ebf19ca4095a6bb7302bacb19803ab1d45a55abea85
qp3 23 1 3460 64 6cdcb46e1987cc3f66f379df04ed9b9bfda2413f062a10aec865d90363bb6d9f
qp3 23 17 3461 64 a9e4a0d1815b76ee20d8a0688822f28de3184487207236c661c1902ba53ad3c7
qp3 24 1 384 32 bbca69006c5783ff77973d5bc4c63376e8cbc8e4a4d2ace3a28bf3ca3c3851a4
qp3 24 17 385 32 419dca4e6d27c9a784831d4bd587415cb414b5ba437e7ce94bda3d674612fcc0
qp3 25 1 42 8 04d562e50635b600a6e3e592d5344f503f233f9447c6ae47ff2110948436d6e9
qp3 25 17 42 8 df69261ce581dab32a2709d60730e92e8dfe86a9ca5e15f244cd701848895740
qp3 26 1 5 2 1a62c507c68e94c98369664384bf577384af71f4e306810fb635e8e5454711bd
qp3 26 17 5 2 fb9c71777a3614579c80d0562dbe2822bdd9d924a0e858143ea6c2a5d5697850
qp3 27 1 1 1 927391abc157d721aa67b2352410a72808257dfc49486fc956aaa9c6fe89a74e
qp3 27 17 1 1 f57bd866f905823f4391363ce8109793829397611a6b0d8460b48710bc8588c3""".splitlines():
    name,j,ph,n,d,digest=row.split()
    key=(name,int(j),int(ph))
    assert key not in expected
    expected[key]=(int(n),int(d),digest)
tasks=[]
for name,F,J in (("qp2",q*p2,11),("qp3",q*p3,20)):
    for j in range(J,36):
        for ph,a,b,n in limbs(j,F):
            if n:
                d=1
                while n//d>d+1:
                    d*=2
                key=(name,j,ph)
                n0,d0, digest=expected[key]
                assert (n,d)==(n0,d0)
                tasks.append((key,R//F,a,b,n,d,digest))
assert len(tasks)==len(expected)==32
def check_phase(task):
    key,*values=task
    check_unit(*values)
    print("CLOSED_Q_MIXED",key,values[-3],values[-2],values[-1],flush=True)
with ThreadPoolExecutor(2) as pool:
    list(pool.map(check_phase,tasks))
counts=[sum(task[4] for task in tasks if task[0][0]==name) for name in ("qp2","qp3")]
assert counts==[6419328,5676200]
print("COMPLETE_Q_THRESHOLDS",counts,flush=True)
