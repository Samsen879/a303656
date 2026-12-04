import LowSlices3560

namespace LowSquareClasses

open PellReduction3558 (Pair SquareTest walk walk_succ)
open PellPhases3558 (phase Coarse chartStep chartStart doubleStep chart_walk
  modChartStep red period360 periods360 power_tail_period modular_chart period_walk)
open LowSlices3560 (b_le1_excluded a3_odd_b_excluded)

private theorem low_period3 : (3:Int)^(2+4)%360 = (3:Int)^2%360 := by decide
private theorem low_period5 : (5:Int)^(2+6)%360 = (5:Int)^2%360 := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 6000000 in
private theorem finite_low_gate :
    ∀ (i : Fin 6) (u : Fin 4) (v : Fin 6) (j : Fin 6),
      j.val < period360 i →
      (((3:Int)^(2+u.val))%360 + ((5:Int)^(2+v.val))%360)%360 =
        (walk (modChartStep 360) j.val (red 360 (phase i))).1 →
      Coarse i (2+u.val) (2+v.val) := by decide

/-- Same mod-360 phase gate on the earlier power tails, starting at 3² and 5². -/
theorem coarse_low_gate {i : Fin 6} {a b j : Nat} (ha : 2 ≤ a) (hb : 2 ≤ b)
    (h : (3:Int)^a + (5:Int)^b = (walk chartStep j (phase i)).1) : Coarse i a b := by
  have hp : 0 < period360 i ∧ period360 i ≤ 6 := by
    unfold period360
    split <;> decide
  let u : Fin 4 := ⟨(a-2)%4,Nat.mod_lt _ (by decide)⟩
  let v : Fin 6 := ⟨(b-2)%6,Nat.mod_lt _ (by decide)⟩
  let t : Fin 6 := ⟨j%period360 i,Nat.lt_of_lt_of_le (Nat.mod_lt _ hp.1) hp.2⟩
  have h3 : (3:Int)^a%360 = (3:Int)^(2+u.val)%360 := by
    rw [← Nat.add_sub_of_le ha]
    exact power_tail_period 360 3 2 4 low_period3 (a-2)
  have h5 : (5:Int)^b%360 = (5:Int)^(2+v.val)%360 := by
    rw [← Nat.add_sub_of_le hb]
    exact power_tail_period 360 5 2 6 low_period5 (b-2)
  have hshift : (walk (modChartStep 360) t.val (red 360 (phase i))).1 =
      (walk chartStep j (phase i)).1 % 360 := by
    change (walk (modChartStep 360) (j%period360 i) (red 360 (phase i))).1 = _
    rw [← period_walk _ _ (periods360 i) j, modular_chart]
    rfl
  have hh : Coarse i (2+u.val) (2+v.val) := by
    apply finite_low_gate i u v t (Nat.mod_lt _ hp.1)
    rw [← h3, ← h5, ← Int.add_emod, h, hshift]
  have hma : (2+u.val)%4 = a%4 := by change (2+(a-2)%4)%4 = _; omega
  have hmb : (2+v.val)%2 = b%2 := by change (2+(b-2)%6)%2 = _; omega
  unfold Coarse at hh ⊢
  rwa [hma,hmb] at hh

/-- Signed coordinates X,Z are accompanied by actual nonnegative square roots
    for X+14 and X−14, with common scale f. -/
abbrev Witness (f m n : Int) (p : Pair) : Prop :=
  ∃ u v : Int, 0 ≤ u ∧ 0 ≤ v ∧
    p.1+14 = f*m*(u*u) ∧ p.1-14 = f*n*(v*v) ∧ p.2 = f*(u*v)

theorem witness_double_step {f m n : Int} {p : Pair}
    (hm : 0 ≤ m) (hn : 0 ≤ n) (hmn : m*n = 15)
    (h : Witness f m n p) : Witness f m n (doubleStep p) := by
  obtain ⟨u,v,hu,hv,hx,hy,hz⟩ := h
  refine ⟨4*u+n*v,m*u+4*v,?_,?_,?_,?_,?_⟩
  · exact Int.add_nonneg (Int.mul_nonneg (by decide) hu) (Int.mul_nonneg hn hv)
  · exact Int.add_nonneg (Int.mul_nonneg hm hu) (Int.mul_nonneg (by decide) hv)
  · have he : f*m*((4*u+n*v)*(4*u+n*v)) =
        16*(f*m*(u*u)) + 8*(m*n)*(f*(u*v)) + (m*n)*(f*n*(v*v)) := by grind
    rw [hmn,← hx,← hy,← hz] at he
    simp only [doubleStep, PellReduction3558.step]
    omega
  · have he : f*n*((m*u+4*v)*(m*u+4*v)) =
        (m*n)*(f*m*(u*u)) + 8*(m*n)*(f*(u*v)) + 16*(f*n*(v*v)) := by grind
    rw [hmn,← hx,← hy,← hz] at he
    simp only [doubleStep, PellReduction3558.step]
    omega
  · have he : f*((4*u+n*v)*(m*u+4*v)) =
        4*(f*m*(u*u)) + (16+m*n)*(f*(u*v)) + 4*(f*n*(v*v)) := by grind
    rw [hmn,← hx,← hy,← hz] at he
    simp only [doubleStep, PellReduction3558.step]
    omega

theorem witness_walk {f m n : Int} {p : Pair} (hm : 0 ≤ m) (hn : 0 ≤ n)
    (hmn : m*n = 15) (h : Witness f m n p) (j : Nat) :
    Witness f m n (walk doubleStep j p) := by
  induction j with
  | zero => exact h
  | succ j ih =>
    rw [walk_succ]
    exact witness_double_step hm hn hmn ih

theorem witness_shift {f m n : Int} {p : Pair} (hm : 0 ≤ m) (hn : 0 ≤ n)
    (hmn : m*n = 15) (h : Witness f m n p) (j : Nat) :
    ∃ u v : Int, 0 ≤ u ∧ 0 ≤ v ∧
      (walk chartStep j (chartStart p)).1-4 = f*m*(u*u) ∧
      (walk chartStep j (chartStart p)).1-32 = f*n*(v*v) := by
  obtain ⟨u,v,hu,hv,hx,hy,_⟩ := witness_walk hm hn hmn h j
  rw [chart_walk]
  exact ⟨u,v,hu,hv,by unfold chartStart; omega,by unfold chartStart; omega⟩

abbrev Factors (d e s : Int) : Prop :=
  ∃ u v : Int, 0 ≤ u ∧ 0 ≤ v ∧ s-4 = d*(u*u) ∧ s-32 = e*(v*v)

theorem even_phase_factors {i : Fin 6} (hi : i.val=2 ∨ i.val=5) (j : Nat) :
    Factors 30 2 ((walk chartStep j (phase i)).1) := by
  rcases hi with h|h
  · have he : i = (2 : Fin 6) := Fin.ext h
    subst i
    have hp : Witness 2 15 1 (16,2) := ⟨1,1,by decide,by decide,by decide,by decide,by decide⟩
    exact witness_shift (by decide) (by decide) (by decide) hp j
  · have he : i = (5 : Fin 6) := Fin.ext h
    subst i
    have hp : Witness 2 15 1 (256,66) := ⟨3,11,by decide,by decide,by decide,by decide,by decide⟩
    exact witness_shift (by decide) (by decide) (by decide) hp j

theorem odd_phase_factors {i : Fin 6} (hi : i.val=3 ∨ i.val=4) (j : Nat) :
    Factors 3 5 ((walk chartStep j (phase i)).1) := by
  rcases hi with h|h
  · have he : i = (3 : Fin 6) := Fin.ext h
    subst i
    have hp : Witness 1 3 5 (94,24) := ⟨6,4,by decide,by decide,by decide,by decide,by decide⟩
    exact witness_shift (by decide) (by decide) (by decide) hp j
  · have he : i = (4 : Fin 6) := Fin.ext h
    subst i
    have hp : Witness 1 3 5 (34,8) := ⟨4,2,by decide,by decide,by decide,by decide,by decide⟩
    exact witness_shift (by decide) (by decide) (by decide) hp j

theorem low_even_dispatch {a b : Nat} {r : Int} (ha : 2 ≤ a) (hb : 2 ≤ b) (he : b%2 = 0)
    (hs : 32 ≤ (3:Int)^a+(5:Int)^b) (h : SquareTest ((3:Int)^a+(5:Int)^b) r) :
    (a%4=2 ∧ Factors 30 2 ((3:Int)^a+(5:Int)^b)) ∨
    (a%4=3 ∧ Factors 3 5 ((3:Int)^a+(5:Int)^b)) := by
  obtain ⟨i,j,hEq⟩ := PellPhases3558.square_to_phase hs h
  rcases coarse_low_gate ha hb hEq with ⟨_,_,hb'⟩ | ⟨hi,ha4,_⟩ | ⟨hi,ha4,_⟩
  · omega
  · exact Or.inl ⟨ha4,hEq ▸ even_phase_factors hi j⟩
  · exact Or.inr ⟨ha4,hEq ▸ odd_phase_factors hi j⟩

private theorem b2_size {a : Nat} (hs : 32 < (3:Int)^a+25) : 2 ≤ a := by
  by_cases h : 2 ≤ a
  · exact h
  · have he : a=0 ∨ a=1 := by omega
    rcases he with ha|ha <;> rw [ha] at hs <;> omega

/-- An exact elementary socket for the published even-a b=2 argument. -/
theorem b2_even_iff {a : Nat} (ha : a%2=0) (hs : 32 < (3:Int)^a+25) :
    (∃ r, SquareTest ((3:Int)^a+25) r) ↔ a%4=2 ∧ Factors 30 2 ((3:Int)^a+25) := by
  constructor
  · rintro ⟨r,h⟩
    rcases low_even_dispatch (b:=2) (b2_size hs) (by decide) (by decide)
      (Int.le_of_lt hs) h with h'|⟨ha4,_⟩
    · exact h'
    · omega
  · rintro ⟨_,u,v,_,_,hu,hv⟩
    refine ⟨30*u*v,?_⟩
    unfold SquareTest
    rw [hu,hv]
    grind

private theorem factor7 {x y : Int} (hx : 0 < x) (hxy : x < y) (h : x*y=7) :
    x=1 ∧ y=7 := by
  have hx3 : x < 3 := by
    by_cases h3 : x < 3
    · exact h3
    · have H1 := Int.mul_le_mul_of_nonneg_right (show 3 ≤ x by omega)
          (show 0 ≤ y by omega)
      have H2 := Int.mul_le_mul_of_nonneg_left (show 4 ≤ y by omega)
          (by decide : 0 ≤ (3:Int))
      omega
  have hh : x=1 ∨ x=2 := by omega
  rcases hh with h1|h2
  · rw [h1] at h
    omega
  · rw [h2] at h
    omega

private theorem pow3_eq3 {n : Nat} (h : (3:Int)^n = 3) : n=1 := by
  cases n with
  | zero => simp at h
  | succ n =>
    cases n with
    | zero => rfl
    | succ n =>
      have hp : 0 < (3:Int)^n := Int.pow_pos (by decide)
      change (3:Int)^(n+1+1) = 3 at h
      rw [Int.pow_succ,Int.pow_succ] at h
      omega

/-- The odd-a branch at b=2 has the unique exponent a=3.
    This proof uses the transported square factors and no factorization theory. -/
theorem b2_odd_iff {a : Nat} (ha : a%2=1) (hs : 32 < (3:Int)^a+25) :
    (∃ r, SquareTest ((3:Int)^a+25) r) ↔ a=3 := by
  constructor
  · rintro ⟨r,h⟩
    have hfac : Factors 3 5 ((3:Int)^a+25) := by
      rcases low_even_dispatch (b:=2) (b2_size hs) (by decide) (by decide)
        (Int.le_of_lt hs) h with ⟨ha4,_⟩|⟨_,hf⟩
      · omega
      · exact hf
    obtain ⟨w,v,hw,_,hx,_⟩ := hfac
    let u : Int := (3:Int)^(a/2)
    have hu : 0 < u := Int.pow_pos (by decide)
    have hp : (3:Int)^a = 3*(u*u) := by
      have ea : a = 2*(a/2)+1 := by omega
      calc
        _ = (3:Int)^(2*(a/2)+1) := congrArg (fun n : Nat => (3:Int)^n) ea
        _ = _ := by
          rw [Int.pow_succ, Nat.mul_comm 2 (a/2), Int.pow_mul]
          change u^2*3 = 3*(u*u)
          grind
    have hf : (w-u)*(w+u) = 7 := by
      rw [hp] at hx
      grind
    have hu' : 0 < w-u := by
      by_cases hpos : 0 < w-u
      · exact hpos
      · have bad := Int.mul_nonpos_of_nonpos_of_nonneg (show w-u ≤ 0 by omega)
          (show 0 ≤ w+u by omega)
        omega
    obtain ⟨h1,h7⟩ := factor7 hu' (by omega) hf
    have hu3 : u=3 := by omega
    have ha' : a/2 = 1 := pow3_eq3 hu3
    omega
  · intro h
    subst a
    exact ⟨120,by unfold SquareTest; decide⟩

/-- Exact remaining a=2 input for the external odd-index theorem. -/
theorem a2_necessary {b : Nat} {r : Int} (hs : 32 < (3:Int)^2+(5:Int)^b)
    (ht : SquareTest ((3:Int)^2+(5:Int)^b) r) :
    2 ≤ b ∧ b%2=0 ∧ ∃ v : Int, 0 ≤ v ∧ (5:Int)^b-23 = 2*(v*v) := by
  have hb : 2 ≤ b := by
    by_cases h : b ≤ 1
    · exact False.elim (b_le1_excluded 2 b r h hs ht)
    · omega
  obtain ⟨i,j,hEq⟩ := PellPhases3558.square_to_phase (Int.le_of_lt hs) ht
  rcases coarse_low_gate (by decide : 2 ≤ 2) hb hEq with ⟨_,h4,_⟩|⟨hi,_,he⟩|⟨_,h4,_⟩
  · omega
  · have hh := even_phase_factors hi j
    rw [← hEq] at hh
    obtain ⟨_,v,_,hv,_,hy⟩ := hh
    exact ⟨hb,he,v,hv,by change 9+(5:Int)^b-32 = _ at hy; omega⟩
  · omega

/-- Exact remaining a=3 input for the separate external Lucas argument. -/
theorem a3_necessary {b : Nat} {r : Int} (hs : 32 < (3:Int)^3+(5:Int)^b)
    (ht : SquareTest ((3:Int)^3+(5:Int)^b) r) :
    2 ≤ b ∧ b%2=0 ∧ ∃ v : Int, 0 ≤ v ∧ v*v+1 = (5:Int)^(b-1) := by
  have hb : 2 ≤ b := by
    by_cases h : b ≤ 1
    · exact False.elim (b_le1_excluded 3 b r h hs ht)
    · omega
  have he : b%2=0 := by
    by_cases h : b%2=1
    · exact False.elim (a3_odd_b_excluded h hs ht)
    · omega
  obtain ⟨i,j,hEq⟩ := PellPhases3558.square_to_phase (Int.le_of_lt hs) ht
  rcases coarse_low_gate (by decide : 2 ≤ 3) hb hEq with ⟨_,h4,hb'⟩|⟨_,h4,_⟩|⟨hi,_,_⟩
  · omega
  · omega
  · have hh := odd_phase_factors hi j
    rw [← hEq] at hh
    obtain ⟨_,v,_,hv,_,hy⟩ := hh
    have hpow : (5:Int)^b = (5:Int)^(b-1)*5 := by
      calc
        _ = (5:Int)^((b-1)+1) := congrArg (fun n : Nat => (5:Int)^n) (by omega)
        _ = _ := Int.pow_succ 5 (b-1)
    change 27+(5:Int)^b-32 = _ at hy
    rw [hpow] at hy
    exact ⟨hb,he,v,hv,by omega⟩

#print axioms coarse_low_gate
#print axioms witness_double_step
#print axioms witness_shift
#print axioms low_even_dispatch
#print axioms b2_odd_iff
#print axioms b2_even_iff
#print axioms a2_necessary
#print axioms a3_necessary

end LowSquareClasses
