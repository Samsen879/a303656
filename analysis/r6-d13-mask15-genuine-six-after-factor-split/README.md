# Literal six-row witness at compensated plus mask 15

**Mask 15 has a genuine six-row integer, tag `649240347`.** It passes exactly \(1181,29,5501,53,956353,5301533\), with both original Gaussian norm identities, both heads, ordinary height, and all 42 inert tests verified. All seven valuations at 73 are zero.

The new inventory splits two previously held composite factors. It moves \(16437736153\) from \(b_0\) to \(a\) and \(42145615009\) from \(a_0\) to \(b\), keeping both complementary factors on their original axes. Both parent blocks are thus split in the final integer. A separate 2,739-bit factor goes from \(a_0\) to \(b\) to bring the products into the height range. This allocation lies outside the previous whole-block \(2^{52}\) family.

| Check | Exact result |
|---|---:|
| \(v_3(d)\) | 22027 |
| \((v_2(a),v_3(a),v_{13}(a),v_{19}(a))\) | \((3,0,1,2)\) |
| Bit lengths of reduced exchange \(u,v\) | \(4579,4577\) |
| Original orientation | \(d\equiv2,\ a/13\equiv3\pmod{13}\) |
| Both heads | \((U\bmod64,U\bmod3)=(27,2)\) |
| \(\left\lfloor10^{18}(25+U^2)/(25+B^2)\right\rfloor\) | 1807304190649778139 |
| \(U\bmod p^2\), in frozen order | \(2209,\ 1283746,\ 463,\ 2607473,\ 1750,\ 778862490376,\ 20159561672004\) |

The search joined eight groups of 19 factor switches through additive residue projections. The orientation was part of the join. The final acceptance test used the same exact products in \(L v\le a_0u\le H v\) and \(a=a_0u/v\), then reconstructed the Gaussian coordinates and read all 49 valuations directly. The replay below rebuilds the witness without the search tables.


Run `python3 -I -B verify.py` for literal stock, factor inventory, both original Gaussian norms and all actual valuation cells. The 168-factor inventory is reconstructed by the same compact provenance as #2339; root verified its full integer equality with the original pinned P6 inventory. Root separately ran both original and compact stand-alone paths. As 73 is impossible for all minus axes on this plus word, this is not a seven-row candidate at fixed mask 15. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; related #2357, #2367 and #2369.
