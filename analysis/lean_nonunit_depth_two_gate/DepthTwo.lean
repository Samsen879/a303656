import ReceiverTable

namespace DepthTwo

open ReceiverTable

def normalized (p g h N0 c₁ c₂ : Int) : Receiver :=
  ⟨g*N0, h*(p*p), c₁, c₂⟩

def reduced (g N0 c₁ c₂ : Int) : Receiver :=
  ⟨g*N0, 0, c₁, c₂⟩

/-- Cancel the exact common p² before reducing the quotient. -/
theorem exact_quotient {p e w N N0 k : Int} (hp : p ≠ 0)
    (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) :
    k*w = N0 := by
  apply Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero hp hp)
  calc
    (p*p)*(k*w) = ((p*p)*w)*k := by ac_rfl
    _ = N := by rw [← he, ← hq]
    _ = (p*p)*N0 := hN

/-- The normalized denominator w can be used at any modulus where it has an inverse. -/
theorem trace_normalized {m p e w g h N N0 k i c₁ c₂ : Int} (hp : p ≠ 0)
    (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) (hi : Inverse m w i) :
    Congruent m (g*k-h*e) (tableTrace (normalized p g h N0 c₁ c₂) w i) := by
  have hw : N0 = w*k := by rw [Int.mul_comm w k, exact_quotient hp he hN hq]
  have hk : k % m = (N0*i) % m := (quotient_congr hw hi).symm
  unfold Congruent tableTrace normalized
  rw [he, Int.mul_assoc h (p*p) w, Int.mul_assoc g N0 i]
  rw [Int.sub_emod (g*k), Int.sub_emod (g*(N0*i)),
    Int.mul_emod g k, Int.mul_emod g (N0*i), hk]

/-- At modulus p the linear term vanishes; the trace need not be divisible by p. -/
theorem trace_mod_p {p e w g h N N0 k i : Int} (hp : p ≠ 0)
    (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) (hi : Inverse p w i) :
    Congruent p (g*k-h*e) (g*N0*i) := by
  refine (trace_normalized (c₁ := 0) (c₂ := 0) hp he hN hq hi).trans ?_
  change (g*N0*i - (h*(p*p))*w) % p = (g*N0*i) % p
  rw [show (h*(p*p))*w = p*(h*p*w) by ac_rfl, Int.sub_mul_emod_self_left]

private theorem radicand_congr {m c s t : Int} (ht : Congruent m s t) :
    Congruent m (radicand c s) (radicand c t) := by
  unfold Congruent radicand at *
  rw [Int.sub_emod c (s*s), Int.sub_emod c (t*t), Int.mul_emod s s, Int.mul_emod t t, ht]

/-- Use the original, undivided radicands, at both endpoints. -/
theorem radicand_mod_p {p e w g h N N0 k i : Int} (hp : p ≠ 0)
    (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) (hi : Inverse p w i)
    (c : Int) :
    Congruent p (radicand c (g*k-h*e)) (radicand c (g*N0*i)) :=
  radicand_congr (trace_mod_p hp he hN hq hi)

private theorem squares_congr {m x y : Int} (h : Congruent m x y) :
    SquareMod m x ↔ SquareMod m y :=
  ⟨fun ⟨z,hz⟩ => ⟨z,hz.trans h⟩, fun ⟨z,hz⟩ => ⟨z,hz.trans h.symm⟩⟩

/-- The full cleared formulas work at any modulus where the normalized w is a unit. -/
theorem unit_cleared_iff_actual {m p e w g h N N0 k i c₁ c₂ : Int} (hp : p ≠ 0)
    (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) (hi : Inverse m w i) :
    clearedGate m (normalized p g h N0 c₁ c₂) w ↔
      SquareMod m (radicand c₁ (g*k-h*e)) ∧ SquareMod m (radicand c₂ (g*k-h*e)) := by
  refine (cleared_iff_direct hi).trans ?_
  have ht := trace_normalized (g := g) (h := h) (c₁ := c₁) (c₂ := c₂) hp he hN hq hi
  exact and_congr (squares_congr (radicand_congr ht).symm)
    (squares_congr (radicand_congr ht).symm)

/-- The simplified clearing multiplies each table residue by the normalized unit square. -/
theorem reduced_cleared_residue {p w g N0 i c : Int} (hi : Inverse p w i) :
    Congruent p (c*(w*w)-(g*N0)*(g*N0)) ((w*w)*radicand c (g*N0*i)) := by
  simpa [clearedRadicand, clearedTrace, tableTrace, reduced] using
    (cleared_radicand_congr (c := c) (r := reduced g N0 0 0) hi)

/-- The explicit inverse-free test after reducing the normalized trace modulo p. -/
theorem reduced_cleared_iff_table {p w g N0 i c₁ c₂ : Int} (hi : Inverse p w i) :
    (SquareMod p (c₁*(w*w)-(g*N0)*(g*N0)) ∧
      SquareMod p (c₂*(w*w)-(g*N0)*(g*N0))) ↔
      SquareMod p (radicand c₁ (g*N0*i)) ∧ SquareMod p (radicand c₂ (g*N0*i)) := by
  simpa [clearedGate, clearedRadicand, clearedTrace, directGate, tableTrace, reduced] using
    (cleared_iff_direct (r := reduced g N0 c₁ c₂) hi)

/-- The reduced test is equivalent to the two actual modular square conditions. -/
theorem reduced_cleared_iff_actual {p e w g h N N0 k i c₁ c₂ : Int}
    (hp : p ≠ 0) (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k) (hi : Inverse p w i) :
    (SquareMod p (c₁*(w*w)-(g*N0)*(g*N0)) ∧
      SquareMod p (c₂*(w*w)-(g*N0)*(g*N0))) ↔
      SquareMod p (radicand c₁ (g*k-h*e)) ∧ SquareMod p (radicand c₂ (g*k-h*e)) :=
  (reduced_cleared_iff_table hi).trans
    (and_congr (squares_congr (radicand_mod_p hp he hN hq hi c₁).symm)
      (squares_congr (radicand_mod_p hp he hN hq hi c₂).symm))

/-- Exact integer square witnesses imply the reduced clearing gate. -/
theorem actual_squares_reduced_cleared {p e w g h N N0 k i c₁ c₂ x y : Int}
    (hp : p ≠ 0) (he : e = (p*p)*w) (hN : N = (p*p)*N0) (hq : N = e*k)
    (hi : Inverse p w i) (hx : x*x = radicand c₁ (g*k-h*e))
    (hy : y*y = radicand c₂ (g*k-h*e)) :
    SquareMod p (c₁*(w*w)-(g*N0)*(g*N0)) ∧
      SquareMod p (c₂*(w*w)-(g*N0)*(g*N0)) :=
  (reduced_cleared_iff_actual hp he hN hq hi).mpr
    ⟨⟨x, congrArg (· % p) hx⟩, ⟨y, congrArg (· % p) hy⟩⟩

/-- Independent source coefficient residues are sufficient to specialize the cleared gate. -/
theorem cleared_coeff_congr {p w j j' c c' : Int}
    (hj : Congruent p j j') (hc : Congruent p c c') :
    SquareMod p (c*(w*w)-j*j) ↔ SquareMod p (c'*(w*w)-j'*j') := by
  apply squares_congr
  unfold Congruent at *
  rw [Int.sub_emod (c*(w*w)), Int.sub_emod (c'*(w*w)),
    Int.mul_emod c (w*w), Int.mul_emod c' (w*w),
    Int.mul_emod j j, Int.mul_emod j' j', hc, hj]

/-- Use one coefficient-residue table for every E0, with e = p²(E0*u). -/
theorem actual_squares_pullback {p : Nat} {E0 u e g h N N0 k i c₁ c₂ j a b x y : Int}
    (hp : 0 < p) (he : e = ((p : Int)*p)*(E0*u)) (hN : N = ((p : Int)*p)*N0)
    (hq : N = e*k) (hi : Inverse (p : Int) (E0*u) i)
    (hj : Congruent (p : Int) (g*N0) j) (ha : Congruent (p : Int) c₁ a)
    (hb : Congruent (p : Int) c₂ b)
    (hx : x*x = radicand c₁ (g*k-h*e)) (hy : y*y = radicand c₂ (g*k-h*e)) :
    u%(p : Int) ∈ pullbackTable p E0 (eTable p ⟨j,0,a,b⟩) := by
  have hc := actual_squares_reduced_cleared (by omega) he hN hq hi hx hy
  apply (pullback_lookup hp).mpr
  refine accepts_iff_unit_and_cleared.mpr ⟨⟨i,hi⟩,?_⟩
  simpa only [clearedGate, clearedRadicand, clearedTrace, Int.zero_mul, Int.sub_zero] using
    And.intro ((cleared_coeff_congr hj ha).mp hc.1) ((cleared_coeff_congr hj hb).mp hc.2)

end DepthTwo
