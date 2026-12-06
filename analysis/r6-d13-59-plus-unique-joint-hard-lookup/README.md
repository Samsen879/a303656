# Unique joint hard-marker lookup across all 59 literal D13 plus masks

For each of the 59 actual plus choices d in #2357 let R_d=169d²+(S/d)². Set P=956353 and Q=5301533. All 236 ordered target pairs (±26−R_d mod P, ±26−R_d mod Q), with unrelated signs, are distinct. The individual prime projections have 86 and 110 distinct values, so neither is injective across all 59.

For any fixed actual minus axis a with b=A/a, compute 169a²+b² modulo P and Q once. In this family both base hard rows require the resulting pair to be in the joint lookup, which selects at most one actual plus. No assumption about the minus stock is made. All exact p-square reads, height and other original gates still need separate verification. The family excludes row 73; this is a reusable acceleration for remaining six-row variants, not a witness.

Run `python3 -I -B verify_lookup.py` for an exact independent Python replay. The whole family is rebuilt from its original factors (no hashes used as a substitute for arithmetic). The broader combined lookup was independently found and checked in two implementations. References #2357 and restricted six-mask #2367. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
