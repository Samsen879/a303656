"""Optional regeneration of the native label export from the pinned draft."""
from hashlib import sha256
from pathlib import Path
import sys

HEAD = "a962fdba303747689836ced0a79daef45cc52710"
DIGESTS = {
    "clock_width.py": "dca16b90ada7a317fcd235de0d53020d29e07776274931994bfab5901cb00591",
    "native_727.py": "80dc43ae058ebdc9ff2590f793de3a823260a8baeee57a376c83fd1b2ad0e610",
    "seven_prime.py": "ecf31b97c36b1a1a916d25c20b3ba6a0ee57d3eebfc25f1342c5f2fa68cc844a",
    "verify.py": "f12fb29a963aef42f8effaaaaafff9d4ad826a421be8d48b746c4cb33eae2b18",
}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B export_from_upstream.py PINNED_SOURCE_DIRECTORY")
    directory = Path(sys.argv[1]).resolve()
    for name, expected in DIGESTS.items():
        if sha256((directory / name).read_bytes()).hexdigest() != expected:
            raise SystemExit(f"upstream hash mismatch: {name}")

    sys.dont_write_bytecode = True
    sys.path.insert(0, str(directory))
    from clock_width import Gate, exact_exclusion, strip_private_digits
    from native_727 import project_clock
    from seven_prime import derive_clock

    print("head", HEAD)
    print("cell 1584 0 31")
    print("rows 7 1")
    primes = (223, 727)
    gates = []
    for prime in primes:
        clock = derive_clock(prime)
        print("original", prime, clock.period, clock.a, *clock.labels)
        _, by_phase = project_clock(clock, 1584)
        row = by_phase(31 % clock.period)
        gate = Gate(row.modulus, row.slope, row.labels)
        gates.append(gate)
        print("projected", prime, gate.modulus, gate.slope,
              *(f"{r}:{w}" for r, w in gate.labels))

    for prime, gate in zip(primes, strip_private_digits(gates)):
        print("reduced", prime, gate.modulus, gate.slope,
              *(f"{r}:{w}" for r, w in gate.labels))

    values = [1 - exact_exclusion(gates, u) for u in (7, 1)]
    print("survivors", *values, sum(values) / 2, file=sys.stderr)


if __name__ == "__main__":
    main()
