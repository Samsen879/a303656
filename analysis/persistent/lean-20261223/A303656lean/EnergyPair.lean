module

public import A303656lean.FiveSum

/-! The summand of the native two-axis energy on a single ordered pair. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

/-- The primes of the product of the two same-axis gcds are among the
primes of the common lower period. Containment need not be equality. -/
theorem Grid.shared_support (A B : Grid) (k : ℕ) :
    (A.shared B k).size.primeFactors ⊆ ((A.remD k).gcd (B.remD k)).primeFactors := by
  rw [Nat.primeFactors_gcd (A.remD_pos k).ne' (B.remD_pos k).ne', remD, remD, primes_D,primes_D]
  exact subset_inter ((common_left ..).primes_subset) ((common_right ..).primes_subset)

namespace Energy

def height (A : Grid) (d e : ℕ) : ℝ :=
  min (d * (A.H : ℝ) / A.h) (e * (A.H : ℝ) / A.g)

theorem height_nonneg (A : Grid) (d e : ℕ) : 0 ≤ height A d e := by
  unfold height
  exact le_min (by positivity) (by positivity)

theorem le_height (A : Grid) (d e : ℕ) (z : ℝ) :
    z ≤ height A d e ↔ z * A.h ≤ d * (A.H : ℝ) ∧ z * A.g ≤ e * (A.H : ℝ) := by
  rw [height,le_min_iff,le_div_iff₀ A.real_h,le_div_iff₀ A.real_g]

/-- The order cell's coefficient before divisibility and threshold restrictions. -/
def price (A : Grid) (c : Grid → ℝ) (k : ℕ) := I (A.remD k) * c A / A.H

def cost (A : Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :=
  price A c k * bit (a*d ∣ (A.low k).h ∧ b*e ∣ (A.low k).g ∧ f ∣ A.remD k)

def overlap (A B : Grid) (d e : ℕ) := min (height A d e) (height B d e)

def packet (A B : Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :=
  coeff d e a b f *
    (cost A c k d e a b f * cost B c k d e a b f * overlap A B d e)

theorem cost_pair (A B : Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :
    packet A B c k d e a b f = coeff d e a b f *
      ((price A c k * price B c k * overlap A B d e) *
        bit (a*d ∣ (A.shared B k).h) * bit (b*e ∣ (A.shared B k).g) *
        bit (f ∣ (A.remD k).gcd (B.remD k))) := by
  simp only [packet,cost,shared,common,Nat.dvd_gcd_iff,bit_and]
  ring

theorem recover (A B : Grid) (c : Grid → ℝ) (k : ℕ) :
    price A c k * price B c k * overlap A B (A.shared B k).h (A.shared B k).g /
      I ((A.remD k).gcd (B.remD k)) = c A * c B * A.core B k := by
  have e : overlap A B (A.shared B k).h (A.shared B k).g = A.numerator B k := rfl
  rw [e,price,price,core,I_lcm (A.remD_pos k).ne' (B.remD_pos k).ne',Grid.star]
  ring

theorem signed_pair {A B : Grid} {M : ℕ} (ha : A.D ≤ M) (c : Grid → ℝ) (k : ℕ) :
    sum5 M (packet A B c k) = c A * c B * A.core B k := by
  have hl := (A.remD_le k).trans ha
  have hu : (A.shared B k).h ∈ upto M := mem_upto.mpr
    ⟨(A.shared B k).hpos,(Nat.le_of_dvd (A.low k).hpos
      ((A.low k).common_left (B.low k)).1).trans ((A.low k).h_le_D.trans hl)⟩
  have hv : (A.shared B k).g ∈ upto M := mem_upto.mpr
    ⟨(A.shared B k).gpos,(Nat.le_of_dvd (A.low k).gpos
      ((A.low k).common_left (B.low k)).2).trans ((A.low k).g_le_D.trans hl)⟩
  have hr : (A.remD k).gcd (B.remD k) ∈ upto M := mem_upto.mpr
    ⟨Nat.gcd_pos_of_pos_left _ (A.remD_pos k),
      (Nat.le_of_dvd (A.remD_pos k) (Nat.gcd_dvd_left ..)).trans hl⟩
  have hc := collapse hu hv hr (A.shared_support B k)
    (fun d e => price A c k * price B c k * overlap A B d e)
  refine Eq.trans ?_ (hc.trans (recover A B c k))
  apply congrArg (sum5 M)
  exact funext fun d => funext fun e => funext fun a => funext fun b =>
    funext fun f => cost_pair A B c k d e a b f

end Energy

end AC
