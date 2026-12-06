import Kernel
import NativeData

namespace D13Gate19

open RouteKernel

/-- The five reduced raw inputs are extracted from the archived source outside Lean. -/
def RawResidues (G N H sigma A : Nat) : Prop :=
  G % 19 = rawG ∧ N % 19 = rawN ∧ H % 19 = rawH ∧
    sigma % 19 = rawSigma ∧ A % 19 = rawA

theorem native_gate19_coefficients {G N H sigma A : Nat} (h : RawResidues G N H sigma A) :
    Coefficients gate19 nativeF inverseF19 G N H sigma A := by
  obtain ⟨hG, hN, hH, hs, hA⟩ := h
  constructor
  · decide +kernel
  · decide +kernel
  · change 5 = G*N*inverseF19 % 19
    rw [Nat.mul_mod (G*N) inverseF19 19, Nat.mul_mod G N 19, hG, hN]
    decide +kernel
  · change 12 = 13*H*nativeF % 19
    rw [Nat.mul_mod (13*H) nativeF 19, Nat.mul_mod 13 H 19, hH]
    decide +kernel
  · exact hs.symm
  · change 8 = (sigma+52*A) % 19
    rw [Nat.add_mod sigma (52*A) 19, Nat.mul_mod 52 A 19, hs, hA]
    decide +kernel

theorem native_gate19_inverses : gate19.checkInverses = true := by decide +kernel

theorem native_gate19_entries :
    ∀ r : Fin 19, r.val ≠ 0 → ∃ inv : Fin 19, (r.val, inv.val) ∈ gate19.entries := by
  decide +kernel

/-- The pinned reduced coefficients and the exact original height and square equations
suffice for the modulo-19 part of the original (1,1) candidate classification. -/
theorem native_gate19_of_original_equations {G N H sigma A u k T L M : Nat}
    (h : RawResidues G N H sigma A)
    (he : Equations nativeF G N H sigma A u k T L M) :
    u % 19 ∈ gate19.residues := by
  have hnonzero : u % 19 ≠ 0 := by
    intro hu
    have hn : N % 19 = 0 := by
      rw [← he.quotient, Nat.mul_mod k (nativeF*u) 19, Nat.mul_mod nativeF u 19, hu,
        Nat.mul_zero, Nat.zero_mod, Nat.mul_zero, Nat.zero_mod]
    have : N % 19 = 1 := h.2.1
    omega
  obtain ⟨inv, hi⟩ := native_gate19_entries ⟨u % 19, Nat.mod_lt u (by decide)⟩ hnonzero
  exact accepts_of_equations (native_gate19_coefficients h) native_gate19_inverses hi he

theorem native_gate19_matches_previous :
    gate19.residues = previousResidues19 := by decide +kernel

/-- The result in the exact progression and residue list used by the prior composition. -/
theorem native_progression_passes19 {G N H sigma A x k T L M : Nat}
    (h : RawResidues G N H sigma A)
    (he : Equations nativeF G N H sigma A (firstU + stepU*x) k T L M) :
    previousResidues19.contains ((firstU + stepU*x) % 19) = true := by
  apply List.contains_iff_mem.mpr
  rw [← native_gate19_matches_previous]
  exact native_gate19_of_original_equations h he

/-- The previous two-gate premise follows after supplying only its modulo-17 part. -/
theorem native_late_gates_of_equations {G N H sigma A x k T L M : Nat}
    (h : RawResidues G N H sigma A)
    (he : Equations nativeF G N H sigma A (firstU + stepU*x) k T L M)
    (h17 : previousResidues17.contains ((firstU + stepU*x) % 17) = true) :
    gatesAt [(17, previousResidues17), (19, previousResidues19)] firstU stepU x = true := by
  simpa [gatesAt] using And.intro h17 (native_progression_passes19 h he)

end D13Gate19
