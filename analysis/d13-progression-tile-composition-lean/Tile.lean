import TileShift
import Retiling

namespace TileComposition

open CompositeInterpolation PackedConvolution
open InterpolationDenominators (Shift)

-- Levels are zero-based. At level r the stored samples are for P_(2^r).
def outCount (depth count r : Nat) : Nat := if r = depth then count else 2^r+1

def rightShift (depth count r : Nat) : Shift :=
  ⟨2^r, outCount depth count (r+1), (2^r : Nat), (2^depth : Nat)⟩

def leftShift (depth count r : Nat) : Shift :=
  ⟨2^r, outCount depth count (r+1) - (2^r+1), ((2^r+1 : Nat) : Int), 1⟩

structure TileTrace where
  right : Nat → ShiftTrace
  left : Nat → ShiftTrace

/-- Mathematical value at stage r, including the actual final-output truncation and
the direct use of the old sample when j <= h. -/
def value (m a step depth count : Nat) (tr : TileTrace) : Nat → Nat → Nat
  | 0, j => (a + step * (2^depth*j)) % m
  | r+1, j =>
    let right := packedShift m (rightShift depth count r) (tr.right r) j
    let left := if j ≤ 2^r then value m a step depth count tr r j else
      packedShift m (leftShift depth count r) (tr.left r) (j-(2^r+1))
    (left*right) % m

def ValidTile (m a step depth count : Nat) (tr : TileTrace) : Prop :=
  ∀ r < depth,
    ValidShift m (rightShift depth count r) (value m a step depth count tr r) (tr.right r) ∧
    (0 < (leftShift depth count r).count →
      ValidShift m (leftShift depth count r) (value m a step depth count tr r) (tr.left r))

def checkTile (m a step depth count : Nat) (tr : TileTrace) : Bool :=
  (List.range depth).all fun r =>
    let v := value m a step depth count tr r
    let left := leftShift depth count r
    checkShift m (rightShift depth count r) v (tr.right r) &&
      (if left.count = 0 then true else checkShift m left v (tr.left r))

theorem checkTile_sound {m a step depth count : Nat} {tr : TileTrace}
    (h : checkTile m a step depth count tr = true) : ValidTile m a step depth count tr := by
  intro r hr
  have hStage := List.all_eq_true.mp h r (List.mem_range.mpr hr)
  dsimp only at hStage
  obtain ⟨hRight, hLeft⟩ := Bool.and_eq_true_iff.mp hStage
  refine ⟨checkShift_sound hRight, ?_⟩
  intro hn
  rw [if_neg (Nat.ne_of_gt hn)] at hLeft
  exact checkShift_sound hLeft

/-- The stage schedule selects count precisely when the doubled degree reaches the tile width. -/
theorem schedule_matches_engine (depth count r : Nat) :
    outCount depth count (r+1) = if 2*2^r = 2^depth then count else 2*2^r+1 := by
  have he : 2*2^r = 2^(r+1) := by rw [Nat.pow_succ, Nat.mul_comm]
  simp only [outCount, he, Nat.pow_right_inj (by decide : 1 < 2)]

private theorem cong_nat_mod (m n : Nat) :
    Cong m (((n % m) : Nat) : Int) (n : Int) := by
  apply congr_iff_emod.mpr
  have he : (((n % m) : Nat) : Int) = (n : Int) % (m : Int) := rfl
  rw [he, Int.emod_emod]

theorem stage_correct {m a step depth count : Nat} {tr : TileTrace} (hm : 0 < m)
    (hValid : ValidTile m a step depth count tr) {r : Nat} (hr : r ≤ depth)
    {j : Nat} (hj : j < outCount depth count r) :
    Cong m (value m a step depth count tr r j : Int)
      (progression a step (2^r) ((2^depth : Nat)*j)) := by
  induction r generalizing j with
  | zero =>
    simpa [value, progression, Int.natCast_add, Int.natCast_mul] using
      cong_nat_mod m (a + step * (2^depth*j))
  | succ r ih =>
    have hr' : r < depth := by omega
    have hNot : r ≠ depth := by omega
    have hOld : ∀ i < 2^r+1, Cong m (value m a step depth count tr r i : Int)
        (progression a step (2^r) ((2^depth : Nat)*i)) := by
      intro i hi
      exact ih (by omega) (by simpa [outCount, hNot] using hi)
    let v := value m a step depth count tr r
    have hRight : Cong m (packedShift m (rightShift depth count r) (tr.right r) j : Int)
        (progression a step (2^r) ((2^depth : Nat)*j + (2^r : Nat))) := by
      have hh := packedShift_correct hm (rightShift depth count r) v (tr.right r)
        (hValid r hr').1 (j := j) hj (a : Int) (step : Int) 1 (by
          intro i hi
          obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hi
          have hl := List.mem_range.mp hk
          simpa [v, rightShift, Int.ofNat_eq_natCast] using hOld k hl)
      simpa [rightShift, Int.add_comm] using hh
    let left := if j ≤ 2^r then v j else
      packedShift m (leftShift depth count r) (tr.left r) (j-(2^r+1))
    have hLeft : Cong m (left : Int) (progression a step (2^r) ((2^depth : Nat)*j)) := by
      by_cases hJ : j ≤ 2^r
      · simpa [left, v, hJ] using hOld j (by omega)
      · have ht : j-(2^r+1) < (leftShift depth count r).count := by
          unfold leftShift
          change j-(2^r+1) < outCount depth count (r+1) - (2^r+1)
          omega
        have hl := packedShift_correct hm (leftShift depth count r) v (tr.left r)
          ((hValid r hr').2 (Nat.zero_lt_of_lt ht)) ht (a : Int) (step : Int) (2^depth : Nat) (by
            intro i hi
            obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hi
            have hd := List.mem_range.mp hk
            simpa [v, leftShift, Int.ofNat_eq_natCast] using hOld k hd)
        have he : (((2^r+1 : Nat) : Int) + ((j-(2^r+1) : Nat) : Int)) = (j : Int) := by omega
        simpa only [left, if_neg hJ, leftShift, Int.one_mul, he] using hl
    have hProduct := stage_double hLeft hRight
    have hRes := congr_trans (cong_nat_mod m (left * packedShift m (rightShift depth count r) (tr.right r) j))
      (by simpa only [Int.natCast_mul] using hProduct)
    have hDegree : 2*2^r = 2^(r+1) := by rw [Nat.pow_succ, Nat.mul_comm]
    rw [hDegree] at hRes
    exact hRes

private theorem exact_nat_progression (a step h x : Nat) :
    progression a step h x =
      (ReceiptFold.exactProduct (List.range' (a+step*x) h step) : Int) := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [progression, List.range'_concat, ReceiptFold.exactProduct_append, ih]
    simp only [ReceiptFold.exactProduct, Nat.mul_one, Int.natCast_add, Int.natCast_mul]
    grind

/-- Relate the signed interpolation polynomial to the earlier exact natural progression fold. -/
theorem residue_progression (m a step h x : Nat) :
    residue m (progression a step h x) = ProgressionRetiling.product m (a+step*x) step h := by
  rw [exact_nat_progression, residue_ofNat, ProgressionRetiling.product, ReceiptFold.modProduct_exact]

def tileResult (m a step depth n : Nat) (tr : TileTrace) : Nat :=
  let d := 2^depth
  let q := n/d
  ReceiptFold.modProduct m (((List.range q).map (value m a step depth q tr depth)) ++
    [ProgressionRetiling.product m (a+step*(d*q)) step (n%d)])

/-- Compose every packed shift and doubling, then the full groups and the exact shortened tail. -/
theorem tile_correct {m a step depth n : Nat} {tr : TileTrace} (hm : 0 < m)
    (hValid : ValidTile m a step depth (n/2^depth) tr) :
    tileResult m a step depth n tr = ProgressionRetiling.product m a step n := by
  unfold tileResult
  dsimp only
  rw [ProgressionRetiling.consecutive_fold m a step n (2^depth)]
  congr 2
  apply List.map_congr_left
  intro j hj
  have hJ : j < outCount depth (n/2^depth) depth := by simpa [outCount] using List.mem_range.mp hj
  have hv := residue_eq_of_cong (stage_correct hm hValid (Nat.le_refl depth) hJ)
  rw [residue_ofNat, ← Int.natCast_mul, residue_progression] at hv
  have hb : value m a step depth (n/2^depth) tr depth j < m := by
    cases depth with
    | zero => exact Nat.mod_lt _ hm
    | succ r => exact Nat.mod_lt _ hm
  rwa [Nat.mod_eq_of_lt hb] at hv

/-- Compose checked tiles over all exact residue classes of a progression. -/
theorem tiled_residue_retile {m a step depth n k : Nat} (hm : 0 < m) (hk : 0 < k)
    (tr : Nat → TileTrace)
    (hValid : ∀ r < k, ValidTile m (a+step*r) (step*k) depth
      (ProgressionRetiling.classLength n k r / 2^depth) (tr r)) :
    ReceiptFold.modProduct m ((List.range k).map (fun r =>
      tileResult m (a+step*r) (step*k) depth (ProgressionRetiling.classLength n k r) (tr r))) =
      ProgressionRetiling.product m a step n := by
  rw [ProgressionRetiling.residue_fold m a step n hk]
  congr 1
  apply List.map_congr_left
  intro r hr
  exact tile_correct hm (hValid r (List.mem_range.mp hr))

/-- A reported tile residue supplies the exact arithmetic proposition used by the
smaller-factor receipt ledger once that receipt is linked to the checked model. -/
theorem clip_product_from_tile {m depth : Nat} {r : SmallerFactor.Progression}
    {receipt : SmallerFactor.Receipt} {tr : TileTrace} (hm : 0 < m)
    (hValid : ValidTile m (r.term receipt.clip.lo) r.step depth
      ((receipt.clip.hi-receipt.clip.lo)/2^depth) tr)
    (hLink : receipt.residue = tileResult m (r.term receipt.clip.lo) r.step depth
      (receipt.clip.hi-receipt.clip.lo) tr) :
    receipt.residue = ReceiptFold.modProduct m (r.clipTerms receipt.clip) := by
  rw [hLink, tile_correct hm hValid]
  rfl

end TileComposition
