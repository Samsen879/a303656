import Retiling
import Denominators

open ProgressionRetiling ReceiptFold

namespace RetilingControls

def whole (n : Nat) : SmallerFactor.Progression := ⟨1, 1, n⟩
def claimed (n j : Nat) : Nat := modProduct 143 (classTerms 1 1 n 4 j)
def shortClass (j : Nat) : Nat :=
  if j = 2 then modProduct 143 (List.range' 3 2 4) else claimed 11 j

/-- A composite modulus and a genuine short tile. The class products are
45, 120, 21, and 32 modulo 143. -/
theorem composite_positive :
    (List.range 4).map (classLength 10 4) = [3, 3, 2, 2] ∧
    (List.range 4).map (claimed 10) = [45, 120, 21, 32] ∧
    product 143 1 1 10 = 32 ∧ Nat.gcd 32 143 = 1 := by decide

theorem shortened_consecutive :
    modProduct 143 [product 143 1 1 4, product 143 5 1 4, product 143 9 1 2] = 32 := by decide

/-- Derive the earlier ledger's authenticity proposition from independently exact class residues. -/
theorem toy_receipt_authentic :
    SmallerFactor.Authentic 143 (whole 10) [⟨⟨0, 0, 0, 10⟩, 32⟩] := by
  intro receipt hr
  have he : receipt = ⟨⟨0, 0, 0, 10⟩, 32⟩ := List.mem_singleton.mp hr
  subst receipt
  exact authentic_clip_from_classes (by decide : 0 < 4) (claimed 10) (fun _ _ => rfl) (by decide)

theorem toy_receipt_unit :
    SmallerFactor.reportUnit 143 (whole 10) [⟨⟨0, 0, 0, 10⟩, 32⟩] = true := by decide

/-- Shortening just class 2 loses index 10, whose factor is 11. -/
theorem missing_index :
    10 ∈ classIndices 11 4 2 ∧ 10 ∉ List.range' 2 2 4 ∧
    modProduct 143 ((List.range 4).map shortClass) = 32 ∧
    product 143 1 1 11 = 66 ∧ Nat.gcd 66 143 = 11 := by decide

theorem missing_index_breaks_authenticity :
    SmallerFactor.reportUnit 143 (whole 11) [⟨⟨0, 0, 0, 11⟩, 32⟩] = true ∧
    ¬ SmallerFactor.Authentic 143 (whole 11) [⟨⟨0, 0, 0, 11⟩, 32⟩] := by
  refine ⟨by decide, ?_⟩
  intro h
  have he := h ⟨⟨0, 0, 0, 11⟩, 32⟩ List.mem_cons_self
  change 32 = 66 at he
  exact (by decide : (32 : Nat) ≠ 66) he

def toyCalls : List InterpolationDenominators.Shift :=
  [⟨2, 5, 2, 4⟩, ⟨2, 2, 3, 1⟩]

theorem composite_denominator_units : InterpolationDenominators.Units 143 4 toyCalls := by
  rw [InterpolationDenominators.units_iff_one_gcd]
  refine ⟨by decide, ?_, by decide⟩
  intro s hs _
  simp only [toyCalls, List.mem_cons, List.not_mem_nil, or_false] at hs
  rcases hs with rfl | rfl <;> decide

theorem nonunit_denominator :
    Nat.gcd 4 65 = 1 ∧ Nat.gcd 2 65 = 1 ∧ Nat.gcd 10 65 = 5 ∧
    ¬ InterpolationDenominators.Units 65 4 toyCalls := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  intro h
  have hDen := h.2.2 10 (by decide)
  exact (by decide : Nat.gcd 10 65 ≠ 1) hDen

/-- The published shape, checked only as arithmetic on the given lengths. -/
theorem published_lengths :
    (16777233 : Nat) / 4096 = 4096 ∧ (16777233 : Nat) % 4096 = 17 ∧
    (List.range 4).map (classLength 16777233 4) = [4194309, 4194308, 4194308, 4194308] := by decide

end RetilingControls

#print axioms ProgressionRetiling.product_split
#print axioms ProgressionRetiling.product_double
#print axioms ProgressionRetiling.modProduct_flatMap
#print axioms ProgressionRetiling.consecutive_fold
#print axioms ProgressionRetiling.class_rank_lt_iff
#print axioms ProgressionRetiling.mem_classIndices
#print axioms ProgressionRetiling.disjoint_retiling
#print axioms ProgressionRetiling.residue_fold
#print axioms ProgressionRetiling.authentic_clip_from_classes
#print axioms InterpolationDenominators.Shift.mem_batch_iff
#print axioms InterpolationDenominators.gcd_batch_iff
#print axioms InterpolationDenominators.units_iff_one_gcd
#print axioms InterpolationDenominators.units_of_divisor_floor
#print axioms RetilingControls.composite_positive
#print axioms RetilingControls.shortened_consecutive
#print axioms RetilingControls.toy_receipt_authentic
#print axioms RetilingControls.toy_receipt_unit
#print axioms RetilingControls.missing_index
#print axioms RetilingControls.missing_index_breaks_authenticity
#print axioms RetilingControls.composite_denominator_units
#print axioms RetilingControls.nonunit_denominator
#print axioms RetilingControls.published_lengths
