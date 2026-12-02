import Partition

namespace LabelCube

/-- Exact integer points in the real half-open rational window (L/D,U/D]. -/
def integerWindow (L U D : Int) : List Int :=
  (List.range ((U/D-L/D).toNat)).map (fun (i : Nat) => L/D+(i : Int)+1)

theorem mem_integerWindow (L U D n : Int) (pos : 0<D) :
    n ∈ integerWindow L U D ↔ L<D*n ∧ D*n≤U := by
  unfold integerWindow
  rw [Int.mul_comm D n,← Int.ediv_lt_iff_lt_mul pos,← Int.le_ediv_iff_mul_le pos]
  constructor
  · intro h
    obtain ⟨i,hi,e⟩ := List.mem_map.mp h
    have ht := List.mem_range.mp hi
    omega
  · rintro ⟨low,high⟩
    let i := (n-L/D-1).toNat
    refine List.mem_map.mpr ⟨i,List.mem_range.mpr ?_,?_⟩ <;> dsimp only [i] <;> omega

def sumParts (ns : List Int) (p : Int → Parts) : Parts :=
  ⟨sumOver ns (fun n => (p n).equal),sumOver ns (fun n => (p n).mixed),
    sumOver ns (fun n => (p n).distinct)⟩

theorem window_partition (xs : List α) (shift : α → Int) (w : Int → α → Nat)
    (L U D : Int) :
    sumParts (integerWindow L U D) (fun n => direct xs shift (w n))=
      sumParts (integerWindow L U D) (fun n => grouped xs shift (w n)) := by
  have h : (fun n => direct xs shift (w n))=(fun n => grouped xs shift (w n)) :=
    funext (fun n => exact_partition xs shift (w n))
  rw [h]

theorem window_cube (xs : List α) (shift : α → Int) (w : Int → α → Nat)
    (L U D : Int) :
    sumOver (integerWindow L U D) (fun n => (sumOver xs (w n))^3)=
      (sumParts (integerWindow L U D) (fun n => grouped xs shift (w n))).total := by
  simp only [sumParts,Parts.total,← sum_add]
  apply sum_congr
  intro n _
  exact label_cube xs shift (w n)

end LabelCube
