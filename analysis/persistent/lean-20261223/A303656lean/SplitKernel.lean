module

public import A303656lean.Smooth

/-! The three common divisors occurring in Γ split with the same
outside factor gcd(z,w). -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def joint (s t : Shape) (q : ℕ) := s.ablow q * t.ablow q

theorem joint_pos (s t : Shape) (q : ℕ) : 0 < joint s t q :=
  Nat.mul_pos (s.ablow_pos q) (t.ablow_pos q)

theorem joint_free (s t : Shape) {q : ℕ} (hq : q.Prime) : ¬ q ∣ joint s t q := by
  rw [joint,Shape.ablow_eq,Shape.ablow_eq,hq.dvd_mul,not_or]
  exact ⟨Nat.not_dvd_ordCompl hq (Nat.mul_pos s.apos s.bpos).ne',
    Nat.not_dvd_ordCompl hq (Nat.mul_pos t.apos t.bpos).ne'⟩

theorem cop_inside {M S q u z a : ℕ} (hu : u ∈ smooth M S) (hz : z ∈ clean M S q)
    (ha : a ∣ S) : (a*u).Coprime z := by
  have hc := (Nat.coprime_mul_iff_right.mp (mem_clean.mp hz).2.2).1
  exact Nat.coprime_mul_iff_left.mpr
    ⟨Nat.Coprime.of_dvd_left ha hc.symm,smooth_clean_cop hu hz⟩

theorem gcd_split {M S q u v z w a b : ℕ}
    (hu : u ∈ smooth M S) (hv : v ∈ smooth M S)
    (hz : z ∈ clean M S q) (hw : w ∈ clean M S q) (ha : a ∣ S) (hb : b ∣ S) :
    (a*(u*z)).gcd (b*(v*w)) = (a*u).gcd (b*v) * z.gcd w := by
  rw [← mul_assoc,← mul_assoc b,(cop_inside hv hw hb).gcd_mul,
    (cop_inside hv hz hb).symm.gcd_mul_right_cancel,
    (cop_inside hu hw ha).gcd_mul_left_cancel]

theorem infl_split {M S q u v z w a b : ℕ} (hs : 0 < S)
    (hu : u ∈ smooth M S) (hv : v ∈ smooth M S)
    (hz : z ∈ clean M S q) (hw : w ∈ clean M S q) (ha : a ∣ S) (hb : b ∣ S) :
    I ((a*(u*z)).gcd (b*(v*w))) = I ((a*u).gcd (b*v)) * I (z.gcd w) := by
  have hau := Nat.mul_pos (Nat.pos_of_dvd_of_pos ha hs) (odd_pos (mem_smooth.mp hu).1)
  have hzp := odd_pos (mem_clean.mp hz).1
  rw [gcd_split hu hv hz hw ha hb]
  exact I_mul (Nat.gcd_pos_of_pos_left _ hau).ne' (Nat.gcd_pos_of_pos_left _ hzp).ne'
    (cop_sub (cop_inside hu hz ha) (Nat.gcd_dvd_left ..) (Nat.gcd_dvd_left ..))

theorem Gamma_split {M q u v z w : ℕ} {s t : Shape}
    (hu : u ∈ smooth M (joint s t q)) (hv : v ∈ smooth M (joint s t q))
    (hz : z ∈ clean M (joint s t q) q) (hw : w ∈ clean M (joint s t q) q) :
    Gamma s t q (u*z) (v*w) = Gamma s t q u v * ((z.gcd w : ℝ) / I (z.gcd w)) := by
  have ha : s.ablow q ∣ joint s t q := dvd_mul_right ..
  have hb : t.ablow q ∣ joint s t q := dvd_mul_left ..
  have h₁ : s.alpha q ∣ joint s t q := (dvd_mul_right _ _).trans ha
  have h₂ : t.alpha q ∣ joint s t q := (dvd_mul_right _ _).trans hb
  have h₃ : s.beta q ∣ joint s t q := (dvd_mul_left _ _).trans ha
  have h₄ : t.beta q ∣ joint s t q := (dvd_mul_left _ _).trans hb
  rw [Gamma,Gamma,minGcd,minGcd,gcd_split hu hv hz hw h₃ h₄,gcd_split hu hv hz hw h₁ h₂,
    infl_split (joint_pos ..) hu hv hz hw ha hb,Nat.cast_mul,Nat.cast_mul,
    ← mul_assoc,← mul_assoc (rightCoef s t),← min_mul_of_nonneg _ _ (Nat.cast_nonneg _)]
  ring

theorem pairCost_split {M q : ℕ} (hq : q.Prime) (C : Shape → ℕ → ℝ) (s t : Shape) :
    pairCost M q C s t =
      ∑ u ∈ smooth M (joint s t q), ∑ v ∈ smooth M (joint s t q),
      ∑ z ∈ clean M (joint s t q) q, ∑ w ∈ clean M (joint s t q) q,
        Gamma s t q (u*z) (v*w) * W M q C s (u*z) * W M q C t (v*w) := by
  have e := sum_split (M := M) (joint_pos s t q) hq (joint_free s t hq)
  rw [pairCost,e _ (fun _ h => by simp [W_outside C s hq h])]
  apply sum_congr rfl
  intro u _
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro z _
  exact e _ fun _ h => by simp [W_outside C t hq h]

end AC.Ratio
