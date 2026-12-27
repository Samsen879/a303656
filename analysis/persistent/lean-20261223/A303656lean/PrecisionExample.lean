module

public import A303656lean.PrimeMarginal
public import A303656lean.ModelExample

/-! The base 5 vanishes in its own coordinate. The pure-power law
misses 0 mod 5, while convolution with the two squares gives a positive mass. -/

@[expose] public noncomputable section

namespace AC.Small

open Precision Limit Local Finset MeasureTheory
open scoped MeasureTheory

theorem panel5 : depth {5} 5 = 1 ∧ Precision.cutoff {5} = 5 ∧ Precision.cutoff {2} = 8 := by
  have he : depth {5} 5 = 1 := by
    have hu : base 5 ^ stride {5} - 1 = 6560 := by
      simp [base,stride,tame]
    rw [depth,ite_eq_right (by decide : 5 ≠ (2:ℕ)),hu]
    have hp : Nat.Prime 5 := by decide
    have h₁ := hp.factorization_pos_of_dvd (by decide : 6560 ≠ 0) (by decide)
    have h₂ : ¬2 ≤ Nat.factorization 6560 5 := by
      rw [← hp.pow_dvd_iff_le_factorization (by decide)]
      decide
    omega
  refine ⟨he,by simp [Precision.cutoff,he],?_⟩
  simp [Precision.cutoff,depth,tame]

theorem periods5 : axis 5 3 = 4 ∧ axis 5 5 = 1 := by
  have h : orderOf ((3:ℕ) : ZMod (5^1)) = 4 :=
    (hasOrder_iff.mp (by decide : HasOrder 5 3 4)).2
  have he (b : ℕ) : axis 5 b = termPeriod 5 1 b :=
    by simpa only [pow_one] using axis_pow (p := 5) (k := 1) (by decide) (by decide) b
  rw [he,he]
  simp only [termPeriod,ite_eq_right (by decide : ¬5 ∣ 3),ite_eq_left (dvd_refl 5),h,and_self]

theorem pure5 : mu.real (cylinder 5 0) = 0 := by
  have h₅ (j : ℕ) : powerAt 5 5 j = 0 := by
    have he : j ≡ 5 [MOD axis 5 5] := by rw [periods5.2]; exact Nat.modEq_one ..
    exact (powerAt_congr 5 5 he).trans ((powerAt_eventual 5 5 5 (by decide)).trans (by decide))
  have h₃ (i : ℕ) : powerAt 5 3 i ≠ 0 := by
    have he : i ≡ i+8 [MOD axis 5 3] := by
      rw [periods5.1,Nat.modEq_iff_dvd' (by omega),Nat.add_sub_cancel_left]
      decide
    rw [powerAt_congr 5 3 he,powerAt_eventual 5 3 _ (show 5 ≤ i+8 by omega)]
    have hu := cast_unit (by decide : Nat.Coprime 3 5) 1
    have : Nontrivial (ZMod (5^1)) := ⟨⟨0,1,by decide⟩⟩
    have hn := (hu.pow (i+8)).ne_zero
    exact hn
  have hz : two 5 3 5 false 0 = 0 := by
    have ht (i j : ℕ) : 0 - powerAt 5 3 i - powerAt 5 5 j ≠ 0 := by
      rw [h₅,sub_zero,zero_sub,neg_ne_zero]
      exact h₃ i
    simp only [two,single,powerMean,test,Bool.false_eq_true,ite_false,
      fun i j => bit_not_of (ht i j),mul_zero,avg_zero]
  rw [two_mass] at hz
  exact (mul_eq_zero.mp hz).resolve_left (Nat.cast_ne_zero.mpr (5:ℕ+).property.ne')

def count5 (A : ℤ) := ∑ i : ZMod 4, normCount5 (A - 3^i.val)

theorem f5_eq (A : ℤ) : F 5 A = (count5 A:ℝ) / 20 := by
  have h (i j : ℕ) : summand 5 A i j = (normCount5 (A - 3^i):ℝ) / 5 := by
    have he : summand 5 A i j = factor 5 1 A i j :=
      by simpa only [pow_one] using summand_pow (p := 5) (by decide) 1 A i j
    rw [he]
    simp only [factor,term,ite_eq_left (dvd_refl 5),ite_eq_right (by decide : ¬5 ∣ 3),
      Nat.cast_ofNat,sub_zero]
    exact normCount5_eq _
  rw [F_over periods5.1.dvd periods5.2.dvd]
  simp only [h,avg_const]
  simp only [avg,ZMod.card,count5,Nat.cast_sum,← sum_div_by]
  push_cast
  ring

theorem stable5 :
    (∀ A : ℤ, f 625 A = f 5 A) ∧ f 625 0 = Real.pi * (4/5) ∧
    f 625 1 = Real.pi * (21/20) ∧
    rho.real (cylinder 5 0) = 4/25 ∧ mu.real (cylinder 5 0) = 0 ∧
    H[limit | coordinates {5}] =ᵐ[H] finite 5 := by
  have hP : ∀ p ∈ ({5} : Finset ℕ), p.Prime := by simp; decide
  have hp : panel {5} hP = 5 := Subtype.ext panel5.2.1
  have hs : Nat.primeFactors 625 ⊆ ({5} : Finset ℕ) := by
    rw [show 625 = 5^4 by decide,Nat.primeFactors_prime_pow (by decide) (by decide)]
  have he (A : ℤ) : f 625 A = f 5 A := by
    have ht := f_stable hP (by decide) hs (by rw [panel5.2.1]; decide) A
    rw [panel5.2.1] at ht
    exact ht
  have h₀ : F 5 0 = 4/5 := by rw [f5_eq,show count5 0 = 16 by decide]; norm_num
  have h₁ : F 5 1 = 21/20 := by rw [f5_eq,show count5 1 = 21 by decide]; norm_num
  refine ⟨he,by rw [he,f,h₀],by rw [he,f,h₁],?_,pure5,by rw [← hp]; exact cond_complete hP⟩
  have hm : F 5 0 = 5 * rho.real (cylinder 5 0) := by
    have hu := rho_cylinder 5 0
    rw [show (0:ZMod (5:ℕ+).val).val = 0 by decide] at hu
    simpa using hu
  rw [h₀] at hm
  linarith

end AC.Small
