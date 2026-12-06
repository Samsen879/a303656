# Project exact native valuation gates into a signed D=13 rank

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. These necessary projected masks preserve all leaf checks. This proves a finite exclusion on the two declared off-center intervals, not a new seven-row witness or general exclusion. The root replay independently rebuilds all masks at 29 squared and 53 squared and obtains division counts by component `[[12,0,7,0],[11,0,2,0]]`. The companion exact modular counterexample shows why both products alone still cannot determine the marked valuation.

The exact 29 and 53 residue gates cut the previous off-center union from **83 candidate divisions to 32**. The signed ranks fell from $55,28$ to $23,9$. All 32 divisions failed. The verifier rejected a forged certificate that deleted a real positive’s residue class and recomputed every affected rank. It also rejected a missing signed branch. Either signed budget one short stopped the CLI before its first division.

### What a single limb can certify

Write $as=A,\ dt=S,\ v=ad$. At an odd prime $p\nmid26AS$, specifying $v$ and the unit $a$ modulo $p^2$ determines the other three axes. The trace becomes
$
26U=La^2+Ra^{-2},\qquad L=169+(S/v)^2,\qquad R=169v^2+A^2.
$
For a specified set of allowed $U\bmod p^2$, the exact limb mask retains $v$ if some unit $a$ satisfies this equation. This gives a necessary condition before integer division. Tests at the same prime must be combined on the same $U$ before projecting.

For a fixed lift of $v$, varying $a$ by $pk$ sweeps every trace digit if $La^4\ne R\pmod p$. At a critical $a$, the trace is constant across its $a$-lifts, so the verifier checks that value directly. The native 29 row has 50 allowed trace residues modulo 841, but its limb mask consists of **all 29 lifts of 16 classes**. The native 53 row likewise retains all 53 lifts of 36 classes.

This absence of finer limb pruning holds for all four unit marked primes of this stock. Their required trace square has the form $U^2=(S-\epsilon A)^2\bmod p$. Criticality would force
$
169v^2=-\epsilon AS,\qquad a^2=\pm A/13\pmod p.
$
For each of $29,53,1181,5501$, the replay verifies that one of these square conditions is impossible and that both coarse trace roots have allowed lifts. The implementation applies the 29 and 53 masks. It keeps the exact marked tests at the leaf.

### Exact rank on arbitrary unions

On the $X$-limb read $v=X/169$. On the $Y$-limb read $v=AS/Y$. For strides coprime to the masking primes, substituting the stride times the index and applying CRT gives a certified residue set $R\bmod M$. For every index bracket $[l,h]$, its exact rank is the count of $R$-residues in $[l,h]$ minus the count of $q^{-1}R$-residues in $[\lceil l/q\rceil,\lfloor h/q\rfloor]$, where $q$ is the forbidden power of 3. The verifier regenerates these ranks on both limbs of every signed branch of every canonical component. It preserves gaps in the requested union.

### Native controls and replay

- **Positive.** Genuine tag `1694572635` survives and passes the full original gate.
- **Square-level negative.** Tag `358215835` has both original Gaussian outputs, native height, both heads, the exact 53 row, and all 42 inert checks. Its 29 pattern passes modulo 29, but cell 6 has $v_{29}=2$. The limb projection retains it and the full leaf gate rejects it.
- **Same-limb obstruction.** The negative’s local tuple $(a,d,s,t,U)=(639,105,742,133,349)$ and the local lift $(668,424,249,626,523)$ share both limb residues modulo 841 and even share $a\bmod29$. The second passes the exact 29 row. Thus neither limb residue, nor their pair, determines that row’s exact truth. The second tuple is a local lift. A proved constraint on the allocation modulo 841 can narrow the projection before division.


Run `python3 -I -B rank_replay.py` and `python3 -I -B same_limb.py`. The original CLI mutation checks described above are background evidence; the included root verifier independently supplies the exact masks, full 32 failing divisions, and the same-product residue counterexample. Dependencies: #1912, #2339, #2427, #2432, #2437.
