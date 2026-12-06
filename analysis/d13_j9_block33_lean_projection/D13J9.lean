import ProgressionExclusion
import OrderBridge
import Fermat

namespace D13J9

open SmallerFactor PrimewiseOrder

inductive Block where
  | b30 | b31 | b33
  deriving DecidableEq

/-- The second block in either source allocation. The first is always block 31. -/
inductive Neighbor where
  | b30 | b33

def Neighbor.block : Neighbor → Block
  | .b30 => .b30
  | .b33 => .b33

def Neighbor.order : Neighbor → Nat
  | .b30 => 2736
  | .b33 => 8208

def branch : Block → Progression
  | .b30 => ⟨296728551649, 5472, 68288037381⟩
  | .b31 => ⟨296728570193, 93024, 4016943376⟩
  | .b33 => ⟨296728557121, 16416, 22762679127⟩

def residue : Block → Nat
  | .b30 | .b33 => 1
  | .b31 => 56849

def scale : Nat := 44207255603145529268429377537
def physicalLow : Nat := 6052340913597920775225260228174851431103096879347420921089
def physicalHigh : Nat := 6182504721181719864649965336131991909024182184542026695705
def quotientLow : Nat := 136908315864042726519841683356
def quotientHigh : Nat := 139852715053901899673197607380
def floor : Nat := 296728550909
def smallerCap : Nat := 373968869097284
def rootModulus : Nat := 3^19
def signedRoot : Nat := 772140047

theorem signed_root_of_archived_root :
    rootModulus = 1162261467 ∧
    50031545098999707 % rootModulus = 0 ∧
    (689008353381608 * (1 + 3^18)) % rootModulus = signedRoot := by decide

theorem branch_window (b : Block) : ExactWindow (branch b) floor smallerCap (residue b) := by
  cases b <;> exact ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

theorem cap_arithmetic :
    smallerCap * smallerCap ≤ quotientHigh ∧
    quotientHigh < (smallerCap + 1) * (smallerCap + 1) := by decide

theorem cut_to_quotient {e u : Nat}
    (hEq : e = scale * u) (hCut : physicalLow ≤ e ∧ e ≤ physicalHigh) :
    quotientLow ≤ u ∧ u ≤ quotientHigh := by
  obtain ⟨hLow, hHigh⟩ := hCut
  have hLowCheck : scale * (quotientLow - 1) < physicalLow := by decide
  have hHighCheck : physicalHigh / scale = quotientHigh := by decide
  constructor
  · apply Classical.byContradiction
    intro hNot
    have hMul := Nat.mul_le_mul_left scale (show u ≤ quotientLow - 1 by omega)
    omega
  · rw [← hHighCheck]
    apply (Nat.le_div_iff_mul_le (by decide : 0 < scale)).mpr
    rw [Nat.mul_comm, ← hEq]
    exact hHigh

theorem quotient_cut_iff {e u : Nat} (hEq : e = scale * u) :
    (physicalLow ≤ e ∧ e ≤ physicalHigh) ↔ (quotientLow ≤ u ∧ u ≤ quotientHigh) := by
  refine ⟨cut_to_quotient hEq, ?_⟩
  intro ⟨hLow, hHigh⟩
  rw [hEq]
  exact ⟨Nat.le_trans (by decide) (Nat.mul_le_mul_left scale hLow),
    Nat.le_trans (Nat.mul_le_mul_left scale hHigh) (by decide)⟩

private theorem residue_one_of_sub_dvd {x m : Nat} (hx : 0 < x) (hm : 1 < m)
    (h : m ∣ x - 1) : x % m = 1 := by
  obtain ⟨j, hj⟩ := h
  exact Nat.mod_eq_iff.mpr (Or.inr ⟨hm, j, by omega⟩)

private theorem left_residue_of_product {p q m a : Nat} (hq : q % m = 1)
    (h : (p * q) % m = a) : p % m = a := by
  rwa [Nat.mul_mod, hq, Nat.mul_one, Nat.mod_mod] at h

private theorem mod_eq_of_le_of_dvd_sub {x y m : Nat} (hle : y ≤ x)
    (hd : m ∣ x - y) : x % m = y % m := by
  obtain ⟨i, hi⟩ := hd
  have h : x = y + m * i := by omega
  rw [h, Nat.add_mul_mod_self_left]

theorem mod_lcm_eq_of_mod_eq {x y m n : Nat}
    (hm : x % m = y % m) (hn : x % n = y % n) : x % Nat.lcm m n = y % Nat.lcm m n := by
  rcases Nat.le_total y x with hle | hle
  · apply mod_eq_of_le_of_dvd_sub hle
    exact Nat.lcm_dvd (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hm))
      (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hn))
  · symm
    apply mod_eq_of_le_of_dvd_sub hle
    exact Nat.lcm_dvd (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hm.symm))
      (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hn.symm))

theorem pivot_crt {p : Nat} (h9 : p % 9 = 5) (h32 : p % 32 = 17) (h323 : p % 323 = 1) :
    p % 93024 = 56849 := by
  have hm9 : p % 9 = 56849 % 9 := h9
  have hm32 : p % 32 = 56849 % 32 := h32
  have hm323 : p % 323 = 56849 % 323 := h323
  have h := mod_lcm_eq_of_mod_eq (mod_lcm_eq_of_mod_eq hm9 hm32) hm323
  change p % 93024 = 56849 at h
  exact h

/-- The arithmetic inputs supplied by the original candidate classification and block data.
The half-period is the outer factor's Euler-criterion consequence. -/
structure CandidatePair (stock : Block → Nat) (e p q : Nat) (s : Neighbor) : Prop where
  factorization : e = scale * (p * q)
  physical : physicalLow ≤ e ∧ e ≤ physicalHigh
  sign32 : e % 32 = 17
  root : e % rootModulus = signedRoot
  pFloor : floor ≤ p
  qFloor : floor ≤ q
  pStock : p ∣ stock .b31
  qStock : q ∣ stock s.block
  pOrder : ExactOrder 3 p 5168
  pPrime : IsPrime p
  qPrime : IsPrime q
  qOrder : ExactOrder 3 q s.order
  qHalfPeriod : 3^((q - 1) / 2) % q = 1

theorem signed_progressions {stock : Block → Nat} {e p q : Nat} {s : Neighbor}
    (h : CandidatePair stock e p q s) :
    p % (branch .b31).step = residue .b31 ∧ q % (branch s.block).step = residue s.block := by
  have hqLarge : 2 < q := Nat.lt_of_lt_of_le (by decide : 2 < floor) h.qFloor
  have hOdd : q % 2 = 1 := by
    by_cases hz : q % 2 = 0
    · exact False.elim (h.qPrime.2 2 (by decide) hqLarge (Nat.dvd_of_mod_eq_zero hz))
    · have hlt := Nat.mod_lt q (by decide : 0 < 2)
      omega
  have hqStep : (branch s.block).step = 2 * s.order := by cases s <;> rfl
  have hqHalfOrder := (h.qOrder.2 ((q - 1) / 2)).mp h.qHalfPeriod
  have hqDiv : (branch s.block).step ∣ q - 1 := by
    obtain ⟨j, hj⟩ := hqHalfOrder
    have hqEven : q - 1 = 2 * ((q - 1) / 2) := by omega
    exact ⟨j, by rw [hqStep, hqEven, hj, Nat.mul_assoc]⟩
  have hqMod : q % (branch s.block).step = 1 :=
    residue_one_of_sub_dvd (by omega) (by cases s <;> decide) hqDiv
  have hq9 := one_mod_divisor (by decide : 1 < 9) (show 9 ∣ (branch s.block).step by
    cases s <;> decide) hqMod
  have hq32 := one_mod_divisor (by decide : 1 < 32) (show 32 ∣ (branch s.block).step by
    cases s <;> decide) hqMod
  have h9e : e % 9 = 5 := by
    rw [← Nat.mod_mod_of_dvd e (by decide : 9 ∣ rootModulus), h.root]
    decide
  have h9 : (p * q) % 9 = 5 := by
    rwa [h.factorization, Nat.mul_mod, (by decide : scale % 9 = 1), Nat.one_mul, Nat.mod_mod] at h9e
  have h32e := h.sign32
  have h32 : (p * q) % 32 = 17 := by
    rwa [h.factorization, Nat.mul_mod, (by decide : scale % 32 = 1), Nat.one_mul, Nat.mod_mod] at h32e
  have hpLarge : 3 < p := Nat.lt_of_lt_of_le (by decide : 3 < floor) h.pFloor
  have hpPeriod : 3^(p - 1) % p = 1 :=
    fermat_from_prime h.pPrime (fun hDvd => by have := Nat.le_of_dvd (by decide : 0 < 3) hDvd; omega)
  have hp323 : p % 323 = 1 :=
    residue_one_of_sub_dvd (Nat.lt_of_lt_of_le (by decide : 0 < floor) h.pFloor) (by decide)
      (Nat.dvd_trans (by decide : 323 ∣ 5168) ((h.pOrder.2 (p - 1)).mp hpPeriod))
  exact ⟨pivot_crt (left_residue_of_product hq9 h9) (left_residue_of_product hq32 h32) hp323,
    by cases s <;> exact hqMod⟩

/-- A true pair lands in the branch of its strictly smaller factor. -/
theorem smaller_factor_branch {stock : Block → Nat} {e p q : Nat} {s : Neighbor}
    (h : CandidatePair stock e p q s) (hBlocks : Nat.gcd (stock .b31) (stock s.block) = 1) :
    (p < q ∧ ∃ i < (branch .b31).count, p = (branch .b31).term i) ∨
    (q < p ∧ ∃ i < (branch s.block).count, q = (branch s.block).term i) := by
  have hp : 1 < p := Nat.lt_of_lt_of_le (by decide : 1 < floor) h.pFloor
  have hCut := (cut_to_quotient h.factorization h.physical).2
  have hMods := signed_progressions h
  rcases Nat.lt_or_gt_of_ne (distinct_of_coprime_blocks hp h.pStock h.qStock hBlocks) with hl | hr
  · exact Or.inl ⟨hl, smaller_address (branch_window _) h.pFloor (Nat.le_of_lt hl)
      hCut cap_arithmetic.2 hMods.1⟩
  · have hCut' : q * p ≤ quotientHigh := Nat.mul_comm p q ▸ hCut
    exact Or.inr ⟨hr, smaller_address (branch_window _) h.qFloor (Nat.le_of_lt hr)
      hCut' cap_arithmetic.2 hMods.2⟩

def reportAll (stock : Block → Nat) (receipts : Block → List Receipt) : Bool :=
  reportUnit (stock .b30) (branch .b30) (receipts .b30) &&
    reportUnit (stock .b31) (branch .b31) (receipts .b31) &&
    reportUnit (stock .b33) (branch .b33) (receipts .b33)

theorem reportAll_iff (stock : Block → Nat) (receipts : Block → List Receipt) :
    reportAll stock receipts = true ↔
      ∀ b, reportUnit (stock b) (branch b) (receipts b) = true := by
  constructor
  · intro h b
    simp only [reportAll, Bool.and_eq_true] at h
    cases b
    · exact h.1.1
    · exact h.1.2
    · exact h.2
  · intro h
    simp [reportAll, h]

/-- Complete authenticated products for all three branches exclude the original candidates
once the source supplies the two exact allocations and signed arithmetic. -/
theorem exclude_original (Original : Nat → Prop) (stock : Block → Nat)
    (receipts : Block → List Receipt)
    (hSource : ∀ e, Original e → ∃ p q s, CandidatePair stock e p q s)
    (hBlocks : ∀ s : Neighbor, Nat.gcd (stock .b31) (stock s.block) = 1)
    (hReport : reportAll stock receipts = true)
    (hAuth : ∀ b, Authentic (stock b) (branch b) (receipts b)) :
    ∀ e, ¬ Original e := by
  intro e he
  have hReports := (reportAll_iff stock receipts).mp hReport
  obtain ⟨p, q, s, h⟩ := hSource e he
  rcases smaller_factor_branch h (hBlocks s) with ⟨_, i, hi, heq⟩ | ⟨_, i, hi, heq⟩
  · exact no_factor_of_reportUnit (hReports .b31) (hAuth .b31) hi
      (Nat.lt_of_lt_of_le (by decide : 1 < floor) h.pFloor) h.pStock heq
  · exact no_factor_of_reportUnit (hReports s.block) (hAuth s.block) hi
      (Nat.lt_of_lt_of_le (by decide : 1 < floor) h.qFloor) h.qStock heq

end D13J9
