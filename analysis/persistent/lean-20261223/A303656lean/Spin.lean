module

public import A303656lean.Cutoff
public import A303656lean.PeriodOrder

/-! One exponent runs through a full additive coset over the lower modulus.
The step is a multiple of every other component period. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

open Limit Function

variable {P : Finset ℕ} {p : ℕ} {q d : ℕ+}

theorem red_both {n u v : ℕ} [NeZero n] (h : u*v ∣ n) (hc : u.Coprime v)
    {x y : ZMod n} (hu : red ((dvd_mul_right u v).trans h) x =
      red ((dvd_mul_right u v).trans h) y)
    (hv : red ((dvd_mul_left v u).trans h) x = red ((dvd_mul_left v u).trans h) y) :
    red h x = red h y := by
  rw [red_val,red_val,ZMod.natCast_eq_natCast_iff] at hu hv ⊢
  exact (Nat.modEq_and_modEq_iff_modEq_mul hc).mp ⟨hu,hv⟩

def inc (P : Finset ℕ) (q : ℕ+) (p : ℕ) := stride P * ordCompl[p] q.val

theorem inc_period (hP : ∀ r ∈ P, Nat.Prime r) (hp : p ∈ P) (q : ℕ+) :
    OrbitPeriod p (base p ^ inc P q p) (depth P p) := by
  rw [inc,pow_mul]
  have hn := q.property.ne'
  have ho := (local_period hP hp).step (hP p hp) (Nat.ordCompl_pos p hn).ne'
  rw [Nat.factorization_eq_zero_of_not_dvd (Nat.not_dvd_ordCompl (hP p hp) hn),add_zero] at ho
  exact ho

theorem spin_inj (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (i : ℕ) :
    Injective (fun t : ZMod (p^(q.val.factorization p - depth P p)) =>
      powerAt q (base p) (i + inc P q p * t.val)) := by
  let k := q.val.factorization p
  have hr := hP p (hs hp)
  have : NeZero p := ⟨hr.ne_zero⟩
  have hc := base_coprime hr
  have hh := orbit_inj ((cast_unit hc k).pow i) ((inc_period hP (hs hp) q).order k)
  intro t u he
  apply hh
  have h := congrArg (red (Nat.ordProj_dvd q.val p)) he
  simp only [powerAt_part q _ _ hp,term,ite_eq_right (hr.coprime_iff_not_dvd.mp hc.symm),
    pow_add,pow_mul] at h
  simp only [Nat.cast_pow]
  exact h

theorem spin_red (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p) (i t : ℕ) :
    red (reduce_dvd h) (powerAt q (base p) (i + inc P q p * t)) =
    red (reduce_dvd h) (powerAt q (base p) i) := by
  have hr := hP p (hs hp)
  have hc := base_coprime hr
  let m : ℕ+ := ⟨ordCompl[p] q.val,Nat.ordCompl_pos p q.property.ne'⟩
  apply red_both (u := p^depth P p) (v := m.val) (reduce_dvd h)
    ((Nat.coprime_ordCompl hr q.property.ne').pow_left _)
  · rw [← red_comp (Nat.pow_dvd_pow p h) (Nat.ordProj_dvd q.val p),
      ← red_comp (Nat.pow_dvd_pow p h) (Nat.ordProj_dvd q.val p),
      powerAt_part q _ _ hp,powerAt_part q _ _ hp]
    simp only [term,ite_eq_right (hr.coprime_iff_not_dvd.mp hc.symm),red_pow,red_nat]
    have he := (inc_period hP (hs hp) q).shallow (le_refl _)
    rw [Nat.cast_pow] at he
    rw [pow_add,pow_mul,he,one_pow,mul_one]
  have hm : m.val ∣ q.val := Nat.ordCompl_dvd _ _
  rw [powerAt_project hm,powerAt_project hm]
  apply powerAt_congr
  have ha : axis m.val (base p) ∣ inc P q p :=
    axis_stride ((Nat.primeFactors_mono hm q.property.ne').trans hs) _
  exact (Nat.ModEq.add_left i (Nat.modEq_zero_iff_dvd.mpr
    (ha.trans (dvd_mul_right _ t)))).trans (by rw [add_zero])

theorem spin_size (h : depth P p ≤ q.val.factorization p) :
    reduce P q.val p * p^(q.val.factorization p - depth P p) = q.val := by
  rw [reduce,mul_right_comm,← pow_add,Nat.add_sub_of_le h,Nat.ordProj_mul_ordCompl_eq_self]

end AC.Precision
