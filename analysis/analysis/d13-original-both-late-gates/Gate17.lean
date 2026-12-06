import Data17

namespace D13Gate17

open RouteKernel D13Gate19

/-- The exact source lift residues imply the two zero reductions used by the ordinary gate. -/
structure RawResidues17 (N H sigma A : Nat) : Prop where
  numerator : N % 17^3 = numeratorLift
  heightCoefficient : H % 17 = rawH17
  left : sigma % 17 = rawSigma17
  right : (sigma + 52*A) % 17^3 = rightLift

theorem unit_of_stock_divisor {p F u R : Nat} (hD : F*u ∣ R) (hR : R % p ≠ 0) :
    u % p ≠ 0 := by
  intro h
  have hd := Nat.dvd_trans (Nat.dvd_of_mod_eq_zero h)
    (Nat.dvd_trans (Nat.dvd_mul_left u F) hD)
  exact hR (Nat.mod_eq_zero_of_dvd hd)

theorem stock_residue_control :
    stockIds.length = stockBlockResidues17.length ∧
    stockBlockResidues17.foldl (fun a b => a*b % 17) 1 = stockResidue17 ∧
    stockResidue17 ≠ 0 := by decide +kernel

theorem native_F_unit17 : nativeF % 17 = 1 := by decide +kernel

theorem native_coefficients17 {G N H sigma A : Nat} (h : RawResidues17 N H sigma A) :
    Coefficients gate17 nativeF 1 G N H sigma A := by
  have hN : N % 17 = 0 := by
    rw [← Nat.mod_mod_of_dvd N (show 17 ∣ 17^3 by decide +kernel), h.numerator]
    decide +kernel
  have hRight : (sigma+52*A) % 17 = 0 := by
    rw [← Nat.mod_mod_of_dvd (sigma+52*A) (show 17 ∣ 17^3 by decide +kernel), h.right]
    decide +kernel
  constructor
  · decide +kernel
  · decide +kernel
  · change 0 = G*N*1 % 17
    rw [Nat.mul_one, Nat.mul_mod G N 17, hN, Nat.mul_zero, Nat.zero_mod]
  · change 13 = (13*H*nativeF) % 17
    rw [Nat.mul_mod (13*H) nativeF 17, Nat.mul_mod 13 H 17, h.heightCoefficient]
    decide +kernel
  · exact h.left.symm
  · exact hRight.symm

theorem gate17_inverses : gate17.checkInverses = true := by decide +kernel

theorem gate17_entries :
    ∀ r : Fin 17, r.val ≠ 0 → ∃ inv : Fin 17, (r.val, inv.val) ∈ gate17.entries := by
  decide +kernel

theorem gate17_matches_original : gate17.residues = previousResidues17 := by decide +kernel

theorem gate17_of_equations_unit {G N H sigma A u k T L M : Nat}
    (h : RawResidues17 N H sigma A)
    (he : Equations nativeF G N H sigma A u k T L M)
    (hu : u % 17 ≠ 0) :
    previousResidues17.contains (u % 17) = true := by
  obtain ⟨inv, hi⟩ := gate17_entries ⟨u % 17, Nat.mod_lt u (by decide)⟩ hu
  apply List.contains_iff_mem.mpr
  rw [← gate17_matches_original]
  exact accepts_of_equations (native_coefficients17 h) gate17_inverses hi he

/-- For the original (1,1) scale the stock support in the archived exact check supplies the unit. -/
theorem gate17_of_original_equations {R G N H sigma A u k T L M : Nat}
    (h : RawResidues17 N H sigma A)
    (he : Equations nativeF G N H sigma A u k T L M)
    (hR : R % 17 = stockResidue17)
    (hSupport : Nat.gcd (nativeF*u) R = nativeF*u) :
    previousResidues17.contains (u % 17) = true := by
  have hd := Nat.gcd_dvd_right (nativeF*u) R
  rw [hSupport] at hd
  have hu := unit_of_stock_divisor hd (p := 17) (by rw [hR]; decide +kernel)
  exact gate17_of_equations_unit h he hu

/-- Both original Boolean gate checks follow from the original arithmetic and stock support. -/
theorem native_both_late_gates {R G N H sigma A x k T L M : Nat}
    (h17 : RawResidues17 N H sigma A)
    (h19 : D13Gate19.RawResidues G N H sigma A)
    (he : Equations nativeF G N H sigma A (firstU + stepU*x) k T L M)
    (hR : R % 17 = stockResidue17)
    (hSupport : Nat.gcd (nativeF*(firstU + stepU*x)) R = nativeF*(firstU + stepU*x)) :
    gatesAt [(17, previousResidues17), (19, previousResidues19)] firstU stepU x = true :=
  native_late_gates_of_equations h19 he (gate17_of_original_equations h17 he hR hSupport)

private theorem physical_mod (x m : Nat) (hm : m ∣ stepU) :
    nativeF*(firstU + stepU*x) % m = nativeF*firstU % m := by
  obtain ⟨d, hd⟩ := hm
  have he : nativeF*(firstU + stepU*x) = nativeF*firstU + m*(nativeF*(d*x)) := by
    rw [Nat.mul_add, hd]
    ac_rfl
  rw [he, Nat.add_mul_mod_self_left]

/-- Exact sign and root of every physical exponent in the pinned j=10 phase-1 row. -/
theorem native_signed_exponent (x : Nat) :
    stepU = 32*3^21 ∧
    nativeF*(firstU + stepU*x) % stepU = signedExponent ∧
    nativeF*(firstU + stepU*x) % 96 = 1 ∧
    nativeF*(firstU + stepU*x) % exponentModulus = signedRoot := by
  refine ⟨by decide +kernel, ?_, ?_, ?_⟩
  · rw [physical_mod x stepU (Nat.dvd_refl _)]
    decide +kernel
  · rw [physical_mod x 96 (by decide +kernel)]
    decide +kernel
  · rw [physical_mod x exponentModulus (by decide +kernel)]
    decide +kernel

theorem native_signed_root_check :
    signedRoot*signedRoot % exponentModulus = signedSquare ∧
    ((13*phaseH)^2*signedSquare + 3^20) % exponentModulus = phaseSigma := by
  decide +kernel

end D13Gate17
