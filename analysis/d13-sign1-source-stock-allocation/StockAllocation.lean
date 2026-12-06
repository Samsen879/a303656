import NativeStock
import P2Prime

namespace D13StockSource

open PrimewiseOrder D13Gaussian.Native

set_option maxRecDepth 6500
set_option maxHeartbeats 4500000

/-- An exact product on two sides exchanges divisibility of the two
remaining factors. No primality of the complementary factor is needed. -/
theorem complementary_allocation_iff {e k other stock : Nat}
    (he : 0 < e) (hOther : 0 < other) (hProduct : k*e = other*stock) :
    e ∣ stock ↔ other ∣ k := by
  constructor
  · rintro ⟨v,hv⟩
    refine ⟨v,Nat.eq_of_mul_eq_mul_right he ?_⟩
    calc
      k*e = other*stock := hProduct
      _ = (other*v)*e := by rw [hv]; ac_rfl
  · rintro ⟨v,hv⟩
    refine ⟨v,Nat.eq_of_mul_eq_mul_left hOther ?_⟩
    calc
      other*stock = k*e := hProduct.symm
      _ = other*(e*v) := by rw [hv]; ac_rfl

/-- The least nonnegative index at which the sign-1 progression hits p2. -/
def p2RowIndex : Nat := 14525762663376535296334466

theorem p2_row_separation :
    rowStep.Coprime p2 ∧ p2 ∣ rowU p2RowIndex ∧ p2RowIndex < p2 ∧
      upper < F*rowU p2RowIndex := by
  decide +kernel

private theorem native_row_mono {i j : Nat} (h : i ≤ j) : rowU i ≤ rowU j :=
  Nat.add_le_add_left (Nat.mul_le_mul_left rowStep h) rowFirst

theorem native_row_before_p2_root {i : Nat} (hBefore : i < p2RowIndex) :
    ¬ p2 ∣ rowU i := by
  obtain ⟨hStep,hAt,hR,_⟩ := p2_row_separation
  intro hd
  have hDiff := Nat.dvd_sub hAt hd
  simp only [rowU, Nat.add_sub_add_left, ← Nat.mul_sub_left_distrib] at hDiff
  have hD := hStep.symm.dvd_of_dvd_mul_left hDiff
  exact Nat.not_dvd_of_pos_of_lt (by omega : 0 < p2RowIndex-i) (by omega : p2RowIndex-i < p2) hD

theorem native_row_avoids_p2 {i : Nat} (cut : F*rowU i ≤ upper) :
    ¬ p2 ∣ rowU i := by
  apply native_row_before_p2_root
  have hCut := p2_row_separation.2.2.2
  by_cases h : i < p2RowIndex
  · exact h
  · have hn := Nat.mul_le_mul_left F (native_row_mono (Nat.le_of_not_gt h))
    omega

theorem native_row_coprime_p2 {i : Nat} (cut : F*rowU i ≤ upper) :
    (rowU i).Coprime p2 := by
  change (rowU i).gcd p2 = 1
  by_cases hOne : (rowU i).gcd p2 = 1
  · exact hOne
  · have hPos := Nat.gcd_pos_of_pos_right (rowU i) (by decide +kernel : 0 < p2)
    have hEq := prime_divisor_eq archived_p2_prime (by omega : 1 < (rowU i).gcd p2)
      (Nat.gcd_dvd_right (rowU i) p2)
    exact False.elim (native_row_avoids_p2 cut (hEq ▸ Nat.gcd_dvd_left (rowU i) p2))

/-- The stock equality appearing in the archived verifier implies the
reduced support on every in-cut point of the exact signed row. -/
theorem reduced_stock_of_source_gcd {i : Nat} (cut : F*rowU i ≤ upper)
    (support : (F*rowU i).gcd stockR = F*rowU i) : rowU i ∣ stockR1 :=
  (original_reduced_stock_iff (native_row_coprime_p2 cut)).mp support

private theorem positive_native_exponent (i : Nat) : 0 < F*rowU i := by
  apply Nat.mul_pos (by decide +kernel : 0 < F)
  have hFirst : 0 < rowFirst := by decide +kernel
  unfold rowU
  omega

/-- At the original upper cut, the remaining source allocation is exactly
that the complementary quotient contains the top and known blocks. -/
theorem native_stock_iff_complement_allocation {i k : Nat}
    (cut : F*rowU i ≤ upper) (source : k*(F*rowU i) = originalN) :
    rowU i ∣ stockR1 ↔ topBlock*knownP ∣ k := by
  have hStock :
      (F*rowU i) ∣ stockR ↔ topBlock*knownP ∣ k :=
    complementary_allocation_iff (positive_native_exponent i)
      (by decide +kernel : 0 < topBlock*knownP) (source.trans stock_block_identities.1)
  exact (original_reduced_stock_iff (native_row_coprime_p2 cut)).symm.trans
    (Nat.gcd_eq_left_iff_dvd.trans hStock)

/-- The archived s=1 allocation and an explicit top-block placement
are sufficient as separate hypotheses on the source quotient. -/
theorem native_stock_from_known_part_and_top {i k : Nat}
    (cut : F*rowU i ≤ upper) (source : k*(F*rowU i) = originalN)
    (knownPart : (F*rowU i).gcd knownP = 1) (topInComplement : topBlock ∣ k) :
    rowU i ∣ stockR1 := by
  have hParts : topBlock.Coprime knownP ∧ knownP ∣ originalN := by
    decide +kernel
  have hDvd : knownP ∣ (F*rowU i)*k := by
    rw [Nat.mul_comm, source]
    exact hParts.2
  have hKnownCoprime : (F*rowU i).Coprime knownP := knownPart
  have hIn : knownP ∣ k := hKnownCoprime.symm.dvd_of_dvd_mul_left hDvd
  exact (native_stock_iff_complement_allocation cut source).mpr
    (hParts.1.mul_dvd_of_dvd_of_dvd topInComplement hIn)

/-- The source split and corner product construct the exact complementary
quotient. The allocation is a hypothesis about this quotient. -/
theorem native_stock_from_candidate_split {i d t : Nat}
    (split : d = H*(F*rowU i)) (product : d*t = S) (cut : F*rowU i ≤ upper)
    (allocation : topBlock*knownP ∣ originalN/(F*rowU i)) :
    rowU i ∣ stockR1 := by
  have hDiv := sign1_complement_divisor split product (original_row_phase i).2.2
  have hSource : (originalN/(F*rowU i))*(F*rowU i) = originalN := by
    rw [Nat.mul_comm]
    exact Nat.mul_div_cancel' hDiv
  exact (native_stock_iff_complement_allocation cut hSource).mpr allocation

/-- The actual first phase root is out of the physical cut. A multiple of
p2 can lie in the physical window if the signed progression is dropped. -/
theorem physical_cut_without_row_control :
    eLower ≤ F*(7210*p2) ∧ F*(7210*p2) ≤ upper ∧
    p2 ∣ 7210*p2 ∧ (7210*p2)%rowStep ≠ rowFirst%rowStep := by
  decide +kernel

theorem original_first_row_control :
    eLower ≤ F*rowU 0 ∧ F*rowU 0 ≤ upper ∧ (rowU 0).Coprime p2 := by
  decide +kernel

end D13StockSource
