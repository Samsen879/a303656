module

public import A303656lean.Plane

/-! The norm-difference kernel is bounded by twice a positive divisor sum. Retain the 2-factor even for even moduli. -/

@[expose] public noncomputable section

namespace AC.Quad

open Function
open scoped Classical

open Finset Local Grid Limit

variable {q : ℕ+}

def entry (a : Plane q) (t : ZMod q.val) :=
  avg (fun x : Plane q => bit (normForm (a+x) - normForm x = t))

def unitPrice (t : ZMod q.val) (d : ℕ) (a : Plane q) : ℝ :=
  d * bit (d ∣ t.val) * (bit (d ∣ a.1.val) * bit (d ∣ a.2.val))

def divSum (q : ℕ+) (t : ZMod q.val) := ∑ d ∈ q.val.divisors, bit (d ∣ t.val) / d

theorem entry_linear (a : Plane q) (t : ZMod q.val) :
    entry a t = avg (fun x => bit (form a x = t - normForm a)) := by
  apply avg_congr
  intro x
  rw [translate,eq_sub_iff_add_eq']

theorem div_iff_zero {d : ℕ} (hd : d ∣ q.val) (x : ZMod q.val) :
    d ∣ x.val ↔ red hd x = 0 := by
  rw [red_val,ZMod.natCast_eq_zero_iff]

theorem content_first (a : Plane q) : content a ∣ a.1.val :=
  (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_left _ _)
theorem content_second (a : Plane q) : content a ∣ a.2.val :=
  (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_right _ _)

theorem entry_dvd (a x : Plane q) (t : ZMod q.val)
    (he : normForm (a+x) - normForm x = t) : content a ∣ t.val := by
  have h := content_dvd a
  have hu := (div_iff_zero h _).mp (content_first a)
  have hv := (div_iff_zero h _).mp (content_second a)
  rw [div_iff_zero h,← he]
  simp [normForm,map_sub,red_pow,hu,hv]

theorem price_nn (t : ZMod q.val) (d : ℕ) (a : Plane q) : 0 ≤ unitPrice (q := q) t d a :=
  mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (bit_nonneg _)) (mul_nonneg (bit_nonneg _) (bit_nonneg _))

theorem entry_price (a : Plane q) (t : ZMod q.val) :
    q.val * entry a t ≤ 2 * ∑ d ∈ q.val.divisors, unitPrice t d a := by
  by_cases he : ∃ x, normForm (a+x) - normForm x = t
  · obtain ⟨x,hx⟩ := he
    have hs := single_le_sum (s := q.val.divisors) (f := fun d => unitPrice t d a)
      (fun d _ => price_nn t d a) (Nat.mem_divisors.mpr ⟨content_dvd a,q.property.ne'⟩)
    have hh : unitPrice t (content a) a = content a := by
      simp [unitPrice,entry_dvd a x t hx,content_first,content_second]
    rw [hh] at hs
    rw [entry_linear]
    exact (linear_atom a _).trans (mul_le_mul_of_nonneg_left hs (by norm_num))
  push Not at he
  simp only [entry,bit,ite_eq_right (he _),avg_zero,mul_zero]
  exact mul_nonneg (by norm_num) (sum_nonneg fun d _ => price_nn t d a)

theorem avg_dvd (q : ℕ+) {d : ℕ} (hd : d ∈ q.val.divisors) :
    avg (fun x : ZMod q.val => bit (d ∣ x.val)) = 1 / d := by
  have : NeZero d := ⟨(Nat.pos_of_mem_divisors hd).ne'⟩
  let h := Nat.dvd_of_mem_divisors hd
  have ha := quotient_atom (red h) (red_surj h) 0
  rw [ZMod.card] at ha
  simp_rw [← div_iff_zero (q := q) h] at ha
  exact (eq_div_iff (Nat.cast_ne_zero.mpr (NeZero.ne d))).mpr ((mul_comm ..).trans ha)

theorem avg_price (q : ℕ+) (t : ZMod q.val) {d : ℕ} (hd : d ∈ q.val.divisors) :
    avg (unitPrice (q := q) t d) = bit (d ∣ t.val) / d := by
  have h₀ : (d:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_of_mem_divisors hd).ne'
  unfold unitPrice
  rw [avg_mul,avg_prod]
  simp only [avg_mul,avg_mul_right,avg_dvd q hd]
  field_simp

theorem pair_bound (q : ℕ+) (t : ZMod q.val) :
    q.val * avg (fun a : Plane q => entry a t) ≤ 2 * divSum q t := by
  have h := avg_mono (fun a : Plane q => entry_price a t)
  rw [avg_mul,avg_mul,avg_sum q.val.divisors (fun d a => unitPrice t d a)] at h
  exact h.trans_eq (congrArg ((2:ℝ) * ·) (sum_congr rfl (fun d hd => avg_price q t hd)))

end AC.Quad
