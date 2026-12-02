import ArchivedData

namespace D13TopCert

def firstArchivedRow : Row := rows[0]'(by decide +kernel)

theorem first_archived_modulus : firstArchivedRow.n = top := by decide +kernel

/-- Apply the new reduction to the exact archived top row when supplied with
its prior acceptance proof. This declaration performs no archived scan. -/
theorem first_archived_row_reduces {p : Nat} {inverses : List Nat}
    (hp : 1 < p) (hD : p∣top) (ok : checkRow firstArchivedRow inverses = true) :
    ReducedRow firstArchivedRow inverses p :=
  checked_row_reduces (first_archived_modulus.symm ▸ hD) hp ok

theorem tangent_and_chord_controls :
    affineStep 35 1 (some (0,1)) (some (0,1)) [18] = some (some (9,12),[]) ∧
    affineStep 5 1 (some (0,1)) (some (0,1)) [3] = some (some (4,2),[]) ∧
    affineStep 35 1 (some (0,1)) (some (9,12)) [4] = some (some (2,16),[]) ∧
    affineStep 5 1 (some (0,1)) (some (4,2)) [4] = some (some (2,1),[]) := by
  decide +kernel

theorem vertical_and_infinity_preserve_suffix :
    affineStep 35 1 (some (0,1)) (some (0,34)) [31] = some (none,[31]) ∧
    affineStep 5 1 (some (0,1)) (some (0,4)) [1] = some (none,[1]) ∧
    affineStep 35 1 none (some (0,1)) [31] = some (some (0,1),[31]) ∧
    affineStep 5 1 none (some (0,1)) [1] = some (some (0,1),[1]) := by
  decide +kernel

theorem synthetic_scalar_control :
    affineMul 4 35 1 3 (some (0,1)) [18,31] = some (some (2,16),[]) ∧
    affineMul 4 5 1 3 (some (0,1)) [3,1] = some (some (2,1),[]) := by
  have h : affineMul 4 35 1 3 (some (0,1)) [18,31] = some (some (2,16),[]) := by
    decide +kernel
  have hs : Canonical 35 (some (0,1)) := ⟨by decide, by decide⟩
  exact ⟨h, (checked_mul_reduces (p := 5) (by decide) (by decide) hs h).2⟩

theorem wrong_inverse_rejected :
    affineStep 35 1 (some (0,1)) (some (0,1)) [19] = none := by
  decide +kernel

/-- The two points lie on the nonsingular curve modulo 35. Their chord
denominator collapses modulo 5, so the larger-modulus step must fail. -/
theorem nonunit_chord_mutation :
    AffineOnCurve 35 10 1 0 1 ∧ AffineOnCurve 35 10 1 5 6 ∧
    Nat.gcd (4*10^3+27) 35 = 1 ∧
    affineStep 35 10 (some (0,1)) (some (5,6)) [7] = none ∧
    reducePoint 5 (some (0,1)) = reducePoint 5 (some (5,6)) ∧
    affineStep 5 0 (some (0,1)) (some (0,1)) [3] = some (some (0,4),[]) := by
  unfold AffineOnCurve
  decide +kernel

/-- A nonunit tangent can collapse to the vertical branch. -/
theorem nonunit_tangent_mutation :
    AffineOnCurve 35 1 25 0 5 ∧ Nat.gcd (4+27*25^2) 35 = 1 ∧
    affineStep 35 1 (some (0,5)) (some (0,5)) [7] = none ∧
    affineStep 5 1 (some (0,0)) (some (0,0)) [2] = some (none,[2]) := by
  unfold AffineOnCurve
  decide +kernel

theorem bounded_cyclic_order_control (k : Nat) : k%5 = 0 ↔ 5∣k := by
  have hPrime : ∀ d, d∣(5 : Nat) → d=1 ∨ d=5 := by
    have trial : ∀ d : Fin 6, d.val∣(5 : Nat) → d.val=1 ∨ d.val=5 := by decide +kernel
    intro d hd
    have h := Nat.le_of_dvd (by decide : 0 < (5 : Nat)) hd
    exact trial ⟨d, by omega⟩ hd
  exact prime_annihilator_exact (fun j => j%5) 0 (by decide)
    (fun a b hb => by
      change b%5 = 0 at hb
      change (a+b)%5 = a%5
      rw [Nat.add_mod, hb, Nat.add_zero, Nat.mod_mod])
    (by decide) hPrime (by decide) k

end D13TopCert
