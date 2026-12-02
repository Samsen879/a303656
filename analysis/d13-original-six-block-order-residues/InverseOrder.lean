import BinaryCertificate
import Fermat

namespace PrimewiseOrder

structure InverseReduction where
  prime : Nat
  power : PowerRow
  inverse : Nat

structure BlockOrderRow where
  id : Nat
  order : Nat
  factors : List Nat
  full : PowerRow
  reductions : List InverseReduction

def checkInverseReduction (m k : Nat) (r : InverseReduction) : Bool :=
  checkPower 3 m (k/r.prime) r.power &&
  (r.inverse < m && (((r.power.residue+(m-1))%m)*r.inverse)%m == 1)

private theorem gcd_one_of_inverse {v m i : Nat} (h : (v*i)%m=1) : Nat.gcd v m=1 := by
  apply Nat.gcd_eq_one_iff.mpr
  intro q hV hM
  have hd := (Nat.dvd_mod_iff hM).mpr (Nat.dvd_mul_right_of_dvd hV i)
  rw [h] at hd
  exact Nat.dvd_one.mp hd

theorem inverse_reduction_sound {m k : Nat} {r : InverseReduction} (hm : 0 < m)
    (h : checkInverseReduction m k r = true) :
    Nat.gcd (3^(k/r.prime)-1) m = 1 := by
  simp only [checkInverseReduction, Bool.and_eq_true_iff, decide_eq_true_eq,beq_iff_eq] at h
  have hh := gcd_one_of_inverse h.2.2
  have hSame : r.power.residue = powMod 3 (k/r.prime) m :=
    (check_power_sound h.1).symm.trans (powMod_exact _ _ _).symm
  rw [hSame, ← normalizedMinusOne, gcd_normalized_minus_one hm (Nat.pow_pos (by decide))] at hh
  exact hh

/-- Reuse the complete prime factor list of the order, and certify each
gcd by a checked modular inverse rather than evaluating a large gcd in Lean. -/
def checkInverseOrder (m : Nat) (r : BlockOrderRow) : Bool :=
  decide (1 < m ∧ 0 < r.order) &&
  checkFactorization r.order r.factors &&
  checkPower 3 m r.order r.full && (r.full.residue == 1) &&
  r.factors.all (fun q => r.reductions.any (fun s => s.prime == q &&
    checkInverseReduction m r.order s))

theorem inverse_order_sound {m p : Nat} {r : BlockOrderRow}
    (h : checkInverseOrder m r = true) (hp : IsPrime p) (hDiv : p∣m) :
    ExactOrder 3 p r.order := by
  simp only [checkInverseOrder, Bool.and_eq_true_iff, decide_eq_true_eq,beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨hm,hk⟩,hFactors⟩,hPow⟩,hFull⟩,hSteps⟩ := h
  refine exact_order_of_stock hk ((check_power_sound hPow).trans hFull) ?_ hp hDiv
  intro q hq hqDiv
  have hqMem := checked_factorization_support hFactors hq hqDiv
  obtain ⟨s,_,hs⟩ := List.any_eq_true.mp (List.all_eq_true.mp hSteps q hqMem)
  obtain ⟨hQ,hStep⟩ := Bool.and_eq_true_iff.mp hs
  rw [←beq_iff_eq.mp hQ]
  exact inverse_reduction_sound (by omega) hStep

/-- Exact order of 3 at a prime implies the original routing residue. -/
theorem prime_residue_of_order {p k : Nat} (hp : IsPrime p) (ho : ExactOrder 3 p k) :
    p%k = 1%k := by
  have hA : ¬p∣3 := by
    intro hd
    have hPow := (ho.2 k).mpr (Nat.dvd_refl k)
    cases k with
    | zero => have := ho.1; omega
    | succ j =>
      rw [Nat.pow_succ, Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_left_of_dvd hd _)] at hPow
      omega
  obtain ⟨t,ht⟩ := (ho.2 (p-1)).mp (fermat_from_prime hp hA)
  have hp' := hp.1
  have hRep : p = 1+k*t := by omega
  rw [hRep,Nat.add_mul_mod_self_left]

end PrimewiseOrder
