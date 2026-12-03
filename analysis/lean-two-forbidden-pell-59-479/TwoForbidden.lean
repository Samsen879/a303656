import Std

namespace TwoForbidden

/-- A base class guarantees success away from its forbidden absolute digit. -/
def RootRule (good : Nat → Prop) (d p root forbidden : Nat) : Prop :=
  ∀ j, j % d = root → j % p ≠ forbidden → good j

private theorem bezout (a b : Nat) :
    ∃ u v : Int, (a : Int) * u + (b : Int) * v = (Nat.gcd a b : Int) := by
  induction a, b using Nat.gcd.induction with
  | H0 b => exact ⟨0, 1, by simp⟩
  | H1 a b _ ih =>
    obtain ⟨u, v, huv⟩ := ih
    have hdiv : (b % a : Nat) + a * (b / a) = b := Nat.mod_add_div b a
    have hz : ((b % a : Nat) : Int) = (b : Int) - (a : Int) * (b / a : Nat) := by
      omega
    refine ⟨v - (b / a : Nat) * u, u, ?_⟩
    rw [Nat.gcd_rec a b, ← huv, hz]
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
    omega

/-- The first block of d steps visits any given canonical base residue. -/
theorem firstHit {k d r : Nat} (e : Nat) (hd : 0 < d)
    (hg : Nat.gcd k d = 1) (hr : r < d) :
    ∃ t, t < d ∧ (e + k * t) % d = r := by
  obtain ⟨u, v, huv⟩ := bezout k d
  rw [hg] at huv
  let w : Int := ((r : Int) - e) * u
  let t : Nat := (w % (d : Int)).toNat
  have hdp : 0 < (d : Int) := by omega
  have ht : (t : Int) = w % (d : Int) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have htlt : t < d := by
    have := Int.emod_lt_of_pos w hdp
    omega
  refine ⟨t, htlt, ?_⟩
  have halg : (e : Int) + (k : Int) * w =
      (r : Int) - (((r : Int) - e) * v) * (d : Int) := by
    have h := congrArg (fun z : Int => ((r : Int) - e) * z) huv
    simp only [Int.mul_add, Int.mul_one, Int.natCast_one] at h
    simp only [w, Int.mul_left_comm (k : Int) ((r : Int) - e),
      Int.mul_comm ((r : Int) - e) v,
      Int.mul_comm ((r : Int) - e) (d : Int), Int.mul_assoc,
      Int.mul_left_comm v (d : Int)]
    grind
  have eqmod : ((e : Int) + (k : Int) * (t : Int)) % (d : Int) =
      (r : Int) := by
    rw [ht]
    have hm : ((k : Int) * (w % (d : Int))) % (d : Int) =
        ((k : Int) * w) % (d : Int) := by
      rw [Int.mul_emod (k : Int) (w % (d : Int)) (d : Int), Int.emod_emod, ← Int.mul_emod]
    calc
      _ = ((e : Int) + (k : Int) * w) % (d : Int) :=
        Int.add_emod_eq_add_emod_left _ hm
      _ = _ := by
        rw [halg, Int.sub_mul_emod_self_right]
        exact Int.emod_eq_of_lt (by omega) (by omega)
  exact_mod_cast eqmod

private theorem periodStep {p a b : Nat} (h : (a + b) % p = a % p) :
    b % p = 0 := by
  have hz : ((a : Int) + (b : Int)) % (p : Int) = (a : Int) % (p : Int) := by
    exact_mod_cast h
  have := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hz
  have hab : (a : Int) + (b : Int) - (a : Int) = (b : Int) := by omega
  rw [hab] at this
  have hs : (b : Int) % (p : Int) = 0 := this
  exact_mod_cast hs

/-- If the digit is constant along the progression, one of the two roots works
    within the first block. This case allows p to divide the step. -/
theorem boundedConstantDigit {good : Nat → Prop} {p d e k r₁ r₂ b₁ b₂ : Nat}
    (hd : 0 < d) (hg : Nat.gcd k d = 1) (h₁ : r₁ < d) (h₂ : r₂ < d)
    (hb : b₁ ≠ b₂) (hk : k % p = 0)
    (rule₁ : RootRule good d p r₁ b₁) (rule₂ : RootRule good d p r₂ b₂) :
    ∃ t, t < d ∧ good (e + k * t) := by
  have digit (t : Nat) : (e + k * t) % p = e % p := by
    rw [Nat.add_mod e (k * t) p, Nat.mul_mod k t p, hk]
    simp
  by_cases he : e % p = b₁
  · obtain ⟨t, ht, hr⟩ := firstHit e hd hg h₂
    exact ⟨t, ht, rule₂ _ hr (by rw [digit, he]; exact hb)⟩
  · obtain ⟨t, ht, hr⟩ := firstHit e hd hg h₁
    exact ⟨t, ht, rule₁ _ hr (by rwa [digit])⟩

/-- Two certified root rules give an inclusive physical bound.
    The moduli may be composite, with gcd(p,d)=1. -/
theorem boundedTwo {good : Nat → Prop} {p d e k r₁ r₂ b₁ b₂ : Nat}
    (hd : 0 < d) (hg : Nat.gcd k d = 1) (hpd : Nat.gcd p d = 1)
    (h₁ : r₁ < d) (h₂ : r₂ < d) (hb : b₁ ≠ b₂)
    (rule₁ : RootRule good d p r₁ b₁) (rule₂ : RootRule good d p r₂ b₂) :
    ∃ t, t ≤ 2 * d - 1 ∧ e + k * t ≤ e + (2 * d - 1) * k ∧ good (e + k * t) := by
  suffices key : ∃ t, t < 2 * d ∧ good (e + k * t) by
    obtain ⟨t, ht, hw⟩ := key
    have hbnd : t ≤ 2 * d - 1 := by omega
    refine ⟨t, hbnd, ?_, hw⟩
    rw [Nat.mul_comm (2 * d - 1) k]
    exact Nat.add_le_add_left (Nat.mul_le_mul_left k hbnd) e
  by_cases hk : k % p = 0
  · obtain ⟨t, ht, hw⟩ := boundedConstantDigit hd hg h₁ h₂ hb hk rule₁ rule₂
    exact ⟨t, by omega, hw⟩
  · obtain ⟨t, ht, hr⟩ := firstHit e hd hg h₁
    by_cases hbad : (e + k * t) % p = b₁
    · refine ⟨t + d, by omega, rule₁ _ ?_ ?_⟩
      · simpa [Nat.mul_add, ← Nat.add_assoc] using hr
      · intro hbad'
        have hz : (k * d) % p = 0 := periodStep
          (by simpa only [Nat.mul_add, ← Nat.add_assoc] using hbad'.trans hbad.symm :
            ((e + k * t) + k * d) % p = (e + k * t) % p)
        have hdiv : p ∣ d * k := by
          rw [Nat.mul_comm]
          exact Nat.dvd_of_mod_eq_zero hz
        have hdiv' := (Nat.dvd_gcd_mul_iff_dvd_mul (k := p) (n := d) (m := k)).mpr hdiv
        rw [hpd, Nat.one_mul] at hdiv'
        exact hk (Nat.mod_eq_zero_of_dvd hdiv')
    · exact ⟨t, by omega, rule₁ _ hr hbad⟩

/-- The same bounded hit persists under every common multiple of d and p. -/
theorem boundedTwoRetained {good : Nat → Prop} {p d e k r₁ r₂ b₁ b₂ : Nat}
    (hd : 0 < d) (hg : Nat.gcd k d = 1) (hpd : Nat.gcd p d = 1)
    (h₁ : r₁ < d) (h₂ : r₂ < d) (hb : b₁ ≠ b₂)
    (rule₁ : RootRule good d p r₁ b₁) (rule₂ : RootRule good d p r₂ b₂) :
    ∃ t, t ≤ 2 * d - 1 ∧ e + k * t ≤ e + (2 * d - 1) * k ∧
      ∀ h, d ∣ h → p ∣ h → good ((e + k*t) + h) := by
  have preserve (m j h : Nat) (hm : m ∣ h) : (j+h) % m = j % m := by
    rw [Nat.add_mod j h m, Nat.mod_eq_zero_of_dvd hm, Nat.add_zero, Nat.mod_mod]
  have lifted {r b : Nat} (rule : RootRule good d p r b) :
      RootRule (fun j => ∀ h, d ∣ h → p ∣ h → good (j+h)) d p r b := by
    intro j jr jb h dh ph
    exact rule _ (by rwa [preserve d j h dh]) (by rwa [preserve p j h ph])
  exact boundedTwo hd hg hpd h₁ h₂ hb (lifted rule₁) (lifted rule₂)

/-- With coincident forbidden digits the constant-digit argument can fail forever. -/
theorem equalForbiddenCountercontrol :
    Nat.gcd 3 2 = 1 ∧
    RootRule (fun j => j % 3 ≠ 0) 2 3 0 0 ∧
    RootRule (fun j => j % 3 ≠ 0) 2 3 1 0 ∧
    ∀ t : Nat, ¬ ((0 + 3 * t) % 3 ≠ 0) := by
  refine ⟨by decide, ?_, ?_, ?_⟩
  · exact fun _ _ h => h
  · exact fun _ _ h => h
  · intro t
    simp

#print axioms firstHit
#print axioms boundedConstantDigit
#print axioms boundedTwo
#print axioms boundedTwoRetained
#print axioms equalForbiddenCountercontrol

end TwoForbidden
