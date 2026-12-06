#!/usr/bin/env python3
"""Offline certificate for D13 (443713,17), owner 31, phase 587."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
PINS = {
    "receipt.json": "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "export_f34.py": "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e",
    "upstream-3337-receipt.json": "0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c",
    "pinned-parent.json": "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c",
    "fast_progression.cpp": "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608",
}


def digest(data):
    return sha256(data).hexdigest()


def source(name):
    data = (ROOT / "inputs" / name).read_bytes()
    assert digest(data) == PINS[name], name
    return data


def crt(a, d, b, m):
    return a + d * ((b - a) * pow(d, -1, m) % m), d * m


def modular_product(xs, m):
    value = 1
    for x in xs:
        value = value * x % m
    return value


def count(labels, lo, hi, period):
    return sum((hi-a)//period - (lo-1-a)//period for a in labels)


def addresses(labels, lo, hi, period):
    return sorted(
        x for a in labels
        for x in range(lo + (a-lo) % period, hi+1, period)
    )


def main(tmp):
    rec = loads(source("receipt.json"))
    stock = {o: int(z, 16) for o, z in loads(source("stocks.json"))}
    state, owners, L, U, D = rec["unclosed_state_one_arms"][0]
    assert (rec["j"], rec["partial_key"], state, owners) == (1, [443713, 17], 1, [31])
    M = stock[31]
    E = 443713 * rec["denominator"]

    env = {"__name__": "archive"}
    exec(compile(source("export_f34.py"), "pinned/export_f34.py", "exec"), env)
    archive = b64decode("".join(loads(source("pinned-parent.json"))["base64"]), validate=True)
    assert digest(archive) == "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
    path = tmp / "native.zip"
    path.write_bytes(archive)
    f = env["compute"](env["fields"](path), loads(source("upstream-3337-receipt.json")))
    Q, rem = divmod(f["N"], E)
    assert rem == 0 and Q % M == 0 and gcd(Q//M, M) == 1
    EL, EU = rec["height"]
    assert E*(L-D) < EL <= E*L <= E*U <= EU < E*(U+D) and E*L % 32 == 17
    H = f["F"]*f["G"]
    sigma, C, V, K = f["sigma"], f["sigma"]+52*f["A"], f["g"]*Q, 13*H*E

    p, l, q = 53, 47, 4297
    assert all(all(v % d for d in range(2, 1+isqrt(v))) for v in (p,l,q))
    assert gcd(V*K, p*l*q) == 1
    assert (sigma%q, C%q, K%q, V%q) == (169, 69, 2512, 1711)
    w, period = p*l, D*p**3*l*q

    def unit(x, m):
        return pow(x, (m-1)//2, m) == 1

    def P(u, c, m):
        u %= m
        return ((c%m)*u*u - ((V%m)-(K%m)*u*u)**2) % m

    def original(u, label):
        e = E*u
        assert EL <= e <= EU and e % 32 == 17 and (u-L) % D == 0
        d, t = H*e, Fraction(f["g"]*f["N"], e)
        trace = t-13*d
        lower_sq, upper_sq = sigma-trace*trace, C-trace*trace
        assert d*t == f["S"] and trace > 0
        assert Fraction(sigma-f["L0"]**2) <= trace*trace <= sigma-f["L1"]**2
        assert f["t0"] <= t <= f["t1"] and f["V0"] <= t+13*d <= f["V1"]
        assert (trace.numerator*pow(trace.denominator,-1,q))**2 % q == label
        for m in (p**3, l, q):
            residues = tuple(x.numerator*pow(x.denominator,-1,m)%m for x in (lower_sq,upper_sq))
            assert tuple(x*u*u%m for x in residues) == (P(u,sigma,m),P(u,C,m))
            assert unit(residues[0], p if m==p**3 else m)
            if m == p**3:
                assert residues[1] % p**2 == 0 and unit(residues[1]//p**2,p)
            else:
                assert unit(residues[1],m)

    def physical_endpoint(u):
        t = V-K*u*u
        assert t>0 and (sigma-f["L0"]**2)*u*u <= t*t <= (sigma-f["L1"]**2)*u*u
        assert f["t0"]*u <= V <= f["t1"]*u and f["V0"]*u <= V+K*u*u <= f["V1"]*u

    physical_endpoint(L)
    physical_endpoint(U)

    R53 = {u for u in range(1,p**3) if P(u,C,p**3)%p**2==0
           and unit(P(u,C,p**3)//p**2,p) and unit(P(u,sigma,p),p)}
    R47 = {u for u in range(1,l) if unit(P(u,C,l),l) and unit(P(u,sigma,l),l)}
    roots = sorted({r%p**2 for r in R53})
    assert roots == [157,199,2610,2652] and len(R53)==104
    assert R47 == {4,10,14,15,32,33,37,43}

    old = {712,1011,3286,3585}
    new = {1572,1871,2426,2725}
    for label, slots in ((418,old),(587,new)):
        assert len(slots)==4 and all(P(u,label,q)==0 for u in slots)
        assert unit(sigma-label,q) and unit(C-label,q)

    bases = [crt(*crt(L,D,r,p**3),s,l) for r in sorted(R53) for s in sorted(R47)]
    def classes(slots):
        return {crt(a,m,t,q)[0]%period for a,m in bases for t in slots}

    solver = tmp / "solver"
    pre, marker, _ = source("fast_progression.cpp").partition(b"static Vec block_products")
    assert marker
    suffix = (ROOT / "grouped_suffix.cpp").read_bytes()
    cpp = tmp / "solver.cpp"
    cpp.write_bytes(pre + suffix)
    run(["g++", "-std=c++17", "-O3", str(cpp), "-lgmpxx", "-lgmp", "-o", str(solver)], check=True)

    def evaluate(a,c,n,J,mus,block):
        inputs = [M,a,c,n,q,w,len(J),block,len(mus),*J,*mus]
        ret = run([str(solver)], input=" ".join(map(str,inputs)), capture_output=True, text=True)
        if ret.returncode != 0:
            raise ArithmeticError(ret.stderr)
        B, fringe, divisor, value = ret.stdout.split()
        B, fringe, divisor, value = int(B),int(fringe),int(divisor),int(value,16)
        assert gcd(value,M)==divisor and 0<=value<M
        return B,fringe,divisor,value

    partitions, all_rows, all_fringe, sample_controls = [], [], [], []
    values = []
    sample_span = 6*q*w+17
    for h, X, expected, expected_fringe in [
        (860,623738841342784150094242,1315953450,739),
        (-860,623738834603920164543874,1315953591,593),
    ]:
        assert X%q==h%q and X%(p**3*l)==0 and (X-2*L)%D==0 and gcd(X,M)==1
        src = {u for u in old if (h-u)%q in new}
        dst = {(h-u)%q for u in src}
        assert len(src)==len(dst)==2
        source_classes, target_classes = classes(src), classes(dst)
        assert {(X-r)%period for r in source_classes} == target_classes
        lo,hi=max(L,X-U),min(U,X-L)
        assert count(target_classes,lo,hi,period)==expected
        fringe = addresses(target_classes,L,lo-1,period)+addresses(target_classes,hi+1,U,period)
        assert len(fringe)==expected_fringe and len(set(fringe))==expected_fringe
        assert all(not L<=X-v<=U for v in fringe)
        assert count(target_classes,L,U,period)==expected+expected_fringe
        all_fringe.extend(fringe)
        partitions.append(dict(h=h, center=X, lo=lo, hi=hi, source=sorted(src),
                               target=sorted(dst), paired=expected, physical_fringe=len(fringe)))
        seen = set()
        for root in roots:
            x, c = crt(L,D,root,p**2)
            a = lo+(x-lo)%c
            n = (hi-a)//c+1
            J = [j for j in range(w) if (a+c*q*j)%p**3 in R53 and (a+c*q*j)%l in R47]
            mus = sorted(((s-a)*pow(c*w,-1,q))%q for s in src)
            assert len(J)==208 and len(mus)==2
            source_row = {r for r in source_classes if r%p**2==root}
            target_row = {r for r in target_classes if r%p**2==(-root)%p**2}
            assert {(a+c*(w*mu+q*j))%period for j in J for mu in mus}==source_row
            assert {(X-r)%period for r in source_row}==target_row and not seen&target_row
            seen.update(target_row)
            terms = count(target_row,lo,hi,period)

            for edge,delta in (("low",0),("high",((n-sample_span)//(q*w))*q*w)):
                a_s = a+c*delta
                n_s = sample_span if edge=="low" else n-delta
                b_s = a_s+c*(n_s-1)
                assert lo<=a_s<=b_s<=hi and lo<=X-b_s<=X-a_s<=hi
                bounded_source = addresses(source_row,a_s,b_s,period)
                bounded_target = addresses(target_row,X-b_s,X-a_s,period)
                assert [X-u for u in reversed(bounded_source)]==bounded_target
                for i in (0,-1):
                    original(bounded_source[i],418)
                    original(bounded_target[i],587)
                    assert f["N"]%(E*bounded_source[i]) and f["N"]%(E*bounded_target[i])
                source_product = modular_product(bounded_source,M)
                target_product = modular_product(bounded_target,M)
                assert modular_product((u*v for u,v in zip(reversed(bounded_source),bounded_target)),M)==(source_product*target_product)%M
                for sign, start, factors, expected_product in (
                    (1,a_s,bounded_source,source_product),(-1,X-a_s,bounded_target,target_product),
                ):
                    B,F,G,result = evaluate(start,sign*c,n_s,J,mus,4)
                    assert B*4*len(J)*len(mus)+F==len(factors) and result==expected_product and G==1
                sample_controls.append(dict(h=h,root=root,edge=edge,terms=len(bounded_target),
                                            first_source=bounded_source[0],last_source=bounded_source[-1],
                                            first_target=bounded_target[0],last_target=bounded_target[-1],
                                            target_hex_sha256=digest(format(target_product,"x").encode())))

            block = 64
            B,F,G,result = evaluate(X-a,-c,n,J,mus,block)
            assert B*block*len(J)*len(mus)+F==terms and G==1
            values.append(result)
            all_rows.append(dict(h=h,root=root, terms=terms, blocks=B,
                                 engine_fringe=F,block=block,gcd=G,residue_hex=format(result,"x")))
            print("row",h,root,terms,B,F,G,flush=True)
        assert seen==target_classes

    assert len(all_fringe)==len(set(all_fringe))==1332
    assert sum(r["terms"] for r in all_rows)==2631907041
    assert count(classes(new),L,U,period)==2631908373
    for v in all_fringe:
        original(v,587)
    fringe_product = modular_product(all_fringe,M)
    assert gcd(fringe_product,M)==1
    values.append(fringe_product)
    product = modular_product(values,M)
    assert gcd(product,M)==1
    result = dict(key=[443713,17],state=1,owner=31,phase=587,
                  L=L,U=U,D=D,p=p,lower_prime=l,phase_prime=q,period=period,
                  modulus_bits=M.bit_length(),modulus_hex_sha256=digest(format(M,"x").encode()),
                  partitions=partitions,rows=all_rows,bounded_samples=sample_controls,
                  bounded_sample_pairs=sum(r["terms"] for r in sample_controls),
                  physical_fringe_terms=len(all_fringe),fringe_residue_hex=format(fringe_product,"x"),
                  total=2631908373,gcd=1,residue_hex=format(product,"x"),
                  residue_hex_sha256=digest(format(product,"x").encode()))
    fringe_list = "".join(f"{v}\n" for v in sorted(all_fringe)).encode()
    return result, fringe_list


if __name__ == "__main__":
    assert __debug__ and argv[1:] in ([],["--write-receipt"])
    with TemporaryDirectory() as tmp:
        receipt, fringe = main(Path(tmp))
    for name, data in (("result.json",(dumps(receipt,indent=2,sort_keys=True)+"\n").encode()),
                       ("fringe587.txt",fringe)):
        if argv[1:]:
            (ROOT/name).write_bytes(data)
        else:
            assert (ROOT/name).read_bytes()==data, name
    print("verified",receipt["total"],receipt["gcd"],receipt["residue_hex_sha256"])
