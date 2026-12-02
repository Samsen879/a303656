import CurveCount
import CertSoundCore

namespace D13TopCert

open D13StockSplit

/-- Semantic realization on the exact canonical curve points. Only
agreement at the checked annihilator is required. -/
structure CurveRealization (r : Row) (inverses : List Nat) (p : Nat) where
  multiples : Nat → Point
  zero : multiples 0 = none
  one : multiples 1 = reducePoint p (some (r.x,r.y))
  cancelShift : ∀ i j, multiples (i+j) = multiples i ↔ multiples j = none
  onCurve : ∀ k, IsCurvePoint p (r.a%p) (r.b%p) (multiples k)
  agreesAtInfinity :
    affineMul (Nat.log2 r.q+2) p (r.a%p) r.q
      (reducePoint p (some (r.x,r.y))) (inverses.map (·%p)) = some (none,[]) →
    multiples r.q = none

/-- Only prime divisors relevant to the contradiction need a model. -/
def RealizesReducedCurves : Prop :=
  ∀ (r : Row) (inverses : List Nat) (p : Nat),
    PrimeBlock p → p∣r.n → p < r.rootBound^2+1 → ReducedRow r inverses p →
    Nonempty (CurveRealization r inverses p)

/-- Upper half of Hasse, stated on the exact canonical enumeration.
Natural subtraction makes this upper-bound form automatic below p+1. -/
def HasseUpper : Prop :=
  ∀ p a b : Nat, PrimeBlock p → p.Coprime 6 →
    (4*a^3+27*b^2)%p ≠ 0 →
    let excess := (curvePoints p a b).length - (p+1)
    excess*excess ≤ 4*p

theorem realized_order_le_count {r : Row} {inverses : List Nat} {p : Nat}
    (pPos : 0 < p) (hQ : PrimeBlock r.q) (red : ReducedRow r inverses p)
    (model : CurveRealization r inverses p) :
    r.q ≤ (curvePoints p (r.a%p) (r.b%p)).length := by
  refine order_le_of_cover model.multiples none _ model.zero model.cancelShift
    (model.one ▸ red.pointAffine) hQ.2 (model.agreesAtInfinity red.scalarInfinity) ?_
  intro k _
  exact (mem_curvePoints_iff pPos _).mpr (model.onCurve k)

/-- The original bundled entailment follows from two independent semantics:
realization of group multiples and the upper point-count bound. -/
theorem transfer_from_separate_contracts
    (realize : RealizesReducedCurves) (hasse : HasseUpper) : AffineHasseTransfer := by
  intro r inverses p hc hq hp hDiv hSmall
  have hPos : 0 < p := by have := hp.1; omega
  have reduced := checked_row_reduces hDiv hp.1 hc
  obtain ⟨model⟩ := realize r inverses p hp hDiv hSmall reduced
  have hOrder := realized_order_le_count hPos hq reduced model
  have hExcess := hasse p (r.a%p) (r.b%p) hp reduced.charCoprime reduced.discriminantNonzero
  have hSquare : p ≤ r.rootBound*r.rootBound := by
    rw [Nat.pow_two] at hSmall
    omega
  exact Nat.le_trans hOrder (count_le_from_squared_excess hSquare hExcess)

end D13TopCert
