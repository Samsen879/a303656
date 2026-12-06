import NativePellOrder
import RepairDigits3665

namespace NativeOrderRepair3665

open NativePellOrder
open NestedSplit3557 PellPrimePower RepairDigits3665
open SplitReflection3557 OrderBox ImprovedPanel3665
open UniformOddDepth OddInertNorm

/-- The two-column evaluator used by the Pell certificates has the same
    exact native return predicate as the standalone matrix theorem. -/
theorem evaluator_exact {m : Nat} (hm : 2≤m) (j : Nat) :
    MatrixReturn (y m) j ↔ 2*m∣j :=
  (return_iff_matrix _ _).trans (exact_return hm j)

def modulus : Int := y 11891

theorem order_is_23782 : FundamentalOrder T modulus 23782 :=
  fundamental_order (m:=11891) (by decide)

theorem exact_at_literal_modulus (j : Nat) :
    MatrixReturn modulus j ↔ 23782∣j :=
  evaluator_exact (m:=11891) (by decide) j

private theorem other_old_clear : ¬ Hits [423,709,1551,4717] 23782 := by
  rintro ⟨d,hd,hk⟩
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl <;> exact (by decide : ¬ _∣(23782:Nat)) hk

/-- The repaired order is attained by the original native modulus.
    Its old obstruction is isolated, and the new route gives actual
    positive exact-depth residual witnesses. -/
theorem original_isolated_repair :
    FundamentalOrder T modulus 23782 ∧
      ¬ Native3660.ScalarAdmitted 23782 ∧ ActualRepair modulus 23782 six23Mark ten107 :=
  ⟨order_is_23782,
    (isolated_cylinder 23782 (by decide) other_old_clear).1,
    actual_isolated (by decide) ((exact_at_literal_modulus 23782).mpr (Nat.dvd_refl _))
      (by decide) other_old_clear⟩

/-- The exact published index is a full return at y_11891 and has all
    three original prime-square digits. -/
theorem published_repair_at_index :
    let j : Nat := 529409247004
    MatrixReturn modulus j ∧
    (height (orbit j)-2)%(211:Int)^2=92*211 ∧
    (height (orbit j)-6)%(23:Int)^2=6*23 ∧
    (height (orbit j)-10)%(107:Int)^2=13*107 :=
  ⟨(exact_at_literal_modulus 529409247004).mpr literal_first.1,literal_first.2⟩

private theorem literal_mark {w : Mark} {j : Nat} (hp : j%w.h=w.phase)
    (hz : j%w.lock.prime=0) (hf : w.lock.Fits (height (orbit j))) : Holds w j := by
  have hpos : 0<height (orbit j)-w.lock.shift := by
    have h74 := DoubleClock3634.height_ge74 j
    have h10 := w.shift_le
    omega
  have hd := w.lock.depth_of_fits hf
  unfold Holds
  rw [← w.shift_eq]
  refine ⟨hp,hz,hpos,?_,w.depth_one ▸ hd,
    odd_integer_depth (Int.le_of_lt hpos) w.lock.isPrime w.lock.inert w.lock.odd hd⟩
  simpa only [Lock.Fits,Lock.modulus,w.depth_one,Int.natCast_pow] using hf

theorem published_exact_witnesses :
    let j : Nat := 529409247004
    MatrixReturn modulus j ∧ Holds two211 j ∧ Holds six23Mark j ∧ Holds ten107 j :=
  ⟨published_repair_at_index.1,
    literal_mark (w:=two211) (by decide) (by decide) literal_first.2.1,
    literal_mark (w:=six23Mark) (by decide) (by decide) literal_first.2.2.1,
    literal_mark (w:=ten107) (by decide) (by decide) literal_first.2.2.2⟩

end NativeOrderRepair3665

#print axioms NativeOrderRepair3665.evaluator_exact
#print axioms NativeOrderRepair3665.order_is_23782
#print axioms NativeOrderRepair3665.original_isolated_repair
#print axioms NativeOrderRepair3665.published_repair_at_index
#print axioms NativeOrderRepair3665.published_exact_witnesses
