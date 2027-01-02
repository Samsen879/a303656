module

public import A303656lean.LayerParity
public import A303656lean.CorrTail

/-! Sum the allowed layers. Truncation at 2^a loses at most 24/2^a
times the retained odd-divisor mass. This one-sided comparison suffices
because the reverse inequality follows from the mixed moments. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Quad Real

variable {q : ℕ+} {d m a : ℕ}

theorem price_nn (q : ℕ+) (m r : ℕ) : 0 ≤ price q m r :=
  avg_nonneg (portion_nn q m r)

theorem even_sum (hd : ¬2 ∣ d) {k : ℕ} (hk : 0 < k)
    (hq : 2^k*d ∣ q.val) (hm : 2^k*d ∣ m) :
    (16 - 24/(2:ℝ)^k)/d ≤ ∑ j ∈ range k, price q m (2^j*d) := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases hz : k = 0
    · subst k
      rw [pow_one] at hq hm
      norm_num
      exact price_first hq hd ((dvd_mul_left d 2).trans hm) ((dvd_mul_right 2 d).trans hm)
    rw [pow_succ',mul_assoc] at hq hm
    have h₁ := ih (Nat.pos_of_ne_zero hz) ((dvd_mul_left _ _).trans hq) ((dvd_mul_left _ _).trans hm)
    have h₂ := price_later hq (dvd_mul_of_dvd_left (dvd_pow_self 2 hz) _) hm
    rw [sum_range_succ]
    refine le_trans ?_ (add_le_add h₁ h₂)
    rw [Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,pow_succ]
    exact le_of_eq (by ring)

theorem price_sum (ha : 0 < a) (hq : 2^a*d ∣ q.val) (hd : d ∈ oddDiv m) :
    (8*kappa m - 24/(2:ℝ)^a)/d ≤ ∑ j ∈ range a, price q m (2^j*d) := by
  obtain ⟨ht,ho⟩ := mem_filter.mp hd
  obtain ⟨hm,hm'⟩ := Nat.mem_divisors.mp ht
  by_cases h : 2 ∣ m
  · have hv := Nat.prime_two.factorization_pos_of_dvd hm' h
    let k := min a (m.factorization 2)
    have hk : 0 < k := lt_min ha hv
    have hkq : 2^k*d ∣ q.val :=
      (Nat.mul_dvd_mul (Nat.pow_dvd_pow 2 (min_le_left ..)) (dvd_refl d)).trans hq
    have hkm : 2^k*d ∣ m :=
      ((Nat.prime_two.coprime_iff_not_dvd.mpr ho).pow_left k).mul_dvd_of_dvd_of_dvd
        ((Nat.pow_dvd_pow 2 (min_le_right ..)).trans (Nat.ordProj_dvd m 2)) hm
    refine le_trans ?_ ((even_sum ho hk hkq hkm).trans
      (sum_le_sum_of_subset_of_nonneg (range_mono (min_le_left ..))
        (fun _ _ _ => price_nn ..)))
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
    rw [kappa,ite_eq_right hv.ne']
    unfold k
    rcases le_total a (m.factorization 2) with hh|hh
    · rw [min_eq_left hh]
      linarith [show 0 ≤ 3/(2:ℝ)^(m.factorization 2) by positivity]
    rw [min_eq_right hh]
    exact (sub_le_self _ (by positivity)).trans_eq (by ring)
  have h₀ : 2*d ∣ q.val := (Nat.mul_dvd_mul (dvd_pow_self 2 ha.ne') (dvd_refl d)).trans hq
  have hi := single_le_sum (f := fun j => price q m (2^j*d)) (fun _ _ => price_nn ..)
    (mem_range.mpr ha)
  rw [pow_zero,one_mul] at hi
  refine le_trans ?_ ((price_odd h₀ ho hm h).trans hi)
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  rw [kappa,ite_eq_left (Nat.factorization_eq_zero_of_not_dvd h),mul_one]
  exact sub_le_self _ (by positivity)

def smallDiv (Y m : ℕ) := (oddDiv m).filter fun d => d ≤ Y

def headMass (Y m : ℕ) := ∑ d ∈ smallDiv Y m, 1/(d:ℝ)

def layerIndex (z : ℕ × ℕ) := 2^z.2*z.1

theorem layer_inj (Y m a : ℕ) :
    Set.InjOn layerIndex ↑(smallDiv Y m ×ˢ range a) := by
  have he (d j : ℕ) (h : d ∈ smallDiv Y m) : (2^j*d).factorization 2 = j := by
    obtain ⟨hd,ho⟩ := mem_filter.mp (mem_filter.mp h).1
    rw [Nat.factorization_mul (by positivity) (Nat.pos_of_mem_divisors hd).ne',add_apply,
      Nat.factorization_pow_self Nat.prime_two,Nat.factorization_eq_zero_of_not_dvd ho,add_zero]
  rintro ⟨d,i⟩ hd ⟨e,j⟩ he' hij
  change 2^i*d = 2^j*e at hij
  have h := congrArg (fun n : ℕ => n.factorization 2) hij
  change (2^i*d).factorization 2 = (2^j*e).factorization 2 at h
  rw [he d i (mem_product.mp hd).1,he e j (mem_product.mp he').1] at h
  subst j
  exact Prod.ext (Nat.mul_left_cancel (by positivity) hij) rfl

theorem kernel_head {Y : ℕ} (ha : 0 < a)
    (hq : ∀ d ∈ smallDiv Y m, 2^a*d ∣ q.val)
    {x y : ZMod q.val} (he : y - x = (m:ZMod q.val)) :
    (8*kappa m - 24/(2:ℝ)^a) * headMass Y m ≤ π^2 * kernel q x y := by
  have h := sum_price q m ((smallDiv Y m ×ˢ range a).image layerIndex) he
  rw [sum_image (layer_inj Y m a),sum_product] at h
  rw [headMass,mul_sum]
  refine le_trans (sum_le_sum ?_) h
  intro d hd
  rw [mul_one_div]
  exact price_sum ha (hq d hd) (mem_filter.mp hd).1

end AC.Corr
