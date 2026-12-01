"""Reproduce the source mismatch and cross-check the deciding high term."""
from ast import Assert, parse
from decimal import Decimal, localcontext
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_SHA = "8f4991b269693617158c03f274b0304ce4f671c7dd4344548bf54a22609e10af"
RECEIPTS = [
    (68, 21*2**62, 45000, 49000, 755763977),
    (69, 19*2**63, 80000, 74000, 450267178),
    (67, 19*2**61, 38000, 35000, 1334117364),
]


def replay_all():
    data = (HERE/"C2-source.md").read_bytes()
    assert sha256(data).hexdigest() == SOURCE_SHA
    program, = data.decode().split("```python\n")[1].split("```")[:1]
    assert program == (HERE/"C2-replay.py").read_text()
    ast = parse(program)
    assert all(isinstance(node, Assert) for node in ast.body[-3:])
    ast.body = ast.body[:-3]
    env = {}
    exec(compile(ast, "C2-replay.py", "exec"), env)
    for s, z, j3, j5, stated in RECEIPTS:
        actual = env["gate"](s, z, j3, j5)
        print("onset", s, "printed payment", actual, "stated payment", stated,
              "difference", actual-stated)
        if s == 68:
            assert actual == 1355684366 and actual > stated


def high_decimal(s, z, j3, j5):
    # An independent high-precision cross-check uses the closed Mellin formula
    # and directly integrates the low Taylor terms by their elementary moments.
    with localcontext() as ctx:
        ctx.prec = 85
        q = Decimal
        pi = q("3.141592653589793238462643383279502884197169399375105820974944592307816406286")
        a, b = q(297)/250, q(86)/125
        z = q(z)
        lz = z.ln()
        C = q("0.693147")*2**s
        c = q(".99")*C
        lc = c.ln()
        smooth = q("1.782")*(2*lc+1/(4*lc))
        retained = q("1.78")*(lz-1/(2*lz))*(1-3/z.sqrt())
        eh = (q(50)/9*(q(5)/37*smooth-q(2)/15*retained)/c
              +q(125)/444*smooth/c**2)
        fixed = (q(3)/z+168/z**(q(7)/8)+(6016+10*lz)/z
                 +(12/z**(q(3)/4)+(3+37/lz)/z)/z)
        bh = fixed
        pack = q(0)
        for A, gamma, j in ((q(".334"),q(28)/9,j3),(q(".49"),q(16)/7,j5)):
            H = q(j)**2
            pack += A*H**2
            D = A/(q(".9999")*z)
            d = D*H**2
            k = q(3)/2
            A1 = k*(a*k*H.ln()+b-a*gamma.ln()-a)
            B1 = a*k*k
            # Summation far past the submitted even truncation checks the scale
            # without importing that implementation or its log/root functions.
            low = gamma/H**k*sum((-1)**(n-1)*d**n/n*
                     (A1/(2*n-k)-B1/(2*n-k)**2) for n in range(1, 65))
            mellin = gamma*pi*q(2).sqrt()*D**(q(3)/4)*(
                3*a*(-D.ln())/4+b-a*gamma.ln()-3*a*pi/4)
            bh += q(15)/37*z/(z-1)*q("1.0001")/lz*(mellin-low)
        infl = pack/((z-1)*lz)
        cs_unrounded = (q(".602")*lz/(1-2*infl)).sqrt()
        cs = (cs_unrounded*10**6).to_integral_value(rounding="ROUND_CEILING")/10**6
        A0 = 1/(1-q(291803558458345998)/10**24)
        V = q("6.85")*(cs/(q(8)/225*A0))**2
        high = (bh.sqrt()+eh.sqrt())**2+26*(1+2*lc)/c
        ticks = (1+q(1)/10**18)*V*high*10**18
        print("high comparison", s, "B_H", f"{bh:.12E}", "E_H", f"{eh:.12E}",
              "weight", f"{V:.8f}", "ticks", f"{ticks:.6f}")
        if s == 68:
            assert ticks > 595_458_906
            assert ticks < 595_458_907


if __name__ == "__main__":
    for row in RECEIPTS:
        high_decimal(*row[:4])
    replay_all()
