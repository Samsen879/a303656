import ReceiverTable

namespace DepthOne

open ReceiverTable

/-- The prime step is explicit. No inference of primality is made here. -/
def PrimeSquareCancel (p : Int) : Prop := ∀ z : Int, p ∣ z*z → p ∣ z

def trace (g h e k : Int) : Int := g*k-h*e

/-- Cancel one p, use only the inverse of w, and cancel the second p
after extracting the exact quotient witness. -/
theorem normalized_quotient {p w e N N0 k i : Int}
    (hp : p ≠ 0) (he : e = p*w) (hN : N = e*k)
    (hN0 : N = (p*p)*N0) (hi : Inverse p w i) :
    ∃ k0 : Int, k = p*k0 ∧ N0 = w*k0 := by
  have hq : p*N0 = w*k := by
    apply Int.eq_of_mul_eq_mul_left hp
    calc
      p*(p*N0) = N := by rw [hN0, Int.mul_assoc]
      _ = p*(w*k) := by rw [hN, he, Int.mul_assoc]
  have hc := quotient_congr hq hi
  unfold Congruent at hc
  rw [Int.mul_assoc, Int.mul_emod_right] at hc
  obtain ⟨k0, hk⟩ := Int.dvd_of_emod_eq_zero hc.symm
  refine ⟨k0, hk, Int.eq_of_mul_eq_mul_left hp ?_⟩
  rw [hq, hk]
  ac_rfl

theorem trace_factor {p w e g h k k0 : Int} (he : e = p*w) (hk : k = p*k0) :
    trace g h e k = p*(g*k0-h*w) := by
  rw [trace, he, hk, Int.mul_sub]
  congr 1 <;> ac_rfl

theorem normalized_trace_congr {p w N0 k0 g h i : Int}
    (hq : N0 = w*k0) (hi : Inverse p w i) :
    Congruent p (tableTrace ⟨g*N0, h, 0, 0⟩ w i) (g*k0-h*w) := by
  have hk := quotient_congr hq hi
  unfold Congruent at hk ⊢
  change (g*N0*i-h*w)%p = (g*k0-h*w)%p
  rw [Int.mul_assoc g N0 i, Int.sub_emod (g*(N0*i)) (h*w), Int.sub_emod (g*k0) (h*w),
      Int.mul_emod g (N0*i), Int.mul_emod g k0, hk]

theorem divided_trace_congr {p w e N N0 k i g h : Int}
    (hp : p ≠ 0) (he : e = p*w) (hN : N = e*k)
    (hN0 : N = (p*p)*N0) (hi : Inverse p w i) :
    Congruent p (trace g h e k/p) (tableTrace ⟨g*N0,h,0,0⟩ w i) := by
  obtain ⟨k0,hk,hq⟩ := normalized_quotient hp he hN hN0 hi
  rw [trace_factor he hk, Int.mul_ediv_cancel_left _ hp]
  exact (normalized_trace_congr hq hi).symm

theorem scaled_radicand {p c C t T : Int} (hC : C = (p*p)*c) (hT : T = p*t) :
    radicand C T = (p*p)*radicand c t := by
  simp only [radicand, hC, hT, Int.mul_sub]
  congr 1
  ac_rfl

private theorem upper_constant_exact {p C : Int} (hC : (p*p) ∣ C) :
    C = (p*p)*(C/(p*p)) := by
  rw [Int.mul_comm (p*p)]
  exact (Int.ediv_mul_cancel hC).symm

theorem divided_upper_exact {p C t T : Int} (hp : p ≠ 0)
    (hC : (p*p) ∣ C) (hT : T = p*t) :
    radicand C T/(p*p) = radicand (C/(p*p)) t := by
  rw [scaled_radicand (upper_constant_exact hC) hT,
    Int.mul_ediv_cancel_left _ (Int.mul_ne_zero hp hp)]

theorem square_of_scaled_square {p z a : Int} (hp : p ≠ 0) (hc : PrimeSquareCancel p)
    (hz : z*z = (p*p)*a) : ∃ v : Int, z = p*v ∧ v*v = a := by
  have hd : p ∣ z*z := ⟨p*a, by rw [hz, Int.mul_assoc]⟩
  obtain ⟨v, hv⟩ := hc z hd
  refine ⟨v, hv, Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero hp hp) ?_⟩
  rw [← hz, hv]
  ac_rfl

private theorem radicand_congr {p c t T : Int} (h : Congruent p t T) :
    Congruent p (radicand c t) (radicand c T) := by
  unfold Congruent at h ⊢
  unfold radicand
  rw [Int.sub_emod c (t*t), Int.sub_emod c (T*T), Int.mul_emod t t, Int.mul_emod T T, h]

/-- Only the upper radicand is normalized. The lower residue stays sigma. -/
def predictedUpper (g N0 h C p w i : Int) : Int :=
  radicand (C/(p*p)) (tableTrace ⟨g*N0,h,0,0⟩ w i)

theorem depth_one_residues {p w e N N0 k i g h sigma C : Int}
    (hp : p ≠ 0) (he : e = p*w) (hN : N = e*k)
    (hN0 : N = (p*p)*N0) (hi : Inverse p w i) (hC : (p*p) ∣ C) :
    (p ∣ k) ∧ (p ∣ trace g h e k) ∧
    Congruent p (radicand sigma (trace g h e k)) sigma ∧
    Congruent p (radicand C (trace g h e k)/(p*p)) (predictedUpper g N0 h C p w i) := by
  obtain ⟨k0,hk,hq⟩ := normalized_quotient hp he hN hN0 hi
  have ht := trace_factor (g := g) (h := h) he hk
  refine ⟨⟨k0,hk⟩, ⟨g*k0-h*w,ht⟩, ?_, ?_⟩
  · apply (radicand_congr (T := 0) ?_).trans
    · simp [radicand]
    · unfold Congruent
      rw [ht, Int.mul_emod_right, Int.zero_emod]
  · rw [divided_upper_exact hp hC ht, predictedUpper]
    exact radicand_congr (normalized_trace_congr hq hi).symm

/-- Actual square witnesses imply the two depth-one square residues.
The inverse applies to w, and the upper witness is divided by p. -/
theorem actual_squares_gate {p w e N N0 k i g h sigma C L M : Int}
    (hp : p ≠ 0) (he : e = p*w) (hN : N = e*k)
    (hN0 : N = (p*p)*N0) (hi : Inverse p w i) (hC : (p*p) ∣ C)
    (hc : PrimeSquareCancel p)
    (hL : L*L = radicand sigma (trace g h e k))
    (hM : M*M = radicand C (trace g h e k)) :
    SquareMod p sigma ∧ SquareMod p (predictedUpper g N0 h C p w i) := by
  obtain ⟨_,⟨t,ht⟩,hl,hu⟩ := depth_one_residues (g := g) (h := h) (sigma := sigma)
    hp he hN hN0 hi hC
  have hm : M*M = (p*p)*radicand (C/(p*p)) t :=
    hM.trans (scaled_radicand (upper_constant_exact hC) ht)
  obtain ⟨v,_,hv⟩ := square_of_scaled_square hp hc hm
  have hv' : v*v = radicand C (trace g h e k)/(p*p) :=
    hv.trans (divided_upper_exact hp hC ht).symm
  exact ⟨⟨L,(congrArg (· % p) hL).trans hl⟩, ⟨v,(congrArg (· % p) hv').trans hu⟩⟩

end DepthOne
