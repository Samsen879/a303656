import Height
import LiteralD13Anchor

namespace LiteralD13Height

open D13Height
open LiteralD13Anchor (U a b d e target heightFloor)
open LiteralU (B C)

set_option maxRecDepth 25000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def A : Nat := (B-C)/2
def R : Nat := 169*d^2+e^2
def V : Nat := rootCandidate (2*B^2+25) 146417
def W : Nat := 26*V-R
def D : Nat := rootCandidate (delta A W) 146420
def lo : Nat := rootCandidate ((W-D-1)/338) 73205
def hi : Nat := rootCandidate ((W+D)/338) 73207

theorem ceiling : SquareFloor (2*B^2+25) V := by
  unfold SquareFloor
  decide +kernel

theorem guard : 0 < A ∧ 26*B < R+26*A ∧ R+26*A ≤ 26*V := by
  decide +kernel

theorem disc_root : SquareFloor (delta A W) D := by
  unfold SquareFloor
  decide +kernel

theorem lower_root : SquareFloor ((W-D-1)/338) lo := by
  unfold SquareFloor
  decide +kernel

theorem upper_root : SquareFloor ((W+D)/338) hi := by
  unfold SquareFloor
  decide +kernel

theorem endpoint_receipt : (lo+1)%2^32 = 3776682075 ∧ hi%2^32 = 2298350228 := by
  decide +kernel

/-- Every compatible natural trace is equivalent to the exact fixed-d interval. -/
theorem fixed_d_height (a' b' u' : Nat) (ap : 0 < a')
    (products : a'*b' = A) (trace : 26*u' = 169*a'^2+b'^2+R) :
    (25+B^2 < 25+u'^2 ∧ 25+u'^2 ≤ 2*(25+B^2)) ↔ lo+1 ≤ a' ∧ a' ≤ hi :=
  exact_height a' b' A B R u' V W D lo hi ap guard.1 products trace
    guard.2.1 guard.2.2 ceiling rfl disc_root lower_root upper_root

theorem actual_anchor_inside : lo+1 ≤ a ∧ a ≤ hi := by
  obtain ⟨_, _, ap, _, _, _, left, _, _, _⟩ := LiteralD13Anchor.integer_inputs
  have prod2 : 2*a*b = B-C := by
    apply Int.natCast_inj.mp
    simpa only [Int.natCast_mul, Int.natCast_sub LiteralU.signed_subtractions.1] using left
  have prod : a*b = A := by
    unfold A
    rw [← prod2, show 2*a*b = (a*b)*2 by ac_rfl,
      Nat.mul_div_left _ (by decide : 0 < (2 : Nat))]
  have t : 26*U = 169*a^2+b^2+R := by
    apply Int.natCast_inj.mp
    simp only [R, Int.natCast_add, Int.natCast_mul, Int.natCast_pow,
      LiteralD13Anchor.u_cast]
    have q := LiteralD13Anchor.gaussian.2.2.2.2
    omega
  exact (fixed_d_height a b U ap prod t).mp
    ⟨LiteralD13Anchor.physical.2.1, LiteralD13Anchor.physical.2.2.1⟩

def inQuartic (v : Nat) : Prop := 169*v^4+A^2 ≤ W*v^2

/-- Sharp on integer coordinates before checking a divisor or the original join. -/
theorem four_corners :
    ¬ inQuartic lo ∧ inQuartic (lo+1) ∧ inQuartic hi ∧ ¬ inQuartic (hi+1) := by
  have hW : 26*A ≤ W := by unfold W; have t := guard.2.2; omega
  have clip (x : Nat) : inQuartic x ↔ lo+1 ≤ x ∧ x ≤ hi :=
    quartic_interval x A W D lo hi guard.1 hW disc_root lower_root upper_root
  have order := Nat.le_trans actual_anchor_inside.1 actual_anchor_inside.2
  simp only [clip]
  omega

end LiteralD13Height

#print axioms LiteralD13Height.disc_root
#print axioms LiteralD13Height.lower_root
#print axioms LiteralD13Height.endpoint_receipt
#print axioms LiteralD13Height.actual_anchor_inside
#print axioms LiteralD13Height.four_corners
