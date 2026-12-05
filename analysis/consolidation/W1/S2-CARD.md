=== DECISION CARD ===

Session and packets covered: W1-S2, Protocol P, closed at R7. R1–R4 covered ordinary packets 08–11 (25 + 25 + 25 + 1 = 76 PRs). R5–R6 covered `xsup01` and `xsup02` (25 + 21 = 46 ordered pairs).

Decisions (count by field): 144 field settings across 122 decision records. `route` 15, `polarity` 47 (30 NEGATIVE, 12 NEUTRAL, 5 POSITIVE), `claim_type` 14 (8 FINITE, 4 PROVED, 2 CONDITIONAL), `conditions` 2, `status` 21 (18 SUPERSEDED, 3 SUPPORTING), `superseded_by` 19 (18 populated, 1 cleared at #3523), `depends_on_prs` 26.  
Pair verdicts: **5 full scoped claim replacements, 26 dependency-only, 15 neither**. `xsup01` contributed 3 / 11 / 11 and `xsup02` contributed 2 / 15 / 4, respectively.  
Full scoped replacements in the pair packets, **newer → older**: `xsup01` **#166→#158, #1987→#1984, #1989→#1985**. `xsup02` **#3285→#3268, #3599→#3560**.  
Ordinary-packet SUPERSEDED decisions, also **newer → older**: 08 — #1888→#1886, #1985→#1981, #2058→#2003, #2158→#2152. 09 — #2266→#2258, #2342→#2336, #2475→#2472, #2765→#2763. 10 — #3285→#3255, #3268→#3264, #3285→#3275, #3285→#3280, #3457→#3402. Packet 11 had none.

UNSETTLED items (PR numbers): **2 PRs, 0 pairs**. **#1902** — polarity recorded as NEUTRAL. The selected-block rank bound excludes square products, but its effect on finding another H91 representation remains undecided. **#2028** — claim recorded as CONDITIONAL. Its panel bound assumes #2022’s quadratic spacing cutoff. Whether that assumption can be discharged remains unsettled.

Systematic issues for root (at most 3 lines):  
1. Compare the full quantified claim before marking SUPERSEDED. An earlier onset, tighter bound, or formal proof of one component can leave an older result in force.  
2. Preserve historical proof and certificate dependencies through replacement chains. #3563 uses #3560’s low-exponent classification even though #3599 later proves that classification independently.  
3. Distinguish the object of an audit from a theorem premise. #3732 audits #50’s P1 wording and finds the ordinary single-class converse unjustified. The forward implication, two-class sufficient condition and separate R(146) certificates retain their stated scopes.

=== END CARD ===
