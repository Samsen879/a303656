import LocalObstruction

namespace MovingOffset

/-- A prime certificate only needs to inspect trial divisors up to the square root. -/
def PrimeByDivisors (p : Nat) : Prop := ∀ k : Nat, k ∣ p → k = 1 ∨ k = p

theorem primeOfTrial (p bound : Nat) (hp : 1 < p) (hb : p < bound^2)
    (trial : ∀ k : Fin bound, 2 ≤ k.val → p % k.val ≠ 0) : PrimeByDivisors p := by
  intro k hk
  obtain ⟨n, he⟩ := hk
  by_cases h1 : k = 1
  · exact Or.inl h1
  by_cases h2 : n = 1
  · exact Or.inr (by simpa [h2] using he.symm)
  have hk2 : 2 ≤ k := by
    cases k <;> simp_all <;> omega
  have hn2 : 2 ≤ n := by
    cases n <;> simp_all <;> omega
  by_cases hkb : k < bound
  · exact False.elim (trial ⟨k, hkb⟩ hk2 (Nat.mod_eq_zero_of_dvd ⟨n, he⟩))
  · have hnb : n < bound := by
      by_cases hn : n < bound
      · exact hn
      · have h : bound*bound ≤ k*n := Nat.mul_le_mul (by omega) (by omega)
        rw [Nat.pow_succ, Nat.pow_one] at hb
        omega
    have hd : n ∣ p := ⟨k, he.trans (Nat.mul_comm k n)⟩
    exact False.elim (trial ⟨n, hnb⟩ hn2 (Nat.mod_eq_zero_of_dvd hd))

private theorem gcd_one (p : Nat) (prime : PrimeByDivisors p) (y : Int)
    (hy : ¬ (p : Int) ∣ y) : Int.gcd (p : Int) y = 1 := by
  have hd := Int.natCast_dvd_natCast.mp (Int.gcd_dvd_left (p : Int) y)
  rcases prime _ hd with h | h
  · exact h
  · exact False.elim (hy (h ▸ Int.gcd_dvd_right (p : Int) y))

private theorem primeDvd (p : Nat) (prime : PrimeByDivisors p) (x y : Int)
    (h : (p : Int) ∣ x*y) : (p : Int) ∣ x ∨ (p : Int) ∣ y := by
  by_cases hx : (p : Int) ∣ x
  · exact Or.inl hx
  · exact Or.inr (by simpa [gcd_one p prime x hx] using Int.dvd_gcd_mul_iff_dvd_mul.mpr h)

private theorem bezoutNat (a b : Nat) :
    ∃ i j : Int, (Nat.gcd a b : Int) = (a : Int)*i+(b : Int)*j := by
  by_cases ha : a = 0
  · exact ⟨0, 1, by simp [ha]⟩
  · obtain ⟨i,j,h⟩ := bezoutNat (b%a) a
    have hmod : ((b%a : Nat) : Int) = (b : Int) - (a : Int) * ((b/a : Nat) : Int) := by
      have hh := congrArg (fun n : Nat => (n : Int)) (Nat.mod_add_div b a)
      simp only [Int.natCast_add, Int.natCast_mul] at hh
      omega
    refine ⟨j-((b/a : Nat) : Int)*i, i, ?_⟩
    rw [Nat.gcd_rec, h, hmod]
    grind only
termination_by a
decreasing_by exact Nat.mod_lt _ (by omega)

private theorem bezoutInt (a b : Int) :
    ∃ i j : Int, (Int.gcd a b : Int) = a*i+b*j := by
  obtain ⟨i,j,h⟩ := bezoutNat a.natAbs b.natAbs
  have hsa : (a.natAbs : Int) = a*a.sign := by
    exact (Int.mul_sign_self a).symm
  have hsb : (b.natAbs : Int) = b*b.sign := by
    exact (Int.mul_sign_self b).symm
  refine ⟨a.sign*i, b.sign*j, ?_⟩
  rw [Int.gcd_eq_natAbs_gcd_natAbs, h, hsa, hsb]
  grind only

/-- Binary splitting keeps the executable residue test's recursion shallow. -/
def residueBlock (p : Nat) (A : Int) (first : Nat) : Nat → Bool
  | 0 => decide (((first : Int)^2) % (p : Int) ≠ A % (p : Int))
  | n+1 => residueBlock p A first n && residueBlock p A (first + 2^n) n

theorem residueBlock_sound (p : Nat) (A : Int) (n first r : Nat)
    (h : residueBlock p A first n = true) (h0 : first ≤ r) (h1 : r < first+2^n) :
    ((r : Int)^2) % (p : Int) ≠ A % (p : Int) := by
  induction n generalizing first with
  | zero =>
    have hr : r = first := by simp at h1; omega
    simpa [residueBlock, hr] using h
  | succ n ih =>
    simp only [residueBlock, Bool.and_eq_true] at h
    rw [Nat.pow_succ] at h1
    by_cases hr : r < first+2^n
    · exact ih first h.1 h0 hr
    · exact ih (first+2^n) h.2 (by omega) (by omega)

theorem noRootOfBlock (p : Nat) (A : Int) (hp : 1 < p) (n : Nat) (hn : p ≤ 2^n)
    (h : residueBlock p A 0 n = true) (r : Int) :
    r^2 % (p : Int) ≠ A % (p : Int) := by
  let a : Int := r % (p : Int)
  have h0 : 0 ≤ a := Int.emod_nonneg r (by omega)
  have h1 : a < p := Int.emod_lt_of_pos r (by omega)
  have hh := residueBlock_sound p A n 0 a.toNat h (by omega) (by omega)
  rw [Int.toNat_of_nonneg h0] at hh
  simpa [a, Int.pow_succ, Int.mul_emod] using hh

theorem anisotropic (p : Nat) (prime : PrimeByDivisors p) (A : Int)
    (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int)) (x y : Int)
    (h : (p : Int) ∣ x^2 - A*y^2) : (p : Int) ∣ x ∧ (p : Int) ∣ y := by
  by_cases hy : (p : Int) ∣ y
  · have hys : (p : Int) ∣ A*y^2 := by
      obtain ⟨k, rfl⟩ := hy
      exact ⟨A*(p : Int)*k^2, by grind only⟩
    have hs : (p : Int) ∣ x*x := by
      have hh := Int.dvd_add h hys
      rwa [show x^2 - A*y^2 + A*y^2 = x*x by grind only] at hh
    exact ⟨(primeDvd p prime x x hs).elim id id, hy⟩
  · obtain ⟨i,j,hij⟩ := bezoutInt (p : Int) y
    rw [gcd_one p prime y hy] at hij
    have hv : y*j = 1-(p : Int)*i := by omega
    have he : (x*j)^2-A =
        (x^2-A*y^2)*j^2 + (p : Int)*(A*i*((p : Int)*i-2)) := by
      calc
        _ = (x^2-A*y^2)*j^2 + A*((y*j)^2-1) := by grind only
        _ = _ := by rw [hv]; grind only
    have hd : (p : Int) ∣ (x*j)^2-A := by
      rw [he]
      exact Int.dvd_add (Int.dvd_mul_of_dvd_left h) (Int.dvd_mul_right _ _)
    exact False.elim (nonSquare (x*j)
      ((Int.emod_eq_emod_iff_emod_sub_eq_zero).2 (Int.emod_eq_zero_of_dvd hd)))

/-- Kernel-checked interface for an exact-one inert-prime rejection. -/
theorem rejectInert (p : Nat) (hp : 1 < p) (A N : Int) (prime : PrimeByDivisors p)
    (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int))
    (hN : (p : Int) ∣ N) (hExact : ¬ (p : Int)^2 ∣ N) :
    ¬ ∃ x y, Norm (A : Rat) (N : Rat) x y :=
  rejectOfLocal p hp A N
    (inertStep p hp A N (primeDvd p prime) (anisotropic p prime A nonSquare) hN hExact)

end MovingOffset
