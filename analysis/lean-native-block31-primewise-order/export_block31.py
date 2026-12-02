"""Regenerate the single pinned block-31 certificate with bounded modular arithmetic."""
from argparse import ArgumentParser
import ast
from hashlib import sha256
from io import BytesIO
import json
from math import gcd
from pathlib import Path
import re
from zipfile import ZipFile


PINS = json.loads(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def pinned(data, expected, label):
    require(digest(data) == expected, f"{label}: SHA-256 mismatch")
    return data


def select_unique(rows, predicate, label):
    found = [row for row in rows if predicate(row)]
    require(len(found) == 1, f"{label}: missing or ambiguous")
    return found[0]


def read_block(path):
    raw = pinned(path.read_bytes(), PINS["raw_sha256"], path.name)
    with ZipFile(BytesIO(raw)) as z:
        data = {}
        for member, checksum in PINS["members"].items():
            require(z.namelist().count(member) == 1, f"{member}: missing or ambiguous")
            data[member] = pinned(z.read(member), checksum, member)
    rank = json.loads(data["rank.json"])
    plan = json.loads(data["evidence/main_plan.json"])
    stocks = json.loads(data["evidence/main/stocks.json"])
    index = PINS["block"]
    rows = [select_unique(rank["windows"], lambda row: row["key"] == key, f"rank key {key}")
            for key in ([1, 1], [1, 17])]
    require(rank["phase"] == plan["phase"] == PINS["phase"]
            and plan["rank_sha256"] == digest(data["rank.json"])
            and plan["whole_windows"] == [rows[0]], "original low-s rank and plan disagree")
    require(all(row["cover"]["blocks"] == [index] for row in rows),
            "original low-s covers do not identify block 31")
    _, order, bits, modulus_hash = select_unique(plan["stock_blocks"], lambda row: row[0] == index,
                                                 "stock plan")
    _, modulus_hex = select_unique(stocks, lambda row: row[0] == index, "stock integer")
    require(re.fullmatch(r"[1-9a-f][0-9a-f]*", modulus_hex), "noncanonical block integer")
    require(digest(modulus_hex.encode()) == modulus_hash == PINS["modulus_hex_sha256"],
            "block integer does not match both pins")
    modulus = int(modulus_hex, 16)
    require(modulus.bit_length() == bits == PINS["modulus_bits"]
            and order == PINS["exponent"]
            and all(row["cover"]["modulus_bits"] == bits for row in rows),
            "wrong block length or exponent")
    return modulus, order, data["PUBLIC_INPUTS.txt"]


def read_base(path, public_inputs):
    checksum = PINS["order_source_sha256"]
    declared = [line.split() for line in public_inputs.decode().splitlines()
                if line and not line.startswith("#")]
    require([str(PINS["order_source_pr"]), "verify_j11_budget.py", checksum] in declared,
            "order helper is not pinned in PUBLIC_INPUTS.txt")
    data = pinned(path.read_bytes(), checksum, path.name)
    fn = select_unique(ast.parse(data).body,
                       lambda node: isinstance(node, ast.FunctionDef) and node.name == "support_data",
                       "support_data")
    arguments = {tuple(ast.unparse(arg) for arg in node.args) for node in ast.walk(fn)
                 if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                 and node.func.id == "pow"}
    require(arguments == {("3", "n", "M"), ("3", "n // p", "M")},
            "wrong declared base or reduction exponents")
    return int(next(iter(arguments))[0])


def factor_exponent(n):
    factors, q = [], 2
    while q*q <= n:
        while n % q == 0:
            factors.append(q)
            n //= q
        q += 1
    if n > 1:
        factors.append(n)
    return factors


def power_row(a, exponent, m):
    bits = [int(b) for b in format(exponent, "b")]
    value = 1 % m
    for bit in bits:
        value = value * value % m
        if bit:
            value = value * a % m
    require(value == pow(a, exponent, m), f"modular cross-check failed at exponent {exponent}")
    return bits, value


def lean_row(row):
    bits, residue = row
    bit_list = ", ".join("true" if b else "false" for b in bits)
    return f"⟨[{bit_list}], 0x{residue:x}⟩"


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("raw_archive", type=Path)
    p.add_argument("order_helper", type=Path)
    args = p.parse_args()
    m, k, public_inputs = read_block(args.raw_archive)
    a = read_base(args.order_helper, public_inputs)
    factors = factor_exponent(k)
    require(a == PINS["base"] and factors == PINS["order_factors"], "wrong base or factorization")
    full = power_row(a, k, m)
    require(full[1] == 1, "full power is not a unit residue")
    rows = [(q, power_row(a, k//q, m)) for q in sorted(set(factors))]
    for q, (_, residue) in rows:
        require(gcd((residue + m-1) % m, m) == gcd(residue-1, m) == 1,
                f"reduction gcd failed at q={q}")
        require(digest(format(residue, "x").encode()) == PINS["reduced_hex_sha256"][str(q)],
                f"known residue digest disagrees at q={q}")
    print("-- Generated from the two pinned sources by export_block31.py.")
    print("import BinaryCertificate\n\nnamespace NativeBlock31\n\nopen PrimewiseOrder\n")
    print(f"def modulus : Nat := 0x{m:x}")
    print(f"def base : Nat := {a}")
    print(f"def order : Nat := {k}")
    print(f"def factors : List Nat := {factors}")
    print(f"def full : PowerRow := {lean_row(full)}")
    for q, row in rows:
        print(f"def reduction{q} : PowerRow := {lean_row(row)}")
    print("\nend NativeBlock31")


if __name__ == "__main__":
    main()
