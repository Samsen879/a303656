#!/usr/bin/env python3
"""Wave 471: independent A-bridge identities and exact controls. No B search."""
import argparse
import json
from fractions import Fraction as F
from hashlib import sha1, sha256
from math import isqrt
from pathlib import Path, PurePosixPath
import re

K = 3036
C = 9487500
SQUARECLASS_TWISTS = (1,10,11,110)


def D(x):
    return x*x-6160*x+C


def add(left,right):
    """Ordinary group operation on y^2=x(x^2-6160x+C)."""
    if left is None:
        return right
    if right is None:
        return left
    x,y=left
    a,b=right
    if x==a:
        if y==-b:
            return None
        assert y==b
        slope=(3*x*x-12320*x+C)/(2*y)
    else:
        slope=(b-y)/(a-x)
    result_x=slope*slope+6160-x-a
    result=(result_x,slope*(x-result_x)-y)
    assert result[1]**2==result[0]*D(result[0])
    return result


def is_square(x):
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator


def multiply(poly,other):
    result={}
    for (r,h),a in poly.items():
        for (s,j),b in other.items():
            i=(r+s,h+j)
            result[i]=result.get(i,0)+a*b
    return {i:x for i,x in result.items() if x}


def combine(*terms):
    result={}
    for weight,poly in terms:
        for i,x in poly.items():
            result[i]=result.get(i,0)+weight*x
    return {i:x for i,x in result.items() if x}


def polynomial_control():
    """Certify three polynomial residuals with an explicit common multiplier."""
    one={(0,0):1}
    r={(1,0):1}
    h={(0,1):1}
    X=multiply(r,r)
    dx=combine((1,X),(-K,one))
    e=combine((1,multiply(h,h)),(-1,one))
    W=combine((1,r),(1,multiply(h,dx)))
    M=combine((1,h),(1,multiply(r,e)))
    R=combine((1,one),(-44,e))
    curve=combine((1,multiply(X,X)),(-6160,X),(C,one))
    secant=combine((1,multiply(dx,e)),(2,multiply(r,h)),(89,one))
    assert combine((1,multiply(W,W)),(-1,curve))==multiply(dx,secant)
    assert combine((1,multiply(M,M)),(-1,multiply(R,R)),(-1100,multiply(e,e)))==multiply(e,secant)
    for eps in (1,-1):
        a=combine((1,X),(-3080,one),(-eps,W))
        b=combine((1,h),(eps,one))
        left=combine((1,multiply(a,multiply(b,b))),(-eps,M),(-1,R))
        assert left==combine((-eps,multiply(b,secant)))
    print("Three coefficientwise polynomial identities checked for both signs")


def descended(point):
    x,y=point
    assert y*y==x*D(x) and x and D(x) and D(x)!=x
    return (x*x-C-89*y)/(D(x)-x),20*y/D(x)


def traces(R,S,c):
    # Format each value as a pair of coefficients in the basis 1,s.
    ap=(-178-2*c+2*R,40+2*S)
    am=(-178-2*c-2*R,40-2*S)
    bp=(2+178*c+2*R,-40*c+2*S)
    bm=(2+178*c-2*R,-40*c-2*S)
    return ap,am,bp,bm


def signs_control(point):
    x,y=point
    R,S=descended(point)
    c=-R*S/20
    assert c and (R*R-11*S*S,2*R*S)==(c*c+178*c+1,-40*c)
    new=(C/x,-C*y/(x*x))
    assert add(point,(F(0),F(0)))==new and D(new[0])==C*D(x)/(x*x)
    R1,S1=descended(new)
    assert (R1,S1)==(-R,-S) and -R1*S1/20==c
    old=traces(R,S,c)
    assert traces(R1,S1,c)==(old[1],old[0],old[3],old[2])
    # Flipping just one coefficient would change c and lose the real norm equation.
    minus_c=-R*(-S)/20
    assert minus_c==-c and R*R-11*S*S!=minus_c**2+178*minus_c+1
    assert is_square(x/F(759)) and is_square(new[0]/F(5))
    return c


def original_curve_control():
    natural=(F(3125),F(3125))
    source=add(natural,natural)
    if (source[0]**2-C)/(2*source[1])<0:
        source=(source[0],-source[1])
    assert source==(F(7921,4),F(-391689,8))
    sx,sy=source
    z=sy/(2*sx)
    r=(sx**2-C)/(2*sy)
    X=r*r
    assert r==F(89057759,1566756) and z==F(-4401,356)
    assert X*z*z==z**4+3080*z*z-275 and not any(is_square(r/d) for d in SQUARECLASS_TWISTS)
    for eps in (1,-1):
        W=eps*(X-3080-2*z*z)
        assert W*W==D(X)
        h=(W-r)/(X-K)
        e=h*h-1
        M=h+r*e
        L=eps*M
        assert e and L>0 and h+eps
        u=z*(h+eps)
        v=-5*e/u
        assert (u*u-11*v*v,2*u*v)==(1-44*e,-10*e)
        assert u*u+11*v*v==L and L+1-44*e==2*u*u
        assert not is_square(L)
        actual=add((X,r*W),(F(K),F(K)))
        assert actual==(K*h*h,-K*h*M)
        c=signs_control(actual)
        # The half-sum product test passes, but the separate L-square cannot be dropped.
        assert is_square(2*(L+1-44*e)) and not is_square(2*(L+1-44*e)/L)
        print(f"Native 2P control: eps={eps}, L={L}, c={c}; both separate lift gates fail")
    print(f"Common quotient data: r={r}, z={z}; torsion translation preserves c and swaps trace signs")


def exceptional_controls():
    # In the original norm equation, c=0 has only R=+/-1, S=0.
    # S^2=400 gives c=-4401/178 from the real and imaginary coefficients.
    c=F(-4401,178)
    R=-c
    S=20
    assert 2*R*S==-40*c and R*R-11*S*S==c*c+178*c+1
    assert c.denominator==2*89 and c.numerator%89
    assert all(a%89 for a in (10,11,-11,176**2+11*40**2,180**2+11*40**2))
    # For q=0 the mixed equation would require a rational root of
    # z^4+3080 z^2-275; its quadratic discriminant in z^2 is C.
    assert 3080**2+1100==C and not is_square(F(C)) and not is_square(F(K))
    # When e=0 and r=d*q^2>0, the secant forces r=89/2.
    # This r/d has odd valuation at 89 for every permitted d.
    assert all((F(89,2*d)).numerator==89 and (2*d)%89 for d in SQUARECLASS_TWISTS)
    print("Exceptional c=-4401/178 passes the descended norm but is an odd unramified 89-pole")



PRIMARY = (3289, 3292, 3297, 3302, 3305, 3310, 3315, 3321, 3326, 3330)
UPSTREAM = (3208, 3250, 3253, 3258, 3262, 3272, 3279, 3284)
REQUIRED_EDGES = {
    ("pr3315", "pr3305", "rank_premise"),
    ("pr3315", "pr3310", "rank_premise"),
    ("pr3321", "pr3315", "global_rational_premise"),
    ("pr3321", "pr3258", "algebraic_input"),
    ("pr3330", "pr3321", "algebraic_input"),
    ("pr3330", "pr3326", "local_intersection"),
    ("frontier3330", "original_integer", "scope_boundary"),
}


def verify_pin(data, pin):
    assert len(data) == pin["bytes"], pin["path"]
    header = f"blob {len(data)}".encode() + bytes([0])
    assert sha1(header + data).hexdigest() == pin["git_blob"], pin["path"]
    assert sha256(data).hexdigest() == pin["sha256"], pin["path"]


def check_graph(graph, source_root):
    assert graph["wave"] == 471
    assert graph["frozen_main"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d"
    nodes = {node["id"]: node for node in graph["nodes"]}
    assert len(nodes) == len(graph["nodes"]) == 22
    primaries = {node["pr"] for node in nodes.values() if node["kind"] == "frontier_step"}
    upstreams = {node["pr"] for node in nodes.values() if node["kind"] == "upstream_scope"}
    assert primaries == set(PRIMARY) and upstreams == set(UPSTREAM)
    edges = {(e["from"], e["to"], e["kind"]) for e in graph["edges"]}
    assert len(edges) == len(graph["edges"]) == 39
    assert REQUIRED_EDGES <= edges
    assert {(source, kind) for source, target, kind in edges if target == "original_integer"} == {
        ("frontier3330", "scope_boundary")
    }
    links = {node: [] for node in nodes}
    for source, target, _ in edges:
        assert source in nodes and target in nodes
        links[source].append(target)
    active = set()
    visited = set()

    def visit(node):
        assert node not in active, node
        if node in visited:
            return
        active.add(node)
        for antecedent in links[node]:
            visit(antecedent)
        active.remove(node)
        visited.add(node)

    for node in nodes:
        visit(node)
    seen = set()
    filenames = {f"pr{pr}": set() for pr in (*PRIMARY, *UPSTREAM)}
    for pin in graph["source_pins"]:
        node = pin["node"]
        path = PurePosixPath(pin["path"])
        assert not path.is_absolute() and ".." not in path.parts and path.parts[0] == "analysis"
        assert pin["commit"] == nodes[node]["commit"] and re.fullmatch("[0-9a-f]{40}", pin["commit"])
        assert re.fullmatch("[0-9a-f]{40}", pin["git_blob"]) and re.fullmatch("[0-9a-f]{64}", pin["sha256"])
        assert pin["bytes"] > 0 and (node, path) not in seen
        seen.add((node, path))
        filenames[node].add(path.name)
        if nodes[node]["kind"] == "frontier_step" and path.name == "SHA256SUMS.txt":
            assert pin["git_blob"] == nodes[node]["manifest_git_blob"]
        if source_root is not None:
            verify_pin((source_root / pin["commit"] / path).read_bytes(), pin)
    assert len(seen) == 56
    for pr in PRIMARY:
        assert filenames[f"pr{pr}"] == {"PROOF.md", "verify.py", "ROOT_REPLAY.txt", "SHA256SUMS.txt"}, pr
    for pr in UPSTREAM:
        proof = "REPLAY.md" if pr == 3208 else "PROOF.md"
        assert filenames[f"pr{pr}"] == {proof, "SHA256SUMS.txt"}, pr
    print(f"Graph: {len(nodes)} nodes, {len(edges)} typed edges, {len(seen)} source pins")
    if source_root is not None:
        print(f"Source bytes verified: {len(seen)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, help="check downloaded files at ROOT/<commit>/<path>")
    args = parser.parse_args()
    graph_path = Path(__file__).with_name("A303656_Wave471_graph.json")
    check_graph(json.loads(graph_path.read_text(encoding="utf-8")), args.source_root)
    polynomial_control()
    original_curve_control()
    exceptional_controls()


if __name__ == "__main__":
    main()
