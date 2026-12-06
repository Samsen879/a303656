import EngineAlgebra
import WordSlots

namespace TileComposition

open CompositeInterpolation PackedConvolution
open InterpolationDenominators (Shift)

def residue (m : Nat) (x : Int) : Nat := (x % (m : Int)).toNat

theorem residue_cast {m : Nat} (hm : 0 < m) (x : Int) : (residue m x : Int) = x % (m : Int) :=
  Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))

theorem residue_lt {m : Nat} (hm : 0 < m) (x : Int) : residue m x < m := by
  have h := Int.emod_lt_of_pos x (show (0 : Int) < m by omega)
  rw [← residue_cast hm x] at h
  omega

theorem residue_cong {m : Nat} (hm : 0 < m) (x : Int) : Cong m (residue m x : Int) x := by
  apply congr_iff_emod.mpr
  rw [residue_cast hm, Int.emod_emod]

theorem residue_ofNat (m n : Nat) : residue m (n : Int) = n % m := rfl

theorem residue_eq_of_cong {m : Nat} {x y : Int} (h : Cong (m : Int) x y) :
    residue m x = residue m y := congrArg Int.toNat (congr_iff_emod.mp h)

structure ShiftTrace where
  scaleInv : Int
  ifac : Nat → Int
  batchInv : Nat → Int
  words : List Nat

def weightAt (s : Shift) (v : Nat → Nat) (tr : ShiftTrace) (i : Nat) : Int :=
  (v i : Int) * factorialWeight s.degree tr.ifac (i : Int)

def weightList (m : Nat) (s : Shift) (v : Nat → Nat) (tr : ShiftTrace) : List Nat :=
  (List.range (s.degree+1)).map (fun i => residue m (weightAt s v tr i))

def inverseList (m : Nat) (s : Shift) (tr : ShiftTrace) : List Nat :=
  (List.range (s.degree+s.count)).map (fun k => residue m (tr.batchInv k))

def width (m : Nat) (s : Shift) : Nat :=
  slotWords (bitLength m) (min (s.degree+1) (s.degree+s.count))

def exportProduct (m : Nat) (s : Shift) (v : Nat → Nat) (tr : ShiftTrace) : Nat :=
  pack (slotRadix (width m s)) (weightList m s v tr) *
    pack (slotRadix (width m s)) (inverseList m s tr)

def batchDen (s : Shift) (k : Nat) : Int :=
  s.alpha + s.lambda * ((k : Int)-(s.degree : Int))

/-- Data needed from the actual modular inversions and packed multiplication. -/
structure ValidShift (m : Nat) (s : Shift) (v : Nat → Nat) (tr : ShiftTrace) : Prop where
  invFactorial : ∀ i ≤ s.degree, Cong m (factorial i * tr.ifac i) 1
  invScale : Cong m (s.lambda * tr.scaleInv) 1
  invBatch : ∀ k < s.degree+s.count, Cong m (batchDen s k * tr.batchInv k) 1
  wordLength : tr.words.length = width m s * (2*s.degree+s.count)
  wordBound : ∀ w ∈ tr.words, w < wordBase
  exportExact : pack wordBase tr.words = exportProduct m s v tr

def checkShift (m : Nat) (s : Shift) (v : Nat → Nat) (tr : ShiftTrace) : Bool :=
  (List.range (s.degree+1)).all (fun i => decide (Cong m (factorial i * tr.ifac i) 1)) &&
  decide (Cong m (s.lambda * tr.scaleInv) 1) &&
  (List.range (s.degree+s.count)).all (fun k => decide (Cong m (batchDen s k * tr.batchInv k) 1)) &&
  decide (tr.words.length = width m s * (2*s.degree+s.count)) &&
  tr.words.all (fun w => decide (w < wordBase)) &&
  decide (pack wordBase tr.words = exportProduct m s v tr)

theorem checkShift_sound {m : Nat} {s : Shift} {v : Nat → Nat} {tr : ShiftTrace}
    (h : checkShift m s v tr = true) : ValidShift m s v tr := by
  simp only [checkShift, Bool.and_eq_true, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  rcases h with ⟨⟨⟨⟨⟨hFac, hScale⟩, hBatch⟩, hLen⟩, hWord⟩, hExact⟩
  exact ⟨fun i hi => hFac i (by omega), hScale, hBatch, hLen, hWord, hExact⟩

private theorem coeff_getD (xs : List Nat) (k : Nat) :
    coeff xs k = xs[k]?.getD 0 := by
  induction xs generalizing k with
  | nil => simp [coeff]
  | cons a as ih =>
    cases k with
    | zero => rfl
    | succ k => exact ih k

private theorem tabulated_coeff (n : Nat) (f : Nat → Nat) (i : Nat) :
    coeff ((List.range n).map f) i = if i < n then f i else 0 := by
  rw [coeff_getD]
  by_cases hi : i < n
  · have hLen : i < ((List.range n).map f).length := by simpa using hi
    rw [if_pos hi, List.getElem?_eq_getElem hLen]
    simp
  · have hLen : ((List.range n).map f).length ≤ i := by have := Nat.le_of_not_gt hi; simpa using this
    rw [if_neg hi, List.getElem?_eq_none hLen]
    rfl

private theorem cast_sumMap (xs : List Nat) (f : Nat → Nat) :
    (((xs.map f).sum : Nat) : Int) = sumMap (fun i => (f i : Int)) xs := by
  induction xs with
  | nil => rfl
  | cons a as ih => simp only [List.map_cons, List.sum_cons, Int.natCast_add, sumMap, ih]

private theorem sumMap_grid (h : Nat) (f : Int → Int) :
    sumMap f (grid h) = sumMap (fun i : Nat => f i) (List.range (h+1)) := by
  unfold grid
  generalize List.range (h+1) = xs
  induction xs with
  | nil => rfl
  | cons a as ih => simp only [List.map_cons, sumMap, ih]; rfl

/-- The packed diagonal at index degree+j is exactly the shift's weighted inverse sum mod m. -/
theorem diagonal_shift {m : Nat} (hm : 0 < m) (s : Shift) (v : Nat → Nat)
    (tr : ShiftTrace) {j : Nat} (hj : j < s.count) :
    Cong m (diagonal (weightList m s v tr) (inverseList m s tr) (s.degree+j) : Int)
      (sumMap (fun i => (v i.toNat : Int) * factorialWeight s.degree tr.ifac i *
        tr.batchInv (s.degree+j-i.toNat)) (grid s.degree)) := by
  let term := fun i =>
    coeff (weightList m s v tr) i * coeff (inverseList m s tr) (s.degree+j-i)
  have he : s.degree+j+1 = (s.degree+1)+j := by omega
  have hZero : ((List.range j).map (fun i => term (s.degree+1+i))).sum = 0 := by
    have hAll : ∀ i : Nat, term (s.degree+1+i) = 0 := by
      intro i
      simp only [term, weightList, tabulated_coeff, if_neg (by omega : ¬s.degree+1+i < s.degree+1),
        Nat.zero_mul]
    generalize List.range j = xs
    induction xs with
    | nil => rfl
    | cons a as ih => rw [List.map_cons, List.sum_cons, hAll a, ih, Nat.zero_add]
  change Cong m ((((List.range (s.degree+j+1)).map term).sum : Nat) : Int) _
  rw [he, List.range_add, List.map_append, List.sum_append_nat, List.map_map, Function.comp_def, hZero,
    Nat.add_zero, cast_sumMap, sumMap_grid]
  apply sumMap_congr
  intro i hi
  have hI := List.mem_range.mp hi
  have hK := (shift_index s hj (show i ≤ s.degree by omega)).1
  simp only [term, weightList, inverseList, tabulated_coeff, if_pos hI, if_pos hK,
    Int.natCast_mul, Int.toNat_natCast]
  exact congr_mul (residue_cong hm _) (residue_cong hm _)

def packedShift (m : Nat) (s : Shift) (tr : ShiftTrace) (j : Nat) : Nat :=
  let w := width m s
  let digitValue := pack wordBase ((tr.words.drop (w*(s.degree+j))).take w) % m
  residue m ((tr.scaleInv^s.degree * factors s.lambda (s.alpha+s.lambda*j) (grid s.degree)) * digitValue)

/-- Composes exact buffer extraction, diagonal indexing and modular interpolation. -/
theorem packedShift_correct {m : Nat} (hm : 0 < m) (s : Shift) (v : Nat → Nat)
    (tr : ShiftTrace) (hValid : ValidShift m s v tr) {j : Nat} (hj : j < s.count) (a step g : Int)
    (hSamples : ∀ i ∈ grid s.degree, Cong m (v i.toNat : Int)
      (progression a step s.degree (g*(s.lambda*i)))) :
    Cong m (packedShift m s tr j : Int) (progression a step s.degree (g*(s.alpha+s.lambda*j))) := by
  have hx : ∀ a ∈ weightList m s v tr, a < m := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
    exact residue_lt hm _
  have hy : ∀ b ∈ inverseList m s tr, b < m := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
    exact residue_lt hm _
  have he := engine_buffer_mod hx hy hValid.wordBound (s.degree+j)
    (by simpa [weightList, inverseList, exportProduct, width] using hValid.exportExact)
  have hExtract :
      pack wordBase ((tr.words.drop (width m s * (s.degree+j))).take (width m s)) % m =
        diagonal (weightList m s v tr) (inverseList m s tr) (s.degree+j) % m := by
    simpa [weightList, inverseList, width] using he
  simp only [packedShift]
  rw [hExtract]
  refine congr_trans (residue_cong hm _) ?_
  have hSum := congr_trans (residue_cong hm (diagonal (weightList m s v tr) (inverseList m s tr)
    (s.degree+j) : Int)) (diagonal_shift hm s v tr hj)
  rw [residue_ofNat] at hSum
  have hBary := congr_mul (congr_refl (m : Int)
    (tr.scaleInv^s.degree * factors s.lambda (s.alpha+s.lambda*j) (grid s.degree))) hSum
  refine congr_trans hBary ?_
  exact shift_formula_progression s hj hSamples hValid.invFactorial hValid.invScale hValid.invBatch

/-- The intended slice is fully in bounds in the padded layout. -/
theorem slice_bounds (m : Nat) (s : Shift) {j : Nat} (hj : j < s.count) :
    width m s * (s.degree+j) + width m s ≤ width m s * (2*s.degree+s.count) := by
  rw [← Nat.mul_succ]
  exact Nat.mul_le_mul_left _ (by omega)

theorem padded_slice_length {m : Nat} {s : Shift} {buf : List Nat}
    (hLen : buf.length = width m s * (2*s.degree+s.count)) {j : Nat} (hj : j < s.count) :
    ((buf.drop (width m s*(s.degree+j))).take (width m s)).length = width m s := by
  apply List.length_take_of_le
  rw [List.length_drop, hLen]
  have h := slice_bounds m s hj
  omega

end TileComposition
