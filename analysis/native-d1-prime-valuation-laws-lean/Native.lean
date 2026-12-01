import Valuation

namespace SevenRows.Native

def primeMark (i : Fin 7) : Nat :=
  #[73, 1181, 29, 5501, 53, 956353, 5301533][i.val]!

def exponent (j : Fin 7) : Nat :=
  #[20748, 45220, 13260, 184756, 15708, 20020, 12540][j.val]!

-- Supplied residues of the original U. The Python replay reconstructs U.
def uResidue (i : Fin 7) : Nat :=
  #[2408, 186599, 666, 18868431, 52, 93605918933, 5729812041871][i.val]!

-- Code 2 means divisible by p². Codes 0 and 1 are exact.
def label (p a b : Nat) : Nat :=
  if a = b then 2 else if a % p = b % p then 1 else 0

def read (U p e : Nat) : Nat :=
  label p (U^2 % p^2) (3^e % p^2)

set_option exponentiation.threshold 200000 in
theorem recorded_rows : ∀ i j : Fin 7,
    read (uResidue i) (primeMark i) (exponent j) = entry i j := by decide

theorem rows_of_residues (U : Nat) (h : ∀ i, U % (primeMark i)^2 = uResidue i) :
    ∀ i j : Fin 7, read U (primeMark i) (exponent j) = entry i j := by
  intro i j
  have he : U^2 % (primeMark i)^2 = (uResidue i)^2 % (primeMark i)^2 := by
    exact (Nat.pow_mod U 2 _).trans (congrArg (fun t : Nat => t^2 % (primeMark i)^2) (h i))
  unfold read
  rw [he]
  exact recorded_rows i j

abbrev PosNat := {a : Nat // 0 < a}

instance : One PosNat := ⟨⟨1, by decide⟩⟩
instance : Mul PosNat :=
  ⟨fun a b => ⟨a.val * b.val, Nat.mul_pos a.property b.property⟩⟩

def remainder (U : Nat) (positive : ∀ j, 3^(exponent j) < U^2) (j : Fin 7) : PosNat :=
  ⟨U^2 - 3^(exponent j), Nat.sub_pos_of_lt (positive j)⟩

private theorem equalMods {a b : Nat} (m : Nat) (h : b ≤ a) :
    a % m = b % m ↔ m ∣ a - b := by
  rw [Nat.dvd_iff_mod_eq_zero]
  constructor
  · exact Nat.sub_mod_eq_zero_of_mod_eq
  · intro d
    have e := congrArg (fun t : Nat => t % m) (Nat.sub_add_cancel h)
    change (a - b + b) % m = a % m at e
    rw [Nat.add_mod, d, Nat.zero_add, Nat.mod_mod] at e
    exact e.symm

/-- A numeric observation with the two advertised divisibility tests gives
    the actual valuation when the modular label is below two. -/
theorem read_below_two {U p e v : Nat} (le : 3^e ≤ U^2)
    (one : (p ∣ U^2 - 3^e) ↔ 1 ≤ v)
    (two : (p^2 ∣ U^2 - 3^e) ↔ 2 ≤ v)
    (low : read U p e < 2) : v = read U p e := by
  have divides : p ∣ p^2 := ⟨p, by simp [Nat.pow_succ]⟩
  unfold read label at *
  simp only [Nat.mod_mod_of_dvd _ divides] at low ⊢
  simp only [equalMods _ le, one, two] at low ⊢
  by_cases high : 2 ≤ v
  · simp [high] at low
  · by_cases marked : 1 ≤ v
    · simp only [high, marked, if_false, if_true]
      omega
    · simp only [high, marked, if_false]
      omega

/-- The actual positive remainders. Standard additive prime valuations on
    PosNat supply the stated laws at 1, on products and for divisibility. -/
theorem native_exponents (U : Nat)
    (residues : ∀ i, U % (primeMark i)^2 = uResidue i)
    (positive : ∀ j, 3^(exponent j) < U^2)
    (v : Fin 7 → PosNat → Nat)
    (one : ∀ i, v i 1 = 0)
    (mul : ∀ i a b, v i (a * b) = v i a + v i b)
    (testOne : ∀ i a, (primeMark i ∣ a.val) ↔ 1 ≤ v i a)
    (testTwo : ∀ i a, ((primeMark i)^2 ∣ a.val) ↔ 2 ≤ v i a)
    (z : Fin 7 → Int)
    (relation : finiteProduct (remainder U positive) (fun j => (z j).toNat) =
      finiteProduct (remainder U positive) (fun j => (-z j).toNat)) : ∀ j, z j = 0 := by
  apply signed_exponents (remainder U positive) (fun i a => (v i a : Rat))
    (fun i => by simp [one i]) (fun i a b => by simp [mul i a b, Rat.natCast_add])
    _ z relation
  intro i j
  have shape := rows_of_residues U residues i j
  have small : entry i j < 2 := by unfold entry; split <;> decide
  have h := read_below_two (Nat.le_of_lt (positive j))
    (testOne i (remainder U positive j)) (testTwo i (remainder U positive j))
    (shape.symm ▸ small)
  exact congrArg (fun n : Nat => (n : Rat)) (h.trans shape)

-- The former near-number substitution is rejected at an actual marked cell.
set_option exponentiation.threshold 200000 in
theorem wrong_last_mark_zero :
    read 21013795739350 5302369 (exponent 0) = 0 ∧ entry 6 0 = 1 := by decide

end SevenRows.Native

#print axioms SevenRows.Native.recorded_rows
#print axioms SevenRows.Native.rows_of_residues
#print axioms SevenRows.Native.read_below_two
#print axioms SevenRows.Native.native_exponents
#print axioms SevenRows.Native.wrong_last_mark_zero
