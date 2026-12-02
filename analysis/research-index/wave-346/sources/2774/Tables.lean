import Counts

namespace SingularLift

set_option maxRecDepth 20000
set_option maxHeartbeats 0

def rowTable : List (List Nat) :=
  [[0,12,24,0,12,24,0,12,24],
   [0,21,12,0,12,12,0,12,12],
   [0,12,12,0,21,12,0,12,12],
   [0,21,24,0,21,24,0,21,24],
   [0,12,12,0,12,12,0,21,12],
   [0,12,12,0,12,12,0,21,12],
   [0,21,24,0,21,24,0,21,24],
   [0,12,12,0,21,12,0,12,12],
   [0,21,12,0,12,12,0,12,12]]

theorem rows_target3 : (List.range 9).map (rowHist 3)=rowTable := by
  decide +kernel

theorem rows_target6 : (List.range 9).map (rowHist 6)=rowTable := by
  decide +kernel

def expected9 : List Nat := [0,144,144,0,144,144,0,144,144]

theorem matrixNormCounts :
    normProfile9 3=expected9 ∧ normProfile9 6=expected9 := by
  constructor
  · unfold normProfile9 normBin9
    rw [rows_target3]
    decide +kernel
  · unfold normProfile9 normBin9
    rw [rows_target6]
    decide +kernel

theorem liftTotals : (normProfile9 3).sum=864 ∧ (normProfile9 6).sum=864 := by
  rw [matrixNormCounts.1,matrixNormCounts.2]
  decide +kernel

def group3 (p : List Nat) : List Nat :=
  (List.range 3).map (fun r => (List.range 3).foldr
    (fun j acc => p[r+3*j]?.getD 0 + acc) 0)

theorem grouped_mod9 :
    group3 (normProfile9 3)=[0,432,432] ∧ group3 (normProfile9 6)=[0,432,432] := by
  rw [matrixNormCounts.1,matrixNormCounts.2]
  decide +kernel

theorem normBin9_congr {H K : Int} (eq : H%9=K%9) (r : Fin 9) :
    normBin9 H r=normBin9 K r := by
  have same : rowNorms 9 H = rowNorms 9 K := by
    funext a
    unfold rowNorms
    have congr : H%(↑(9:Nat) : Int)=K%(↑(9:Nat) : Int) := eq
    rw [congr]
  rw [normBin9_exact,normBin9_exact,same]

private theorem bin_from_profile (H : Int) (r : Fin 9) :
    (normProfile9 H)[r.val]? = some (normBin9 H r) := by
  simp only [normProfile9,List.getElem?_map]
  have hr : r.val < (List.finRange 9).length := by rw [List.length_finRange]; exact r.isLt
  rw [List.getElem?_eq_getElem hr]
  simp

theorem normBin9_table (H : Int) (h : H%9=3 ∨ H%9=6) (r : Fin 9) :
    normBin9 H r = if r.val%3=0 then 0 else 144 := by
  have indices : ∀ i : Fin 9, expected9[i.val]?=some (if i.val%3=0 then 0 else 144) := by
    decide +kernel
  rcases h with h | h
  · have hw := bin_from_profile 3 r
    rw [matrixNormCounts.1,indices] at hw
    have eq : H%9=(3:Int)%9 := h
    rw [normBin9_congr eq]
    exact (Option.some.inj hw).symm
  · have hw := bin_from_profile 6 r
    rw [matrixNormCounts.2,indices] at hw
    have eq : H%9=(6:Int)%9 := h
    rw [normBin9_congr eq]
    exact (Option.some.inj hw).symm

/-- The physical residue j corresponds to the Frobenius residue 2(j−s−H). -/
def physicalBin9 (H s j : Int) : Nat :=
  normBin9 H ⟨((2*(j-s-H))%9).toNat,by omega⟩

theorem physicalBin9_table (H s j : Int) (h : H%9=3 ∨ H%9=6) :
    physicalBin9 H s j = if j%3=s%3 then 0 else 144 := by
  unfold physicalBin9
  rw [normBin9_table _ h]
  have eq : ((2*(j-s-H))%9).toNat%3=0 ↔ j%3=s%3 := by omega
  change (if ((2*(j-s-H))%9).toNat%3=0 then 0 else 144) =
    (if j%3=s%3 then 0 else 144)
  simp only [eq]

end SingularLift
