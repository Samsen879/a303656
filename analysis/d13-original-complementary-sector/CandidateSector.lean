import NativeStock

namespace D13CandidateSector

open D13Gaussian D13Gaussian.Native

set_option exponentiation.threshold 25000
set_option maxRecDepth 6500
set_option maxHeartbeats 4500000

/-- In an exact product with a coprime fixed block, putting the entire
block on the left is equivalent to excluding it from the right. -/
theorem axis_block_iff {h z d t : Nat} (hPos : 0 < h) (hStock : h.Coprime z)
    (product : d*t = h*z) : h ∣ d ↔ t.Coprime h := by
  constructor
  · rintro ⟨e,he⟩
    have hReduced : e*t = z := by
      apply Nat.eq_of_mul_eq_mul_left hPos
      simpa only [he,Nat.mul_assoc] using product
    exact hStock.symm.coprime_dvd_left ⟨e,hReduced.symm.trans (Nat.mul_comm _ _)⟩
  · intro hSector
    exact hSector.symm.dvd_of_dvd_mul_right ⟨z,product⟩

theorem original_sector_stock :
    0 < H ∧ 0 < C ∧ H.Coprime (C*originalN) := by
  decide +kernel

theorem native_axis_sector_iff {d t : Nat} (product : d*t=S) :
    H ∣ d ↔ t.Coprime H := by
  have h := product.trans original_stock_and_head.2.2.1
  rw [Nat.mul_assoc] at h
  exact axis_block_iff original_sector_stock.1 original_sector_stock.2.2 h

/-- If the source already writes t=C*k, the sector is exactly absence
of both complementary blocks from k. -/
theorem native_quotient_sector_iff {d t k : Nat} (product : d*t=S) (high : t=C*k) :
    H ∣ d ↔ k.Coprime H := by
  have hC : C.Coprime H := by
    exact (Nat.coprime_mul_iff_right.mp original_sector_stock.2.2).1.symm
  rw [native_axis_sector_iff product,high,Nat.coprime_mul_iff_left]
  exact ⟨And.right,fun hk => ⟨hC,hk⟩⟩

private theorem scaled_difference_dvd {F m u v : Nat} (hC : F.Coprime m)
    (phase : (F*u)%m=(F*v)%m) : m ∣ u-v := by
  apply hC.symm.dvd_of_dvd_mul_left
  rw [Nat.mul_sub_left_distrib]
  exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq phase)

/-- Exact inverse for a scaled congruence clipped at its first address.
The rejected predecessor prevents a subtraction from being truncated. -/
theorem scaled_row_inverse {e F a step lower residue : Nat}
    (hC : F.Coprime step) (scale : F ∣ e)
    (low : lower ≤ e) (phase : e%step = residue)
    (first : (F*a)%step = residue) (previous : F*(a-step) < lower) :
    ∃ i, e=F*(a+step*i) := by
  obtain ⟨u, rfl⟩ := scale
  have hSame := phase.trans first.symm
  have hGe : a ≤ u := by
    by_cases h : a ≤ u
    · exact h
    · have hD := scaled_difference_dvd hC hSame.symm
      have hGap := Nat.le_of_dvd (by omega : 0 < a-u) hD
      have hLe := Nat.mul_le_mul_left F (by omega : u ≤ a-step)
      omega
  obtain ⟨i,hi⟩ := scaled_difference_dvd hC hSame
  refine ⟨i,congrArg (F*·) ?_⟩
  rw [←hi,Nat.add_sub_of_le hGe]

theorem original_row_inverse_constants :
    F.Coprime rowStep ∧ 96 ∣ rowStep ∧ signedResidue%96=1 ∧
    (F*rowFirst)%rowStep=signedResidue ∧ F*(rowFirst-rowStep)<eLower := by
  decide +kernel

theorem original_row_from_physical_exponent {e : Nat}
    (scale : F ∣ e) (low : eLower ≤ e) (phase : e%rowStep=signedResidue) :
    ∃ i, e=F*rowU i := by
  obtain ⟨hC,_,_,hFirst,hPrev⟩ := original_row_inverse_constants
  exact scaled_row_inverse hC scale low phase hFirst hPrev

private theorem physical_sign_from_row {e : Nat} (phase : e%rowStep=signedResidue) :
    e%96=1 := by
  obtain ⟨_,hDiv,hSig,_,_⟩ := original_row_inverse_constants
  rw [← Nat.mod_mod_of_dvd e hDiv,phase,hSig]

/-- Recover the formerly supplied split and its exact complementary
quotient from the axis product and the literal source sector and row data. -/
theorem native_split_from_source_sector {d t : Nat}
    (product : d*t=S) (sector : t.Coprime H)
    (scale : F ∣ d/H) (low : eLower ≤ d/H) (high : d/H ≤ upper)
    (phase : (d/H)%rowStep=signedResidue) :
    ∃ i, d=H*(F*rowU i) ∧ t=C*(t/C) ∧ (t/C)*(F*rowU i)=originalN ∧
      eLower ≤ F*rowU i ∧ F*rowU i ≤ upper := by
  have hD := (native_axis_sector_iff product).mpr sector
  have he : d=H*(d/H) := (Nat.mul_div_cancel' hD).symm
  obtain ⟨i,hRow⟩ := original_row_from_physical_exponent scale low phase
  have hC : C.Coprime (d/H) := by
    rw [original_stock_and_head.2.1]
    exact signed_phase_coprime _ _ (physical_sign_from_row phase)
  obtain ⟨k, hk, hEq⟩ := quotient_from_products original_sector_stock.1
    original_sector_stock.2.1 hC he original_stock_and_head.2.2.1 product
  have ht : t/C=k := Nat.div_eq_of_eq_mul_right original_sector_stock.2.1 hk
  refine ⟨i,he.trans (congrArg (H*·) hRow),by rw [ht]; exact hk,?_,?_,?_⟩
  · rw [ht,←hRow]
    exact hEq
  · rwa [←hRow]
  · rwa [←hRow]

theorem archived_anchor_sector_failure :
    U%2^32=1694572635 ∧ d*t=S ∧ 0 < signedHeight x y ∧
      ¬ H∣d ∧ ¬ t.Coprime H := by
  obtain ⟨hTag,hName,_,hHead,hNo⟩ := exact_anchor_identity
  exact ⟨hTag.trans hName,exact_anchor_geometry.cross,hHead,hNo,
    fun hc => hNo ((native_axis_sector_iff exact_anchor_geometry.cross).mpr hc)⟩

/-- The immediate predecessor has the right full residue and scale but
falls below the closed physical interval. -/
theorem native_predecessor_control :
    rowStep ≤ rowFirst ∧
    (F*(rowFirst-rowStep))%rowStep=signedResidue ∧
    F*(rowFirst-rowStep)<eLower ∧
    eLower ≤ F*rowU 0 ∧ F*rowU 0 ≤ upper := by
  decide +kernel

theorem synthetic_sector_control :
    (165*14=15*(7*22) ∧ 14=7*2 ∧ Nat.Coprime 2 15 ∧ 15 ∣ 165) ∧
    (11*210=15*(7*22) ∧ 210=7*30 ∧ ¬ Nat.Coprime 30 15 ∧ ¬ 15 ∣ 11) := by
  decide +kernel

theorem shared_stock_factor_control :
    15 ∣ (15 : Nat) ∧ 15*5=15*5 ∧ ¬ Nat.Coprime 5 15 ∧ ¬ Nat.Coprime 15 5 := by
  decide +kernel

end D13CandidateSector
