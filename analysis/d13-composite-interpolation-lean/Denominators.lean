import ModularFold

namespace InterpolationDenominators

open ReceiptFold

/-- The degree of the source grid, number of requested values, and shift alpha/lambda. -/
structure Shift where
  degree : Nat
  count : Nat
  alpha : Int
  lambda : Int

/-- Signed batch denominators. For count zero the call returns before any division. -/
def Shift.batch (s : Shift) : List Int :=
  if s.count = 0 then []
  else (List.range (s.degree + s.count)).map fun (i : Nat) =>
    s.alpha + s.lambda * ((i : Int) - (s.degree : Int))

/-- The batch covers exactly the translated-point minus original-node pairs. -/
theorem Shift.mem_batch_iff {s : Shift} {d : Int} (hc : 0 < s.count) :
    d ∈ s.batch ↔ ∃ j < s.count, ∃ i ≤ s.degree,
      d = s.alpha + s.lambda * ((j : Int) - (i : Int)) := by
  simp only [Shift.batch, Nat.ne_of_gt hc, if_false, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨t, ht, rfl⟩
    by_cases h : t ≤ s.degree
    · refine ⟨0, hc, s.degree - t, by omega, ?_⟩
      have he : (t : Int) - (s.degree : Int) = (0 : Int) - ((s.degree - t : Nat) : Int) := by omega
      rw [he]
      rfl
    · refine ⟨t - s.degree, by omega, 0, Nat.zero_le _, ?_⟩
      have he : (t : Int) - (s.degree : Int) = ((t - s.degree : Nat) : Int) - (0 : Int) := by omega
      rw [he]
      rfl
  · rintro ⟨j, hj, i, hi, rfl⟩
    refine ⟨j + s.degree - i, by omega, ?_⟩
    have he : ((j + s.degree - i : Nat) : Int) - (s.degree : Int) = (j : Int) - (i : Int) := by omega
    rw [he]

def Shift.divisors (s : Shift) : List Nat :=
  if s.count = 0 then [] else s.lambda.natAbs :: s.batch.map Int.natAbs

/-- Factors of the factorial inversion and absolute values of all shift divisors. -/
def divisors (width : Nat) (shifts : List Shift) : List Nat :=
  List.range' 1 (width / 2) ++ shifts.flatMap Shift.divisors

/-- Arithmetic premise for division in the displayed Lagrange schedule over Z/mZ. -/
def Units (m width : Nat) (shifts : List Shift) : Prop :=
  1 < m ∧
  (∀ s ∈ shifts, 0 < s.count → 0 < s.lambda) ∧
  ∀ d ∈ divisors width shifts, Nat.gcd d m = 1

private theorem gcd_exactProduct_iff (m : Nat) (xs : List Nat) :
    Nat.Coprime (exactProduct xs) m ↔ ∀ x ∈ xs, Nat.Coprime x m := by
  induction xs with
  | nil => simp [exactProduct]
  | cons x xs ih =>
    rw [exactProduct, Nat.coprime_mul_iff_left, ih]
    simp only [List.mem_cons, forall_eq_or_imp]

/-- Being a unit is equivalent for the batch and all of its individual factors. -/
theorem gcd_batch_iff (m : Nat) (xs : List Nat) :
    Nat.gcd (modProduct m xs) m = 1 ↔ ∀ x ∈ xs, Nat.gcd x m = 1 := by
  rw [gcd_modProduct]
  exact gcd_exactProduct_iff m xs

theorem units_iff_one_gcd (m width : Nat) (shifts : List Shift) :
    Units m width shifts ↔
      1 < m ∧ (∀ s ∈ shifts, 0 < s.count → 0 < s.lambda) ∧
      Nat.gcd (modProduct m (divisors width shifts)) m = 1 := by
  simp only [Units, gcd_batch_iff]

/-- A divisor floor can certify every division from nonzero denominator bounds alone. -/
theorem units_of_divisor_floor {m width bound : Nat} {shifts : List Shift}
    (hm : 1 < m) (hLambda : ∀ s ∈ shifts, 0 < s.count → 0 < s.lambda)
    (hFloor : ∀ p, 1 < p → p ∣ m → bound ≤ p)
    (hBounds : ∀ d ∈ divisors width shifts, 0 < d ∧ d < bound) :
    Units m width shifts := by
  refine ⟨hm, hLambda, ?_⟩
  intro d hd
  have ⟨hPos, hBound⟩ := hBounds d hd
  have hGPos := Nat.gcd_pos_of_pos_left m hPos
  by_cases hG : Nat.gcd d m = 1
  · exact hG
  · have hLarge := hFloor (Nat.gcd d m) (by omega) (Nat.gcd_dvd_right d m)
    have hLe := Nat.le_of_dvd hPos (Nat.gcd_dvd_left d m)
    omega

end InterpolationDenominators
