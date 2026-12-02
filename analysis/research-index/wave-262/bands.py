"""Verify the pooled suffix bound with an independent adjacent-block algorithm."""
from ast import parse
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Fraction
PAYMENTS = (755763977, 450267178, 1334117364)
PARAMETERS = ((68, 21*2**62, 45000, 49000), (69, 19*2**63, 80000, 74000),
              (67, 19*2**61, 38000, 35000))


def pool(caps, width):
    blocks = []
    for i, span in enumerate(width):
        blocks.append((i, i, caps[i]-caps[i+1], span))
        while len(blocks) >= 2:
            x, y = blocks[-2:]
            if x[2]*y[3] > y[2]*x[3]:
                break
            blocks[-2:] = [(x[0], y[1], x[2]+y[2], x[3]+y[3])]
    return blocks


def install_receipt():
    source = parse((HERE/"C2-directed-repair.py").read_text())
    source.body = source.body[:-3]
    namespace = {}
    exec(compile(source, "C2-directed-repair.py", "exec"), namespace)
    func = next(node for node in source.body if getattr(node, "name", "") == "signed")
    i = next(i for i, node in enumerate(func.body)
             if getattr(node, "targets", None) and getattr(node.targets[0], "id", "") == "P")
    func.body[i:] = parse("return R, d").body
    exec(compile(source, "C2-directed-repair.py", "exec"), namespace)
    return namespace


def main():
    env = install_receipt()
    original_root = env["root"]
    for params, payment in zip(PARAMETERS, PAYMENTS):
        all_bands = env["signed"]

        def signed(*args):
            caps, width = all_bands(*args)
            assert caps[-1] == 0 and len(caps) == len(width)+1
            assert all(x > 0 for x in width)
            assert all(x >= y for x, y in zip(caps, caps[1:]))
            blocks = pool(caps, width)
            signed_sum = F()
            for i, j, difference, span in blocks:
                assert difference == caps[i]-caps[j+1] and span == sum(width[i:j+1])
                # For each block the pooled slope delivers an optimal feasible
                # distribution of the total available energy inside that block.
                left = span
                for k in range(i, j+1):
                    assert difference*left/span <= caps[k]-caps[j+1]
                    left -= width[k]
                signed_sum += 2*original_root(difference*span)
            print("s", params[0], "bands", len(width), "pools", len(blocks),
                  "signed ticks", env["up"](signed_sum*10**18*(1+F(1,10**18))))
            return signed_sum

        env["signed"] = signed
        assert env["gate"](*params) == payment
        env["signed"] = all_bands


if __name__ == "__main__":
    main()
