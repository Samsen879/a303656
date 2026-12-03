import Std

namespace InertSquareDescent

/-- The sole property needed of the sum of squares modulo p. -/
def Anisotropic (p : Nat) : Prop :=
  ∀ x y : Nat, p ∣ x^2+y^2 → p ∣ x ∧ p ∣ y

def Cancels (p k : Nat) : Prop :=
  ∀ z : Nat, p ∣ k*z → p ∣ z

theorem cancels_of_inverse {p k inv : Nat} (hinv : (k*inv)%p = 1) :
    Cancels p k := by
  intro z hz
  have hzero : ((k*z)*inv)%p = 0 := by
    rw [Nat.mul_mod, Nat.mod_eq_zero_of_dvd hz, Nat.zero_mul, Nat.zero_mod]
  rw [Nat.mul_right_comm k z inv, Nat.mul_mod (k*inv) z p,
      hinv, Nat.one_mul, Nat.mod_mod] at hzero
  exact Nat.dvd_of_mod_eq_zero hzero

theorem cancels_of_prime_product {p k : Nat}
    (primeProduct : ∀ s t : Nat, p ∣ s*t → p ∣ s ∨ p ∣ t) (hk : ¬p ∣ k) :
    Cancels p k := by
  intro z hz
  exact (primeProduct k z hz).resolve_left hk

/-- One exact descent step, independent of any valuation representation. -/
theorem descend {p k u x y : Nat} (hp : 2 ≤ p)
    (hzero : Anisotropic p) (hcancel : Cancels p k)
    (hu : 0 < u) (heq : p*k*u^2 = x^2+y^2) :
    ∃ w a b : Nat, 0 < w ∧ w < u ∧ u = p*w ∧ p*k*w^2 = a^2+b^2 := by
  have hp0 : 0 < p := by omega
  have hsum : p ∣ x^2+y^2 := ⟨k*u^2, by rw [← heq, Nat.mul_assoc]⟩
  obtain ⟨hx,hy⟩ := hzero x y hsum
  obtain ⟨a,rfl⟩ := hx
  obtain ⟨b,rfl⟩ := hy
  have hku : k*u^2 = p*(a^2+b^2) := by
    apply Nat.eq_of_mul_eq_mul_left hp0
    calc
      p*(k*u^2) = (p*a)^2+(p*b)^2 := by simpa only [Nat.mul_assoc] using heq
      _ = p*(p*(a^2+b^2)) := by
        rw [Nat.mul_pow, Nat.mul_pow, ← Nat.mul_add]
        simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
  have hu2 : p ∣ u^2 := hcancel (u^2) ⟨a^2+b^2,hku⟩
  have hudvd : p ∣ u := (hzero u 0 (by simpa using hu2)).1
  obtain ⟨w,hw⟩ := hudvd
  have hwpos : 0 < w := by
    by_cases hz : w = 0
    · simp [hz] at hw
      omega
    · omega
  have hdouble : w+w ≤ p*w := by
    simpa only [Nat.two_mul] using Nat.mul_le_mul_right w hp
  have hwlt : w < u := by omega
  refine ⟨w,a,b,hwpos,hwlt,hw,?_⟩
  apply Nat.eq_of_mul_eq_mul_left hp0
  calc
    p*(p*k*w^2) = k*(p*w)^2 := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
      ac_rfl
    _ = p*(a^2+b^2) := by rw [← hw, hku]

theorem no_square_sum {p k : Nat} (hp : 2 ≤ p) (hzero : Anisotropic p)
    (hcancel : Cancels p k) (u : Nat) (hu : 0 < u) :
    ¬ ∃ x y : Nat, p*k*u^2 = x^2+y^2 := by
  induction u using Nat.strongRecOn with
  | ind u ih =>
    intro hsum
    obtain ⟨x,y,heq⟩ := hsum
    obtain ⟨w,a,b,hwpos,hwlt,_,hnew⟩ := descend hp hzero hcancel hu heq
    exact ih w hwlt hwpos ⟨a,b,hnew⟩

theorem no_square_sum_of_inverse {p k inv : Nat} (hp : 2 ≤ p)
    (hzero : Anisotropic p) (hinv : (k*inv)%p = 1) (u : Nat) (hu : 0 < u) :
    ¬ ∃ x y : Nat, p*k*u^2 = x^2+y^2 :=
  no_square_sum hp hzero (cancels_of_inverse hinv) u hu

theorem no_square_sum_of_prime_product {p k : Nat} (hp : 2 ≤ p)
    (hzero : Anisotropic p)
    (primeProduct : ∀ s t : Nat, p ∣ s*t → p ∣ s ∨ p ∣ t) (hk : ¬p ∣ k)
    (u : Nat) (hu : 0 < u) : ¬ ∃ x y : Nat, p*k*u^2 = x^2+y^2 :=
  no_square_sum hp hzero (cancels_of_prime_product primeProduct hk) u hu

end InertSquareDescent
