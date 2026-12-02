import Charts

namespace EvenHalfGap

def point (s : Int) (p : SignedPair) : Int := s+p.u.norm

def lowerShift (s J : Int) : Int := s+4*J

theorem point_excess {J : Int} (s : Int) (p : Gap J) :
    point s p.val-lowerShift s J=p.val.v.norm := by
  have h := p.property
  unfold point lowerShift SignedPair.gap at *
  omega

theorem point_ge_lower {J : Int} (s : Int) (p : Gap J) :
    lowerShift s J ≤ point s p.val := by
  have h := point_excess s p
  have nn := p.val.v.norm_nonnegative
  omega

theorem point_lower_iff {J : Int} (s : Int) (p : Gap J) :
    point s p.val=lowerShift s J ↔ p.val.v=zeroVec := by
  rw [← Vec.norm_zero,← point_excess s p]
  omega

theorem even_frob {J : Int} (s : Int) (p : EvenVectors J) :
    (evenForward p).val.frob=point s p.val-(s+2*J) := by
  have h := p.val.sumDiff.toEvenMatrix.even_squares
  rw [SumDiff.even_after _ p.property.2,p.val.squares_sumDiff] at h
  have gap := p.property.1
  change p.val.sumDiff.toEvenMatrix.frob=_
  unfold point SignedPair.gap at *
  omega

theorem odd_frob {J : Int} (s : Int) (p : OddVectors J) :
    (oddForward p).val.frob=2*(point s p.val-(s+2*J)) := by
  have h := p.val.sumDiff.toMatrix.squares_sumDiff
  rw [SumDiff.sumDiff_toMatrix _ p.property.2,p.val.squares_sumDiff] at h
  have gap := p.property.1
  change p.val.sumDiff.toMatrix.frob=_
  unfold point SignedPair.gap at *
  omega

theorem even_endpoint {J : Int} (s : Int) (p : EvenVectors J) :
    (evenForward p).val.frob-2*(evenForward p).val.det=point s p.val-lowerShift s J := by
  rw [even_frob s p,(evenForward p).property]
  unfold lowerShift
  omega

theorem odd_endpoint {J : Int} (s : Int) (p : OddVectors J) :
    (oddForward p).val.frob-2*(oddForward p).val.det=2*(point s p.val-lowerShift s J) := by
  rw [odd_frob s p,(oddForward p).property.1]
  unfold lowerShift
  omega

/-- For positive Q, these are the strict lower and closed upper cuts at L/Q and U/Q. -/
theorem even_window {J : Int} (s L U Q : Int) (p : EvenVectors J) :
    (L<Q*point s p.val ∧ Q*point s p.val≤U) ↔
      L-Q*(s+2*J)<Q*(evenForward p).val.frob ∧ Q*(evenForward p).val.frob≤U-Q*(s+2*J) := by
  rw [even_frob s p,Int.mul_sub]
  omega

theorem odd_window {J : Int} (s L U Q : Int) (p : OddVectors J) :
    (L<Q*point s p.val ∧ Q*point s p.val≤U) ↔
      2*(L-Q*(s+2*J))<Q*(oddForward p).val.frob ∧ Q*(oddForward p).val.frob≤2*(U-Q*(s+2*J)) := by
  have scale : Q*(oddForward p).val.frob = 2*(Q*point s p.val-Q*(s+2*J)) := by
    rw [odd_frob s p,Int.mul_left_comm Q 2,Int.mul_sub]
  rw [scale]
  omega

theorem even_residue {J : Int} (s j : Int) (p : EvenVectors J) :
    (evenForward p).val.frob%3=(j-s-2*J)%3 ↔ (point s p.val)%3=j%3 := by
  rw [even_frob s p]
  omega

theorem odd_residue {J : Int} (s j : Int) (p : OddVectors J) :
    (oddForward p).val.frob%3=(2*(j-s-2*J))%3 ↔ (point s p.val)%3=j%3 := by
  rw [odd_frob s p]
  omega

private theorem square_mod_four (x : Int) : (x*x)%4=x%2 := by
  have h : x%4=0 ∨ x%4=1 ∨ x%4=2 ∨ x%4=3 := by omega
  rw [Int.mul_emod x x 4]
  rcases h with h | h | h | h <;> rw [h] <;> omega

theorem Matrix.support_frob_mod4 (m : Matrix) (h : m.sameSupport) : m.frob%4=2 := by
  have a := square_mod_four m.a
  have b := square_mod_four m.b
  have c := square_mod_four m.c
  have d := square_mod_four m.d
  unfold Matrix.frob
  rcases h with ⟨ha,hb,hc,hd⟩ | ⟨ha,hb,hc,hd⟩ <;> omega

theorem odd_lower_absent {J : Int} (s : Int) (p : OddVectors J) :
    point s p.val≠lowerShift s J := by
  have e := odd_endpoint s p
  rw [(oddForward p).property.1] at e
  have f := (oddForward p).val.support_frob_mod4 (oddForward p).property.2
  omega

end EvenHalfGap
