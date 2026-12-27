module

public import A303656lean.PlusPanel

/-! ENERGY §4. Finite subsets of order cells and strict single-cell bounds. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

theorem cellBill_mono {S T : Finset Grid} (hs : S ⊆ T) {c : Grid → ℝ}
    (hc : ∀ A, 0 ≤ c A) : cellBill S c ≤ cellBill T c := by
  have h (A B : Grid) : 0 ≤ c A * c B * A.edge B :=
    mul_nonneg (mul_nonneg (hc _) (hc _)) (edge_nonneg ..)
  exact (sum_le_sum fun A _ => sum_le_sum_of_subset_of_nonneg hs
    (fun B _ _ => h A B)).trans (sum_le_sum_of_subset_of_nonneg hs
      (fun _ _ _ => sum_nonneg fun _ _ => h ..))

theorem TailBound.cells_lt {L : ℕ} {b : ℝ} (ht : TailBound L b)
    {S : Finset Grid} (hs : ∀ A ∈ S, validCell A) : cellBill S (E1 L) < b := by
  let M := S.sup Grid.D
  have hm : S ⊆ cells M := fun A ha => mem_cells.mpr ⟨hs A ha,le_sup (f := Grid.D) ha⟩
  apply lt_of_le_of_lt (cellBill_mono hm (E1_nonneg L))
  rw [E1_eq,← jointCut_bill]
  exact ht _ (jointCut_beyond L M)

namespace Energy

def selfCost (A : Grid) (c : Grid → ℝ) :=
  κ (schedC A.top) * I (A.remD A.top) * (c A)^2 /
    ((A.H : ℝ) * (A.primary A.top).H)

theorem E5_finite (S : Finset Grid) {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) :
    ∑ A ∈ S, selfCost A c ≤ cellBill S c := by
  apply sum_le_sum
  intro A ha
  rw [selfCost,← self_cell]
  exact single_le_sum (f := fun B => c A * c B * A.edge B)
    (fun _ _ => mul_nonneg (mul_nonneg (hc _) (hc _)) (edge_nonneg ..)) ha

theorem E5 {L : ℕ} {b : ℝ} (ht : TailBound L b)
    {S : Finset Grid} (hs : ∀ A ∈ S, validCell A) :
    ∑ A ∈ S, κ (schedC A.top) * I (A.remD A.top) * (E1 L A)^2 /
        ((A.H : ℝ) * (A.primary A.top).H) < b := by
  exact lt_of_le_of_lt (E5_finite S (E1_nonneg _)) (ht.cells_lt hs)

theorem count_lt_of_self {c : Grid → ℝ} {A : Grid} {b : ℝ}
    (hc : 0 ≤ c A) (hb : selfCost A c < b) :
    c A < √(b * A.H * (A.primary A.top).H / (κ (schedC A.top) * I (A.remD A.top))) := by
  rw [Real.lt_sqrt hc,lt_div_iff₀ (mul_pos (κ_pos (validC _).1 (validC _).2) (I_pos _))]
  rw [selfCost,div_lt_iff₀ (mul_pos A.real_H (A.primary A.top).real_H)] at hb
  rwa [mul_comm ((c A)^2),mul_assoc b]

theorem count_cell_lt {L : ℕ} {b : ℝ} (ht : TailBound L b) {A : Grid} (ha : validCell A) :
    E1 L A < √(b * A.H * (A.primary A.top).H / (κ (schedC A.top) * I (A.remD A.top))) := by
  apply count_lt_of_self (E1_nonneg L A)
  have h := E5 ht (S := {A}) (by simpa using ha)
  rw [sum_singleton] at h
  exact h

def square35 (k : ℕ) : Grid := ⟨5 * 3^k,5 * 3^k,by positivity,by positivity⟩

theorem square35_data {k : ℕ} (hk : 0 < k) :
    validCell (square35 k) ∧ (square35 k).top = 5 ∧
      (square35 k).H = 5 * 3^k ∧ ((square35 k).primary 5).H = 5 ∧
      I ((square35 k).remD 5) = I 3 := by
  have p3 : Nat.Prime 3 := by decide
  have p5 : Nat.Prime 5 := by decide
  have hd : (square35 k).D = 5 * 3^k := Nat.lcm_self _
  have ho : Odd (5 * 3^k) := (by decide : Odd 5).mul (by decide : Odd 3).pow
  have hn : ¬5 ∣ 3^k := fun h => (by decide : ¬5 ∣ 3) (p5.dvd_of_dvd_pow h)
  have hr : (square35 k).remD 5 = 3^k := by
    rw [remD_eq,hd]
    exact Nat.ordCompl_pow_mul_of_not_dvd 1 p5 hn
  refine ⟨⟨ho,ho,?_⟩,?_,max_self _,?_,?_⟩
  · have h := Nat.one_lt_pow hk.ne' p3.one_lt
    rw [hd]
    omega
  · rw [top,← primes_D,hd,Nat.primeFactors_mul p5.ne_zero (pow_ne_zero _ p3.ne_zero),
      p5.primeFactors,Nat.primeFactors_prime_pow hk.ne' p3]
    decide
  · apply Nat.mul_right_cancel (show 0 < 3^k by positivity)
    rw [← hr,D_decompose _ p5,hd,hr]
  · rw [hr,I,I,Nat.primeFactors_prime_pow hk.ne' p3,p3.primeFactors]

theorem square35_lt {c : Grid → ℝ} {k : ℕ} {b : ℝ} (hk : 0 < k)
    (hc : 0 ≤ c (square35 k)) (hb : selfCost (square35 k) c < b) :
    c (square35 k) < √(b * ((5 * 3^k : ℕ) : ℝ) * 5 / (κ (schedC 5) * I 3)) := by
  obtain ⟨_,ht,hm,hp,hr⟩ := square35_data hk
  have h := count_lt_of_self hc hb
  rw [ht,hm,hp,hr,Nat.cast_ofNat] at h
  exact h

theorem E7 (ht : TailCondition) {k : ℕ} (hk : 1 ≤ k) :
    E1 (10^7) (square35 k) <
      √((11/250 : ℝ) * ((5 * 3^k : ℕ) : ℝ) * 5 / (κ (schedC 5) * I 3)) := by
  apply square35_lt hk (E1_nonneg ..)
  rw [TailCondition,show (44:ℝ)/1000 = 11/250 by norm_num] at ht
  have h := E5 ht (S := {square35 k}) (by simpa using (square35_data hk).1)
  rw [sum_singleton] at h
  exact h

end Energy

end AC
