module

public import A303656lean.CorrDiagonal

/-! Equal numerical shifts of distinct exponent pairs. Recover both
smaller exponents from the positive differences using the valuations
at 3 and 5. This counts ordered pairs with multiplicity. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Limit Window Filter Topology

abbrev Index := ℕ × ℕ

def pairBox (X : ℕ) := box X ×ˢ box X

def ties (X : ℕ) := (pairBox X).filter fun z => shift z.1 = shift z.2

def unequal (X : ℕ) := (pairBox X).filter fun z => shift z.1 ≠ shift z.2

def reconstruct (z : Index) : Index × Index :=
  let c := (5^z.2-1 : ℕ).factorization 3
  let d := (3^z.1-1 : ℕ).factorization 5
  ((c,d+z.2),(c+z.1,d))

theorem valuation {p q c d u v : ℕ} (hp : p.Prime) (hq : q.Prime) (hne : ¬p ∣ q)
    (hu : 0 < u) (hv : 0 < v)
    (he : p^c*(p^u-1) = q^d*(q^v-1)) : c = (q^v-1).factorization p := by
  have h₁ : 1 < p^u := one_lt_pow₀ hp.one_lt hu.ne'
  have h₂ : 1 < q^v := one_lt_pow₀ hq.one_lt hv.ne'
  have h₃ : ¬p ∣ p^u-1 :=
    fun h => hp.not_dvd_one ((Nat.dvd_sub_iff_right h₁.le (dvd_pow_self p hu.ne')).mp h)
  have h₄ : ¬p ∣ q^d := fun h => hne (hp.dvd_of_dvd_pow h)
  have h := congrArg (fun a : ℕ => a.factorization p) he
  simp only [Nat.factorization_mul (pow_ne_zero c hp.ne_zero) (Nat.sub_pos_of_lt h₁).ne',
    Nat.factorization_mul (pow_ne_zero d hq.ne_zero) (Nat.sub_pos_of_lt h₂).ne',
    add_apply,Nat.factorization_pow_self hp,Nat.factorization_eq_zero_of_not_dvd h₃,
    Nat.factorization_eq_zero_of_not_dvd h₄,add_zero,zero_add] at h
  exact h

theorem reconstruct_eq {i j k l : ℕ} (h : i < k)
    (he : shift (i,j) = shift (k,l)) :
    reconstruct (k-i,j-l) = ((i,j),(k,l)) := by
  change 3^i+5^j = 3^k+5^l at he
  have hl : l < j := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 5)).mp
    have := Nat.pow_lt_pow_right (by decide : 1 < 3) h
    omega
  have hh : 3^i * (3^(k-i)-1) = 5^l * (5^(j-l)-1) := by
    rw [Nat.mul_sub_left_distrib,Nat.mul_sub_left_distrib,← pow_add,← pow_add,
      Nat.add_sub_of_le h.le,Nat.add_sub_of_le hl.le,mul_one,mul_one]
    omega
  have hc := valuation Nat.prime_three Nat.prime_five (by decide)
    (Nat.sub_pos_of_lt h) (Nat.sub_pos_of_lt hl) hh
  have hd := valuation Nat.prime_five Nat.prime_three (by decide)
    (Nat.sub_pos_of_lt hl) (Nat.sub_pos_of_lt h) hh.symm
  simp only [reconstruct,← hc,← hd,Nat.add_sub_of_le h.le,Nat.add_sub_of_le hl.le]

theorem tie_count (X : ℕ) : (ties X).card ≤ 3*(box X).card := by
  let f (z : Index) := (z,z)
  let g (z : Index) := (reconstruct z).swap
  have hle {i j k l : ℕ} (hi : (i,j) ∈ box X) (hk : (k,l) ∈ box X) :
      (k-i,j-l) ∈ box X := by
    simp only [box,mem_product,mem_range] at hi hk ⊢
    omega
  have hs : ties X ⊆ ((box X).image f ∪ (box X).image reconstruct) ∪ (box X).image g := by
    rintro ⟨⟨i,j⟩,k,l⟩ hz
    obtain ⟨hp,he⟩ := mem_filter.mp hz
    obtain ⟨hi,hk⟩ := mem_product.mp hp
    rcases lt_trichotomy i k with h|h|h
    · exact mem_union_left _ (mem_union_right _
        (mem_image.mpr ⟨_,hle hi hk,reconstruct_eq h he⟩))
    · subst k
      change 3^i+5^j = 3^i+5^l at he
      have hj := (Nat.pow_right_inj (by decide : 1 < 5)).mp (Nat.add_left_cancel he)
      subst l
      exact mem_union_left _ (mem_union_left _ (mem_image.mpr ⟨_,hi,rfl⟩))
    apply mem_union_right
    exact mem_image.mpr ⟨_,hle hk hi,congrArg Prod.swap (reconstruct_eq h he.symm)⟩
  refine (card_le_card hs).trans ((card_union_le ..).trans ?_)
  rw [show 3*(box X).card = (box X).card+(box X).card+(box X).card by omega]
  exact Nat.add_le_add ((card_union_le ..).trans (Nat.add_le_add card_image_le card_image_le))
    card_image_le

def tieMass (X : ℕ) := (∑ z ∈ ties X, value X z) / ((box X).card:ℝ)^2

theorem tieMass_bound {X : ℕ} (hx : 0 < X) (hw : 0 < width 5 X) :
    tieMass X ≤ 3 * D / width 5 X := by
  have h₁ : ((ties X).card:ℝ) ≤ 3*(box X).card := by exact_mod_cast tie_count X
  have h₂ : (width 5 X:ℝ)^2 ≤ (box X).card := by exact_mod_cast box_bound X
  have hh : 0 < (width 5 X:ℝ) := Nat.cast_pos.mpr hw
  have hp : 0 < ((box X).card:ℝ) := Nat.cast_pos.mpr (box_pos hw)
  have h₃ : (∑ z ∈ ties X, value X z) ≤ 3 * (box X).card * (D*width 5 X) := by
    refine (sum_le_sum (g := fun _ => D*width 5 X) (fun _ _ => corr_le hx hw _ _)).trans ?_
    rw [sum_const,nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right h₁ (mul_nonneg D_pos.le hh.le)
  rw [tieMass,div_le_div_iff₀ (pow_pos hp 2) hh]
  refine (mul_le_mul_of_nonneg_right h₃ hh.le).trans ?_
  have h := mul_le_mul_of_nonneg_left h₂ (mul_nonneg hp.le D_pos.le)
  linarith

theorem tieMass_limit : Tendsto tieMass atTop (𝓝 0) := by
  have h : Tendsto (fun X => 3*D / width 5 X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp (width_top (by decide : 1 < 5)))
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds h
    (Eventually.of_forall fun X => div_nonneg (sum_nonneg fun _ _ => corr_nonneg ..)
      (sq_nonneg _)) ?_
  filter_upwards [eventually_ge_atTop 1,(width_top (by decide : 1 < 5)).eventually
    (eventually_ge_atTop 1)] with X hx hw
  exact tieMass_bound hx hw

end AC.Corr
