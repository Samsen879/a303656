import Incidence

namespace SevenRows

/-- Right-associated powers. A monoid is sufficient, and the proof needs only
    the two displayed laws for the map into the additive rationals. -/
def power {G : Type _} [One G] [Mul G] (g : G) : Nat → G
  | 0 => 1
  | k + 1 => g * power g k

def finiteProduct {G : Type _} [One G] [Mul G] {n : Nat}
    (g : Fin n → G) (a : Fin n → Nat) : G :=
  (List.ofFn fun j => power (g j) (a j)).foldr (· * ·) 1

section
variable {G : Type _} [One G] [Mul G] (v : G → Rat)
variable (one : v 1 = 0) (mul : ∀ x y, v (x * y) = v x + v y)

include one mul

theorem value_power (g : G) (a : Nat) : v (power g a) = v g * (a : Rat) := by
  induction a with
  | zero => simpa [power, Rat.mul_zero] using one
  | succ a ih =>
    simp only [power, mul, ih, Rat.natCast_add]
    grind only

theorem value_product {n : Nat} (g : Fin n → G) (a : Fin n → Nat) :
    v (finiteProduct g a) = (List.ofFn fun j => v (g j) * (a j : Rat)).sum := by
  induction n with
  | zero => simpa [finiteProduct] using one
  | succ n ih =>
    simp only [finiteProduct, List.ofFn_succ, List.foldr_cons, List.sum_cons,
      mul, value_power v one mul]
    exact congrArg (fun r => v (g 0) * (a 0 : Rat) + r)
      (ih (fun j => g j.succ) (fun j => a j.succ))

end

private theorem sum_sub {n : Nat} (f g : Fin n → Rat) :
    (List.ofFn fun j => f j - g j).sum = (List.ofFn f).sum - (List.ofFn g).sum := by
  induction n with
  | zero => simp only [List.ofFn_zero, List.sum_nil] <;> grind only
  | succ n ih =>
    simp only [List.ofFn_succ, List.sum_cons]
    rw [ih]
    grind only

/-- Two products with the same value must use identical multiplicities when
    the seven additive observations have the certified incidence matrix. -/
theorem nonnegative_exponents {G : Type _} [One G] [Mul G]
    (g : Fin 7 → G) (v : Fin 7 → G → Rat)
    (one : ∀ i, v i 1 = 0) (mul : ∀ i x y, v i (x * y) = v i x + v i y)
    (rows : ∀ i j, v i (g j) = (entry i j : Rat))
    (a b : Fin 7 → Nat) (relation : finiteProduct g a = finiteProduct g b) :
    ∀ j, a j = b j := by
  let x : Vec := fun j => (a j : Rat) - (b j : Rat)
  have h (i : Fin 7) : (List.ofFn fun j => (entry i j : Rat) * x j).sum = 0 := by
    have equality := congrArg (v i) relation
    rw [value_product (v i) (one i) (mul i), value_product (v i) (one i) (mul i)] at equality
    simp only [rows] at equality
    have term (j : Fin 7) :
        (entry i j : Rat) * x j =
          (entry i j : Rat) * (a j : Rat) - (entry i j : Rat) * (b j : Rat) := by
      dsimp [x]
      grind only
    simp only [term, sum_sub, equality] <;> grind only
  have zeros := certified_rows_kernel entry (fun _ _ => rfl) x h
  intro j
  apply Rat.natCast_inj.mp
  have zero := zeros j
  dsimp [x] at zero
  grind only

/-- Signed relations expressed without division: move the negative powers
    to the right-hand side. -/
theorem signed_exponents {G : Type _} [One G] [Mul G]
    (g : Fin 7 → G) (v : Fin 7 → G → Rat)
    (one : ∀ i, v i 1 = 0) (mul : ∀ i x y, v i (x * y) = v i x + v i y)
    (rows : ∀ i j, v i (g j) = (entry i j : Rat)) (z : Fin 7 → Int)
    (relation : finiteProduct g (fun j => (z j).toNat) =
      finiteProduct g (fun j => (-z j).toNat)) :
    ∀ j, z j = 0 := by
  intro j
  have same := nonnegative_exponents g v one mul rows _ _ relation j
  have split := Int.toNat_sub_toNat_neg (z j)
  rw [same, Int.sub_self] at split
  exact split.symm

end SevenRows

#print axioms SevenRows.value_product
#print axioms SevenRows.nonnegative_exponents
#print axioms SevenRows.signed_exponents
