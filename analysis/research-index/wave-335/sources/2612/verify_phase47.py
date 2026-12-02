#!/usr/bin/env python3
"""Exact phase 47 on frozen signed D=13, split by existing coprime blocks."""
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

blocks=v["red"]
assert list(blocks)==[29,30,31,32,33,35]
assert prod(blocks.values())==R
assert all(gcd(m,R//m)==1 for m in blocks.values())
lanes=list(limbs(47,1))
assert [side for side,_,_,_ in lanes]==[1,17]
expected={}
for line in """1 29 0 1917878398 65536 35be05c3f662f4f27058057c5e9bca351ea70fe5d318a3aa0154eb78606b836d
1 30 0 1917878398 65536 14594775f8646ded54a0eefc6958af81115b1efd55333b79885a6905aaa509d9
1 31 0 1917878398 65536 a60887711ffe130595b990bc7cc372d1d8482322081423f0f6b4002b8045a682
1 32 0 1917878398 65536 f6af578c69baf4fe299942041505169f1f6969a17ee44c27a4784b831dd81b32
1 33 0 1917878398 65536 154c70d1dc34a5c04689a0ac6bfeb8d9f9f2c0c38f4054d46068ede1aa6bea7c
1 35 0 958939199 32768 b80d7a96a36d36274b5e6c8b98131a6e3d1f8805a5c6cd14861cee1ee014f351
1 35 958939199 958939199 32768 0bb1f3b86c758e4ab470288e4bf76c76158651f2b20f0a17db9691a982df3fae
17 29 0 1917878398 65536 8fbd2ba9ab4fd67353155f7b917a49bb182c9ee4270b3feb62c21c77165bbb27
17 30 0 1917878398 65536 30de9961b8758f3c1114d7d8bd6153fdaab8b485a42d6b6d9ef0a892e2c5d833
17 31 0 1917878398 65536 9b7aaf9e340bf686812b44d930732dc6dfa60c5f0476c9e42114ff6a5e474687
17 32 0 1917878398 65536 a22bfbb5e11007199517ee27d2617e3d7764b9bd9606c97ca39bfc78700d1305
17 33 0 1917878398 65536 ab9f49380f3d7b130156e02897dd082fcc9bacc1933409236c934a0ddc146199
17 35 0 958939199 32768 bec8c1abbc6ffb4257e85df2355d2d948f5ea87937b21670ead25cf798ad8065
17 35 958939199 958939199 32768 98d3a3b07ec98a760518ace9e01bed681fb1fefc8cb918e6564223ef096263ea""".splitlines():
    side,i,offset,count,D,acc=line.split()
    key=(int(side),int(i),int(offset))
    assert key not in expected
    expected[key]=(int(count),int(D),acc)
expected_crt=dict(zip((1,17),("4310e745aa4a56d39c7354181aaa26b51ea24865c8335e8896431fceda525d87","0f463e392358cc90734d83370342ccef3fca3c71e2efa2782d448e038ed31bb5")))
assert len(expected)==14

def check_job(task):
    side,i,a,b,offset,count,D=task
    m=blocks[i]
    c,tail=divmod(count,D)
    denominator_bound=max(D,D**2//2+D//4,D//2+D*(c-1))
    assert 0<c<=D+1 and denominator_bound<cutoff+1
    count0,D0,acc=expected[side,i,offset]
    assert (count,D)==(count0,D0)
    value,hits=run_lane(m,a+offset*b,b,count,D)
    got=sha256(format(value,"x").encode()).hexdigest()
    assert not hits and gcd(value,m)==1 and got==acc
    print("J47_MODULAR_PRODUCT",side,i,offset,count,D,c,tail,denominator_bound,got,flush=True)
    return side,i,value

def check_jobs(jobs):
    return [check_job(job) for job in jobs]

switches={"--serial","--check-controls-only"}
only=set(int(arg) for arg in sys.argv[3:] if arg not in switches) or {1,17}
assert only <= {1,17}
jobs=[]
for side,a,b,n in lanes:
    assert n==1917878398 and b==32*3**95
    assert EL <= a < EL+b and EU-b < a+(n-1)*b <= EU
    assert a%96==side
    assert (sigma-(13*H*a)**2-3**94)%3**95==0
    if side not in only:
        continue
    for i in blocks:
        if i==35:
            size=n//2
            intervals=((0,size,2**15),(size,n-size,2**15))
        else:
            intervals=((0,n,2**16),)
        assert intervals[0][0]==0 and sum(length for _,length,_ in intervals)==n
        assert all(off+length==off1 for (off,length,_),(off1,_,_) in zip(intervals,intervals[1:]))
        jobs.extend((side,i,a,b,off,length,D) for off,length,D in intervals)

if "--check-controls-only" in sys.argv[3:]:
    assert len(jobs)==7*len(only)
    assert all(expected[side,i,off][:2]==(length,D)
               for side,i,_,_,off,length,D in jobs)
    print("J47_CONTROL_AND_PARTITION_READY",len(jobs),flush=True)
    raise SystemExit(0)

if "--serial" in sys.argv[3:]:
    results=check_jobs(jobs)
else:
    with ThreadPoolExecutor(2) as pool:
        heavy=pool.submit(check_jobs,[job for job in jobs if job[1]==35])
        light=pool.submit(check_jobs,[job for job in jobs if job[1]!=35])
        results=heavy.result()+light.result()
assert len(results)==7*len(only)
for side in sorted(only):
    digits={i:1 for i in blocks}
    for ph,i,value in results:
        if ph==side:
            digits[i]=digits[i]*value%blocks[i]
    value=sum(x*(R//blocks[i])*pow(R//blocks[i],-1,blocks[i])
              for i,x in digits.items())%R
    digest=sha256(format(value,"x").encode()).hexdigest()
    assert gcd(value,R)==1 and digest==expected_crt[side]
    print("FULL_J47_CRT",side,digest,flush=True)
print("EXCLUDED_J47_POINTS",1917878398*len(only),flush=True)
