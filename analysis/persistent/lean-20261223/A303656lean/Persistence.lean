module

public import A303656lean.PosLP

/-! The persistence direction in A2 uses only actual finite witnesses. Even without a convergence theorem the factorial sequence is eventually zero on each zero cylinder. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Local Grid

theorem factor_project {p : ℕ} (hp : p.Prime) {k l : ℕ} (h : k ≤ l)
    (A : ℤ) (a b : ℕ) (hg : 0 < factor p l A a b) : 0 < factor p k A a b := by
  have : NeZero p := ⟨hp.ne_zero⟩
  let d := Nat.pow_dvd_pow p h
  have he (u x : ℕ) : red d (term p l u x) = term p k u x := by
    unfold term
    split
    · exact map_zero _
    rw [red_pow,red_nat]
  rw [factor,beta_pos_iff] at hg ⊢
  have hr := lower_rep d hg
  rw [map_sub,map_sub,red_int,he,he] at hr
  exact hr

theorem f_project {m n : ℕ} (hm : m ≠ 0) (hn : n ≠ 0) (h : m ∣ n)
    (A : ℤ) (hf : 0 < f n A) : 0 < f m A := by
  obtain ⟨a,b,hab⟩ := (f_pos_iff n A).mp hf
  refine (f_pos_iff m A).mpr ⟨a,b,fun p hp => ?_⟩
  exact factor_project (Nat.prime_of_mem_primeFactors hp)
    ((Nat.factorization_le_iff_dvd hm hn).mpr h p) A a b
    (hab p (Nat.primeFactors_mono h hn hp))

theorem finite_pos_project {m n : ℕ+} (h : m.val ∣ n.val) (x : Zhat) (hg : 0 < finite n x) :
    0 < finite m x := by
  have he : (((proj m x).val:ℤ):ZMod m.val) = (((proj n x).val:ℤ):ZMod m.val) := by
    rw [Int.cast_natCast,Int.cast_natCast,ZMod.natCast_zmod_val,← red_val h]
    exact (x.property m n h).symm
  rw [finite,f_congr he]
  exact f_project m.property.ne' n.property.ne' h _ hg

theorem finite_zero_lift {m n : ℕ+} (h : m.val ∣ n.val) (x : Zhat) (hz : finite m x = 0) :
    finite n x = 0 := by
  have hle : finite n x ≤ 0 := le_of_not_gt fun hp =>
    (finite_pos_project h x hp).ne' hz
  exact le_antisymm hle (f_nonneg ..)

theorem finite_zero_limit : finiteZeros ⊆ zeroSet := by
  intro x hx
  obtain ⟨q,hq⟩ := Set.mem_iUnion.mp hx
  change limit x = 0
  apply limit_agrees
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_ge_atTop q.val] with j hj
  exact (finite_zero_lift (m := q) (n := fac j) (Nat.dvd_factorial q.property hj) x hq).symm

theorem POS_implies_LP (h : POS) : LP := by
  exact LP_iff_null.mpr (measure_mono_null finite_zero_limit (POS_iff.mp h))

theorem zeroLaw_iff : ZeroLaw ↔ H (zeroSet \ finiteZeros) = 0 := by
  rw [ZeroLaw,ae_eq_set,Set.sdiff_eq_empty.mpr finite_zero_limit,measure_empty,and_iff_left rfl]

end AC.Limit
