"""Independent #2875 archived-boundary replay. No native enumeration."""
from contextlib import ExitStack
from hashlib import file_digest, sha256
from json import loads
from pathlib import Path
from sys import argv
from zipfile import ZipFile

src, archives = map(Path, argv[1:])
pins = Path(__file__).with_name("source-pins.txt")
for line in pins.read_text().splitlines():
    pr, commit, git_path, blob, digest = line.split()
    if pr == '2875':
        payload = (src / Path(*Path(git_path).parts[2:])).read_bytes()
        assert sha256(payload).hexdigest() == digest

raw_cert = (src/"range_certificate.json").read_bytes()
cert = loads(raw_cert)
idx = loads((src/"seam_index.json").read_bytes())
omit = loads((src/"evidence/omission.json").read_bytes())
expected = idx["sources"]
assert sha256(raw_cert).hexdigest() == expected["current"]["certificate_sha256"]
assert idx["key"] == cert["key"] == [1,17]
assert idx["range"] == [0,5360] and cert["sealed_ranges"] == [[0,5360]]
assert cert["route"]["exponent_stride"] == idx["exponent_stride"]
assert cert["covered_product_gcd"] == "1" and cert["whole_gcd"] is None
assert not cert["whole_excluded"] and cert["whole_missing_ranges"] == [[5360,16001]]
assert not omit["whole_excluded"] and omit["whole_gcd"] is None
assert omit["omitted_control_clip"] == 4800
assert omit["whole_missing_ranges"] == [[4800,4801],[5360,16001]]
assert omit["verified_clips"] == 5359
roles = dict(prior="first",second="second",third="third",fourth="fourth",current="fifth")
prefix = "D13_fixed_U_qp3_j10_s1_sign17_"
with ExitStack() as stack:
    packs = {}
    for role,name in roles.items():
        packet = archives / (prefix+name+"_raw.zip")
        with packet.open("rb") as f:
            want = expected[role].get("archive_sha256",
                       "e697665f32bc81d7a4db773e9552aac9dc22d658085c62dae411f926f180cb30")
            assert file_digest(f, "sha256").hexdigest() == want
        arc = stack.enter_context(ZipFile(packet))
        assert sha256(arc.read("range_certificate.json")).hexdigest() == expected[role]["certificate_sha256"]
        packs[role] = arc

    route = loads(packs["current"].read("evidence/signed_route.json"))
    assert route["stock31_sha256"] == idx["stock31_sha256"]
    previous, start, terminals, count = None, 0, 0, 0
    for row in idx["segments"]:
        lo,hi = row["range"]
        assert lo==start and lo<hi
        for label,k in (("first",lo),("last",hi-1)):
            pin = row[label]
            raw = packs[row["archive"]].read(pin["member"])
            assert sha256(raw).hexdigest() == pin["receipt_file_sha256"]
            receipt = loads(raw)["receipt"]
            assert receipt["clip"]==pin["clip"]==k
            assert receipt["key"]==idx["key"] and receipt["plan_sha256"]==row["plan_sha256"]
            assert all(receipt[key]==pin[key] for key in ("index","u","e"))
            assert pin["e"][1]-pin["e"][0] == (pin["index"][1]-pin["index"][0])*idx["exponent_stride"]
            count += 1
        if previous is not None:
            assert row["first"]["index"][0] == previous["index"][1]+1
            assert row["first"]["e"][0] == previous["e"][1]+idx["exponent_stride"]
        previous, start = row["last"],hi
        terminals += row["terminal"]
    assert count==16 and start==5360 and terminals==cert["verified_terminal"]==937281189
    assert idx["segments"][-1]["terminal"] == cert["stage"]["verified_terminal"] == 97927673
    assert (cert["verified_terminal"]-omit["verified_terminal"]) == 175386
print("PASS 5 external archive pins, 16 boundary receipts, 7 exact seams, terminal 937281189")
print("PASS [0,5360), omit-4800 gap, covered gcd recorded 1, whole gcd null, no native rerun")
