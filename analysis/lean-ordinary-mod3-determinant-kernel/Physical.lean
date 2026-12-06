import Determinant

namespace Mod3Twist

def lowerShift (s H : Int) : Int := s + 2*H

def point {H : Int} (s : Int) (p : Gap H) : Int := s + p.val.u.norm

theorem point_at_lower {H : Int} (s : Int) (p : Gap H) :
    point s p - lowerShift s H = p.val.v.norm := by
  have h := p.property
  unfold SignedPair.gap at h
  unfold point lowerShift
  omega

theorem point_ge_lower {H : Int} (s : Int) (p : Gap H) : lowerShift s H ≤ point s p := by
  have h := point_at_lower s p
  have nn := p.val.v.norm_nonnegative
  omega

theorem physical_frob {H : Int} (odd : H%2=1) (s : Int) (p : Gap H) :
    (forward odd p).val.frob = 2*(point s p - s - H) := by
  have h := point_at_lower s p
  rw [frobenius odd p, ← h]
  unfold point lowerShift
  omega

theorem recovered_point {H : Int} (odd : H%2=1) (s : Int) (m : Determinant H) :
    point s (inverse m) = s+H+m.val.frob/2 := by
  have h := physical_frob odd s (inverse m)
  rw [forward_inverse odd m] at h
  omega

theorem frob_excess {H : Int} (odd : H%2=1) (s : Int) (p : Gap H) :
    (forward odd p).val.frob - 2*H = 2*(point s p - lowerShift s H) := by
  rw [physical_frob odd s p]
  unfold lowerShift
  omega

theorem lower_endpoint {H : Int} (odd : H%2=1) (s : Int) (p : Gap H) :
    (forward odd p).val.frob = 2*H ↔ point s p = lowerShift s H := by
  have h := frob_excess odd s p
  omega

theorem lower_endpoint_zero {H : Int} (s : Int) (p : Gap H) :
    point s p = lowerShift s H ↔ p.val.v = zeroVec := by
  rw [← Vec.norm_zero, ← point_at_lower s p]
  omega

theorem physical_residue {H : Int} (odd : H%2=1) (s j : Int) (p : Gap H) :
    (forward odd p).val.frob%3 = (2*(j-s-H))%3 ↔ (point s p)%3 = j%3 := by
  rw [physical_frob odd s p]
  omega

/-- This is the numerator of the squared radius at the cut Q/D, D positive. -/
def radiusNumerator (s H Q D : Int) : Int := 2*(Q-D*(s+H))

theorem radius_excess (s H Q D : Int) :
    radiusNumerator s H Q D - 2*(D*H) = 2*(Q-D*lowerShift s H) := by
  unfold radiusNumerator lowerShift
  rw [Int.mul_add D s H, Int.mul_add D s (2*H), ← Int.mul_assoc D 2 H,
    Int.mul_comm D 2,Int.mul_assoc]
  omega

private theorem mul_frob {H : Int} (odd : H%2=1) (s D : Int) (p : Gap H) :
    D*(forward odd p).val.frob = 2*(D*point s p-D*(s+H)) := by
  rw [physical_frob odd s p,Int.mul_left_comm D 2, Int.sub_sub, Int.mul_sub]

theorem upper_cut {H : Int} (odd : H%2=1) (s Q D : Int) (p : Gap H) :
    D*point s p ≤ Q ↔ D*(forward odd p).val.frob ≤ radiusNumerator s H Q D := by
  rw [mul_frob odd s D p]
  unfold radiusNumerator
  omega

theorem open_closed_cut {H : Int} (odd : H%2=1) (s Q D : Int) (p : Gap H) :
    (Q < D*point s p ∧ D*point s p ≤ 2*Q) ↔
      radiusNumerator s H Q D < D*(forward odd p).val.frob ∧
        D*(forward odd p).val.frob ≤ radiusNumerator s H (2*Q) D := by
  rw [mul_frob odd s D p]
  unfold radiusNumerator
  omega

theorem clipped_radius (s H Q D : Int) :
    max 0 (radiusNumerator s H Q D-2*(D*H)) = 2*max 0 (Q-D*lowerShift s H) := by
  rw [radius_excess]
  by_cases h : 0 ≤ Q-D*lowerShift s H
  · rw [Int.max_eq_right (show 0 ≤ 2*(Q-D*lowerShift s H) by omega),Int.max_eq_right h]
  · rw [Int.max_eq_left (show 2*(Q-D*lowerShift s H) ≤ 0 by omega),
      Int.max_eq_left (show Q-D*lowerShift s H ≤ 0 by omega)]
    decide

/-- After dividing by D the right side is twice the clipped physical length. -/
theorem clipped_physical_length (s H Q D : Int) :
    max 0 (radiusNumerator s H (2*Q) D-2*(D*H)) -
        max 0 (radiusNumerator s H Q D-2*(D*H)) =
      2*(max 0 (2*Q-D*lowerShift s H)-max 0 (Q-D*lowerShift s H)) := by
  rw [clipped_radius,clipped_radius,Int.mul_sub]

end Mod3Twist
