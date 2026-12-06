import Std

namespace ReceiptFold

/-- The mathematical product before reducing modulo the fixed modulus. -/
def exactProduct : List Nat → Nat
  | [] => 1
  | x :: xs => x * exactProduct xs

theorem exactProduct_append (xs ys : List Nat) :
    exactProduct (xs ++ ys) = exactProduct xs * exactProduct ys := by
  induction xs with
  | nil => simp [exactProduct]
  | cons x xs ih => simp [exactProduct, ih, Nat.mul_assoc]

/-- Tail-recursive fold. Both multiplication inputs are reduced for a positive modulus. -/
def modProduct (m : Nat) (xs : List Nat) : Nat :=
  xs.foldl (fun acc x => (acc * (x % m)) % m) (1 % m)

private theorem foldl_exact (m : Nat) (xs : List Nat) (a : Nat) :
    xs.foldl (fun acc x => (acc * (x % m)) % m) (a % m) = (a * exactProduct xs) % m := by
  induction xs generalizing a with
  | nil => simp [exactProduct]
  | cons x xs ih =>
    rw [List.foldl_cons, exactProduct, ← Nat.mul_mod, ih, Nat.mul_assoc]

theorem modProduct_exact (m : Nat) (xs : List Nat) :
    modProduct m xs = exactProduct xs % m := by
  simpa only [modProduct, Nat.one_mul] using foldl_exact m xs 1

theorem modProduct_append (m : Nat) (xs ys : List Nat) :
    modProduct m (xs ++ ys) = (modProduct m xs * modProduct m ys) % m := by
  rw [modProduct_exact, exactProduct_append, modProduct_exact, modProduct_exact, ← Nat.mul_mod]

theorem gcd_modProduct (m : Nat) (xs : List Nat) :
    Nat.gcd (modProduct m xs) m = Nat.gcd (exactProduct xs) m := by
  rw [modProduct_exact, ← Nat.gcd_rec, Nat.gcd_comm]

theorem dvd_exactProduct_of_mem {d x : Nat} {xs : List Nat}
    (hMem : x ∈ xs) (hDiv : d ∣ x) : d ∣ exactProduct xs := by
  induction xs with
  | nil => simp at hMem
  | cons y ys ih =>
    rcases List.mem_cons.mp hMem with rfl | hTail
    · exact Nat.dvd_mul_right_of_dvd hDiv _
    · exact Nat.dvd_mul_left_of_dvd (ih hTail) _

/-- The obstruction holds for any common divisor above one, in particular a shared prime. -/
theorem nonunit_of_shared_divisor {m d x : Nat} {xs : List Nat}
    (hD : 1 < d) (hMod : d ∣ m) (hFactor : d ∣ x) (hMem : x ∈ xs) :
    Nat.gcd (modProduct m xs) m ≠ 1 := by
  have hGcd := Nat.dvd_gcd (dvd_exactProduct_of_mem hMem hFactor) hMod
  rw [gcd_modProduct]
  intro hUnit
  rw [hUnit, Nat.dvd_one] at hGcd
  omega

/-- Taking a larger list, in any order, preserves a divisibility obstruction. -/
theorem nonunit_of_superset {m d x : Nat} {sample full : List Nat}
    (hSub : sample ⊆ full) (hMem : x ∈ sample)
    (hD : 1 < d) (hMod : d ∣ m) (hFactor : d ∣ x) :
    Nat.gcd (modProduct m full) m ≠ 1 :=
  nonunit_of_shared_divisor hD hMod hFactor (hSub hMem)

/-- A shared divisor in a sublist rules out an actual modular inverse in any larger list. -/
theorem no_inverse_of_superset {m d x : Nat} {sample full : List Nat}
    (hSub : sample ⊆ full) (hMem : x ∈ sample)
    (hD : 1 < d) (hMod : d ∣ m) (hFactor : d ∣ x) :
    ¬ ∃ inv : Nat, (modProduct m full * inv) % m = 1 % m := by
  intro ⟨inv, hInv⟩
  have hReduced : d ∣ modProduct m full := by
    rw [modProduct_exact]
    exact (Nat.dvd_mod_iff hMod).mpr (dvd_exactProduct_of_mem (hSub hMem) hFactor)
  have hProduct := (Nat.dvd_mod_iff hMod).mpr (Nat.dvd_mul_right_of_dvd hReduced inv)
  rw [hInv, Nat.dvd_mod_iff hMod, Nat.dvd_one] at hProduct
  omega

end ReceiptFold
