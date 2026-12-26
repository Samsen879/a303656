module

public import A303656lean.Periodic
public import A303656lean.Weight
public import A303656lean.Windows

/-! Lane V, fixed-threshold transfer. The arithmetic convergence in (I.3) is an explicit argument. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Finset

def residue (q : ℕ+) (r : ZMod q.val) : ℝ := Local.f q.val r.val

theorem finite_continuous (q : ℕ+) : Continuous (finite q) :=
  (continuous_of_discreteTopology (f := residue q)).comp (proj_continuous q)

theorem residue_nat (q : ℕ+) (n : ℕ) : residue q n = Local.f q.val n := by
  apply Local.f_congr
  rw [Int.cast_natCast,Int.cast_natCast,ZMod.natCast_zmod_val]

def small (q : ℕ+) (τ : ℝ) := {x | finite q x ≤ τ}

theorem small_measurable (q : ℕ+) (τ : ℝ) : MeasurableSet (small q τ) :=
  (isClosed_le (finite_continuous q) continuous_const).measurableSet

def testSmall (q : ℕ+) (τ : ℝ) (n : ℕ) := bit (Local.f q.val n ≤ τ)

theorem small_frequency (q : ℕ+) (τ : ℝ) :
    Tendsto (empirical (testSmall q τ)) atTop (𝓝 (H.real (small q τ))) := by
  let g (r : ZMod q.val) := bit (residue q r ≤ τ)
  have h := periodic q g
  have hg : (fun n : ℕ => g n) = testSmall q τ := by
    ext n
    dsimp only [g,testSmall]
    rw [residue_nat]
  have ha : (fun x => g (proj q x)) = (small q τ).indicator (1 : Zhat → ℝ) := by
    ext x
    change bit (finite q x ≤ τ) = _
    by_cases hx : x ∈ small q τ
    · rw [Set.indicator_of_mem hx,bit,ite_eq_left (show finite q x ≤ τ from hx)]
      rfl
    rw [Set.indicator_of_notMem hx,bit,ite_eq_right (show ¬finite q x ≤ τ from hx)]
  rw [hg,ha,integral_indicator_one (small_measurable q τ)] at h
  exact h

def errorAt (u : ℕ → ℝ) (q : ℕ+) (n : ℕ) := (u n - Local.f q.val n)^2

def squareErr := errorAt W

def energy (q : ℕ+) := ∫ x, (limit x - finite q x)^2 ∂H

/-- First equality in V (I.3). No rate or uniformity in q. -/
def I3 : Prop :=
  ∀ q : ℕ+, Tendsto (empirical (squareErr q)) atTop (𝓝 (energy q))

section Model

variable (S : ℕ → Prop) (u : ℕ → ℝ) (support : ∀ n, S n → u n = 0)
include support in
theorem charge (q : ℕ+) {τ : ℝ} (ht : 0 < τ) (n : ℕ) :
    bit (S n) ≤ testSmall q τ n + errorAt u q n / τ^2 := by
  have hnn : 0 ≤ errorAt u q n / τ^2 := by unfold errorAt; positivity
  by_cases he : S n
  · rw [bit,ite_eq_left he,testSmall,bit]
    split
    · exact le_add_of_nonneg_right hnn
    rename_i hn
    have hz := support n he
    rw [zero_add,errorAt,hz,zero_sub,neg_sq,le_div_iff₀ (sq_pos_of_pos ht),one_mul]
    exact pow_le_pow_left₀ ht.le (le_of_not_ge hn) _
  rw [bit,ite_eq_right he]
  exact add_nonneg (by unfold testSmall bit; split <;> norm_num) hnn

include support in
theorem window_charge (q : ℕ+) {τ : ℝ} (ht : 0 < τ) (X : ℕ) :
    windowOn S X ≤ empirical (testSmall q τ) X + empirical (errorAt u q) X / τ^2 := by
  have h := sum_le_sum (s := Icc X (2*X)) (fun n _ => charge S u support q ht n)
  rw [sum_add_distrib,← sum_div_by] at h
  have he : (∑ n ∈ Icc X (2*X), bit (S n)) =
      (countOn S (Icc X (2*X)):ℝ) :=
    sum_boole S _
  rw [he] at h
  refine le_trans (div_le_div_of_nonneg_right h (Nat.cast_nonneg X)) ?_
  rw [empirical,empirical,add_div,div_right_comm _ (τ^2)]

include support in
theorem I4a_fixed (q : ℕ+) {E : ℝ} (h : Tendsto (empirical (errorAt u q)) atTop (𝓝 E)) {τ : ℝ} (ht : 0 < τ) :
    limsup (windowOn S) atTop ≤ H.real (small q τ) + E / τ^2 := by
  have hc := (small_frequency q τ).add (h.div_const (τ^2))
  have hb : IsCoboundedUnder (· ≤ ·) atTop (windowOn S) :=
    isCoboundedUnder_le_of_le _ (x := 0) (fun X => by unfold windowOn; positivity)
  exact (limsup_le_limsup (Eventually.of_forall (window_charge S u support q ht)) hb
    hc.isBoundedUnder_le).trans_eq hc.limsup_eq

end Model

theorem I4a (h : I3) (q : ℕ+) {τ : ℝ} (ht : 0 < τ) :
    limsup window atTop ≤ H.real (small q τ) + energy q / τ^2 := by
  exact I4a_fixed IntCRT.exceptional W (fun _ he => (W_zero he.1).mpr he) q (h q) ht

end AC.Limit
