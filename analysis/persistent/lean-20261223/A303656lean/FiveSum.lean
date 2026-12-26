module

public import A303656lean.Cancel

/-! Collapse the finite signed divisor sum of ENERGY (E2) for one ordered pair. -/

@[expose] public noncomputable section

namespace AC

open Finset

theorem bit_mul_ite (P : Prop) [Decidable P] (a : ℝ) :
    bit P * a = if P then a else 0 := by
  by_cases h : P <;> simp [h]

theorem mul_bit_ite (a : ℝ) (P : Prop) [Decidable P] :
    a * bit P = if P then a else 0 := by rw [mul_comm,bit_mul_ite]

namespace Energy

def sum5 (M : ℕ) (F : ℕ → ℕ → ℕ → ℕ → ℕ → ℝ) :=
  ∑ d ∈ upto M, ∑ e ∈ upto M, ∑ a ∈ upto M, ∑ b ∈ upto M, ∑ f ∈ upto M, F d e a b f

def coeff (d e a b f : ℕ) :=
  1 / I (d*e) * (mu a * mu b * (if f.Coprime (d*e) then mu f * deltaProd f else 0))

theorem sum5_comm {ι : Type*} (M : ℕ) (S : Finset ι) (F : ℕ → ℕ → ℕ → ℕ → ℕ → ι → ℝ) :
    sum5 M (fun d e a b f => ∑ i ∈ S, F d e a b f i) =
      ∑ i ∈ S, sum5 M (fun d e a b f => F d e a b f i) := by
  unfold sum5
  simp_rw [sum_comm (s := upto M) (t := S)]

theorem inner (M u v r d e : ℕ) (P : ℝ) :
    (∑ a ∈ upto M, ∑ b ∈ upto M, ∑ f ∈ upto M,
      coeff d e a b f * (P * bit (a*d ∣ u) * bit (b*e ∣ v) * bit (f ∣ r))) =
    (∑ a ∈ upto M, if a*d ∣ u then mu a else 0) *
    (∑ b ∈ upto M, if b*e ∣ v then mu b else 0) *
    ((1 / I (d*e)) * (∑ f ∈ upto M,
      if f ∣ r then (if f.Coprime (d*e) then mu f * deltaProd f else 0) else 0)) * P := by
  simp only [sum_mul]
  simp only [mul_sum]
  simp only [sum_mul]
  apply sum_congr rfl
  intro a _
  rw [sum_comm]
  apply sum_congr rfl
  intro f _
  apply sum_congr rfl
  intro b _
  rw [coeff, ← bit_mul_ite (a*d ∣ u),← bit_mul_ite (b*e ∣ v),← bit_mul_ite (f ∣ r)]
  ring

theorem collapse {M u v r : ℕ} (hu : u ∈ upto M) (hv : v ∈ upto M)
    (hr : r ∈ upto M) (hs : (u*v).primeFactors ⊆ r.primeFactors) (P : ℕ → ℕ → ℝ) :
    sum5 M (fun d e a b f =>
      coeff d e a b f * (P d e * bit (a*d ∣ u) * bit (b*e ∣ v) * bit (f ∣ r))) =
      P u v / I r := by
  obtain ⟨hu₀,huM⟩ := mem_upto.mp hu
  obtain ⟨hv₀,hvM⟩ := mem_upto.mp hv
  obtain ⟨hr₀,hrM⟩ := mem_upto.mp hr
  unfold sum5
  simp_rw [fun d e => inner M u v r d e (P d e),cancel_axis hu₀ huM,cancel_axis hv₀ hvM]
  rw [sum_eq_single_of_mem u hu]
  · rw [sum_eq_single_of_mem v hv]
    · rw [cancel_shared hr₀ hrM (Nat.mul_pos hu₀ hv₀) hs]
      simp [div_eq_mul_inv,mul_comm]
    · intro e _ he
      simp [he]
  · intro d _ hd
    simp [hd]

end Energy

end AC
