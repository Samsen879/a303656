# A native depth-32 address excludes its first 36 eligible norms

Set h=32, M=9·2^h, and a=16393864666. This is a genuine depth address (a=10 mod 16 and a is a unit mod 3). Every one of a+jM, 0≤j<36, has an explicitly checked valuation-one inert prime factor and therefore is not even an imprimitive sum of two squares. At j=36 the value is exactly 1407963268570=186381²+1171847², with coprime coordinates. Thus this is the exact minimum at this single address. This replay does not establish the overall maximum at h=32.

The actual adjacent labels come from (c,d)=(108254,202023) and (c+1,d+1), with upper minus lower D satisfying −D=a mod M. For this same label pair and the same dyadic residue, the replay constructs both an exact common target at the original ordinary height and a target where the upper-label residual has valuation one at 7. The positive target is placed on the actual line u x+v y=(D+V)/2, with V=u²+v². Choosing the first parameter at or above the square-root threshold produces it without factoring giant residuals. The negative control does not rule out other labels for that target.

Run `python3 verify.py` without optimization. Everything is exact integer arithmetic; no large scanner, asymptotic estimate, or precomputed full target is needed.
