#!/usr/bin/env python3
"""Fixed base-2 probable-prime test; failure is a deterministic composite proof.

No factor trial division, factor search, or base scan. Uses libgmp through
ctypes when --backend=gmp, Python integers otherwise. --benchmark first
measures one 4096-bit exponent with the literal 146328-bit modulus.
"""
import argparse
import ctypes
import ctypes.util
import hashlib
import json
from datetime import datetime,timezone
from math import prod
from pathlib import Path
from time import perf_counter,process_time
from verify_original_gcds import PINS,phi3

def shahex(n): return hashlib.sha256(format(n,'x').encode()).hexdigest()

def original_R(inputs):
    raw={name:(inputs/name).read_bytes() for name in PINS}
    assert {name:hashlib.sha256(v).hexdigest() for name,v in raw.items()}==PINS
    seed=json.loads(raw['axes.json'])[0]
    A=(3**92378-3**22610)//2;S=(3**92378+3**22610)//2
    a=int(seed['a_hex'],16)
    d=seed['q']*3**seed['ell']*prod(phi3(k) for k in seed['J'])
    assert A%a==S%d==0
    L,T=A//a-13*a,S//d-13*d
    numerator=L*L+T*T
    denom=676*4928280609526098125606605
    R,rem=divmod(numerator,denom)
    assert rem==0 and R.bit_length()==146328
    assert shahex(R)=='a0f276f2c644f57abc3f4a4a918fc44c63fe7c159d55c666268e47ae9146b9e2'
    return R

class GMP:
    class Z(ctypes.Structure):
        _fields_=[('_mp_alloc',ctypes.c_int),('_mp_size',ctypes.c_int),
                  ('_mp_d',ctypes.POINTER(ctypes.c_ulong))]
    def __init__(self):
        self.lib=ctypes.CDLL(ctypes.util.find_library('gmp'))
        P=ctypes.POINTER(self.Z)
        for name,params,result in (
            ('init',[P],None),('clear',[P],None),
            ('set_str',[P,ctypes.c_char_p,ctypes.c_int],ctypes.c_int),
            ('get_str',[ctypes.c_char_p,ctypes.c_int,P],ctypes.c_char_p),
            ('sizeinbase',[P,ctypes.c_int],ctypes.c_size_t),
            ('powm',[P,P,P,P],None)):
            f=getattr(self.lib,'__gmpz_'+name);f.argtypes=params;f.restype=result
            setattr(self,name,f)
        self.version=ctypes.c_char_p.in_dll(self.lib,'__gmp_version').value.decode()
    def power(self,b,e,m):
        vals=[self.Z() for _ in range(4)]
        for v in vals:self.init(ctypes.byref(v))
        try:
            for v,x in zip(vals[:3],(b,e,m)):
                assert self.set_str(ctypes.byref(v),format(x,'x').encode(),16)==0
            self.powm(ctypes.byref(vals[3]),*(ctypes.byref(v) for v in vals[:3]))
            buf=ctypes.create_string_buffer(self.sizeinbase(ctypes.byref(vals[3]),16)+2)
            self.get_str(buf,16,ctypes.byref(vals[3]))
            return int(buf.value,16)
        finally:
            for v in vals:self.clear(ctypes.byref(v))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--output-dir',type=Path,required=True)
    p.add_argument('--benchmark',action='store_true')
    p.add_argument('--backend',choices=['gmp','python'],default='gmp')
    args=p.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    begin=datetime.now(timezone.utc).isoformat();setup_wall=perf_counter();setup_cpu=process_time()
    R=original_R(args.inputs)
    backend=GMP() if args.backend=='gmp' else None
    power=backend.power if backend else pow
    # Cross-check the binding with two exact standard-library controls.
    assert power(2,12345,359125)==pow(2,12345,359125)
    assert power(2,257,R)==pow(2,257,R)
    setup={'wall_seconds':perf_counter()-setup_wall,'cpu_seconds':process_time()-setup_cpu}
    d=R-1;s=0
    while d%2==0:d//=2;s+=1
    e=(1<<4096)-1 if args.benchmark else d
    wall=perf_counter();cpu=process_time()
    x=power(2,e,R)
    elapsed={'wall_seconds':perf_counter()-wall,'cpu_seconds':process_time()-cpu}
    report={'started_utc':begin,'finished_utc':datetime.now(timezone.utc).isoformat(),
        'R_bits':R.bit_length(),'R_hex_sha256':shahex(R),
        'backend':args.backend,'gmp_version':backend.version if backend else None,
        'base':2,'benchmark':args.benchmark,'exponent_bits':e.bit_length(),
        'setup':setup,'exponentiation':elapsed,'residue_hex_sha256':shahex(x)}
    if args.benchmark:
        report['actual_odd_exponent_bits']=d.bit_length()
        report['approx_linear_time_for_actual_seconds']=elapsed['wall_seconds']*d.bit_length()/e.bit_length()
        fname='base2_benchmark.json'
    else:
        # A strong test with ONE prescribed base. Every square is retained.
        chain=[x]
        for _ in range(s-1):chain.append(chain[-1]*chain[-1]%R)
        accepted=(chain[0]==1 or R-1 in chain)
        report.update({'v2_R_minus_1':s,'strong_test_passes':accepted,
            'result':'UNKNOWN_BASE2_PASSED' if accepted else 'PROVED_COMPOSITE',
            'chain_hex_sha256':[shahex(v) for v in chain],
            'chain_is_one':[v==1 for v in chain],
            'chain_is_minus_one':[v==R-1 for v in chain],
            'fermat_residue_hex_sha256':shahex(chain[-1]*chain[-1]%R),
            'fermat_residue_is_one':chain[-1]*chain[-1]%R==1,
            'no_factor_or_prime_claim':True})
        (args.output_dir/'R.hex').write_text(format(R,'x')+'\n')
        (args.output_dir/'base2_odd_residue.hex').write_text(format(x,'x')+'\n')
        fname='base2_compositeness_receipt.json'
    (args.output_dir/fname).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
