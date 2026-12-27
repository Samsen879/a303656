module

public import A303656lean.Weighted

/-! Finite form of A2 Theorem 11. Fix the small residues of the output,
and keep the weight attached to the common exponents in the tail average. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

variable {m r q : ℕ+} {n : ℕ}

theorem summand_red (hm : m.val ∣ q.val) (a : ZMod q.val) (i j : ℕ) :
    summand m.val a.val i j =
      beta (red hm a - powerAt m 3 i - powerAt m 5 j) := by
  rw [beta_crt m,summand]
  apply prod_congr rfl
  intro p hp
  rw [map_sub,map_sub,powerAt_part m 3 i hp,powerAt_part m 5 j hp,
    factor,Int.cast_natCast,red_comp,red_val]

def blend (q m r : ℕ+) (a : ZMod m.val) (b : ZMod r.val) :=
  Real.pi * avg (fun i : ExpPair q => prior q m a i * beta (b - offset q r i))

theorem mix_eq (hm : m.val ∣ q.val) (hr : r.val ∣ q.val)
    (he : q.val = m.val * r.val) (hc : m.val.Coprime r.val) (a : ZMod q.val) :
    f q.val a.val = blend q m r (red hm a) (red hr a) := by
  rw [f,F,blend,avg_prod]
  congr 1
  apply avg_congr
  intro i
  apply avg_congr
  intro j
  have hu := congrArg (fun t => summand t a.val i.val j.val) he
  refine hu.trans ?_
  refine (summand_mul (u := m.val) (v := r.val) m.property.ne' r.property.ne' hc _ _ _).trans ?_
  rw [summand_red hm,summand_red hr,prior,offset,sub_sub (red hr a)]

theorem blend_sq (q m r : ℕ+) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) =
      Real.pi^2 * avg (fun x : ExpPair q => prior q m a x * avg (fun y : ExpPair q =>
        prior q m a y * kernel r (offset q r x) (offset q r y))) := by
  unfold blend
  simp_rw [mul_pow]
  rw [avg_mul,expand_average]
  congr 1
  apply avg_congr
  intro x
  rw [← avg_mul]
  apply avg_congr
  intro y
  rw [kernel,← avg_mul,← avg_mul]
  apply avg_congr
  intro b
  ring

theorem finite_local {c : ℝ} (hc : ∑ d ∈ r.val.divisors, term n d ≤ c) (hs : Smooth n m.val)
    (hm : m.val ∣ q.val) (hr : r.val ∣ q.val) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) ≤ 2*c * (f m.val a.val)^2 := by
  have hh (x : ExpPair q) := mul_le_mul_of_nonneg_left
    (weighted_kernel hc hs hm hr a (offset q r x)) (prior_nn q m a x)
  rw [blend_sq]
  refine (mul_le_mul_of_nonneg_left (avg_mono hh) (sq_nonneg _)).trans_eq ?_
  rw [avg_mul_right,prior_mean hm,f]
  ring

theorem finite_relative {c : ℝ} (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (hm : m.val ∣ q.val) (hr : r.val ∣ q.val) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) ≤ 2*c * (f m.val a.val)^2 := by
  exact finite_local (uniform_divisors hu ht) hs hm hr a

end AC.Tail
