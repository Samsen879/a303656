import CoverTransfer
import Transfer3021Data

namespace Transfer3021

open SmallerFactor CoverTransfer ProjectionArithmetic D13Block33

abbrev B : Nat := D13J9.floor

def SignedHeight (s u : Nat) : Prop :=
  sourcePhysicalLo ≤ sourceScale*s*u ∧ sourceScale*s*u ≤ sourcePhysicalHi

theorem signed_height_iff {s u : Nat} (hs : 0 < s) :
    SignedHeight s u ↔ ceilDiv sourcePhysicalLo (sourceScale*s) ≤ u ∧
      u ≤ sourcePhysicalHi/(sourceScale*s) := by
  have hp : 0 < sourceScale*s := Nat.mul_pos (by decide) hs
  rw [SignedHeight, ceilDiv_le_iff hp, Nat.le_div_iff_mul_le hp, Nat.mul_comm u (sourceScale*s)]

theorem literal_heights :
    sourceParams = (sourceScale, B, sourcePhysicalLo, sourcePhysicalHi) ∧
    closedHeight = (ceilDiv sourcePhysicalLo (sourceScale*6529), sourcePhysicalHi/(sourceScale*6529)) ∧
    adverseHeight = (ceilDiv sourcePhysicalLo (sourceScale*55777), sourcePhysicalHi/(sourceScale*55777)) := by
  decide +kernel

theorem closed_archived_gates {u : Nat} (h : u % 323 ∈ closedBands) :
    u % 17 ∈ gates17 ∧ u % 17 ≠ 1 ∧ u % 19 ≠ 1 := by
  have hc : closedBands.all (fun r =>
    decide (r % 17 ∈ gates17 ∧ r % 17 ≠ 1 ∧ r % 19 ≠ 1)) = true := by decide +kernel
  have ht := of_decide_eq_true (List.all_eq_true.mp hc _ h)
  simpa only [Nat.mod_mod_of_dvd u (by decide : 17 ∣ 323),
    Nat.mod_mod_of_dvd u (by decide : 19 ∣ 323)] using ht

inductive Block where
  | b29 | b30 | b31 | b32 | b33 | b35
  deriving DecidableEq

def order : Block → Nat
  | .b29 => 2448
  | .b30 => 2736
  | .b31 => 5168
  | .b32 => 7344
  | .b33 => 8208
  | .b35 => 46512

/-- Explicit source promises on a supplied factor. These include the doubled
order classes needed for 30 and 33 and the inherited residual floor. -/
structure StockFactor (stock : Block → Nat) (b : Block) (p : Nat) : Prop where
  floor_le : B ≤ p
  divides : p ∣ stock b
  order_one : p % order b = 1
  thirty_class : b = .b30 → p % 5472 = 1
  thirtyThree_class : b = .b33 → p % outerStride = 1

inductive Allocation (stock : Block → Nat) (u : Nat) : Prop where
  | singleton (b : Block) : StockFactor stock b u → Allocation stock u
  | pair (a b : Block) (x y : Nat) :
      StockFactor stock a x → StockFactor stock b y → x*y = u → Allocation stock u

private theorem reduce_one {x d k : Nat} (hk : 1 < k) (hd : k ∣ d) (hx : x % d = 1) :
    x % k = 1 := by
  rw [← Nat.mod_mod_of_dvd x hd, hx, Nat.mod_eq_of_lt hk]

private theorem singleton_blocked {b : Block} {u : Nat} (h : u % order b = 1)
    (h17 : u % 17 ≠ 1) (h19 : u % 19 ≠ 1) : False := by
  cases b <;> first
    | exact h17 (reduce_one (by decide) (by decide) h)
    | exact h19 (reduce_one (by decide) (by decide) h)

private theorem shared_order_blocked {a b : Block} {x y k : Nat} (hk : 1 < k)
    (ha : k ∣ order a) (hb : k ∣ order b) (hx : x % order a = 1)
    (hy : y % order b = 1) (hp : x*y % k ≠ 1) : False := by
  apply hp
  rw [Nat.mul_mod, reduce_one hk ha hx, reduce_one hk hb hy]
  simpa only [Nat.one_mul] using Nat.mod_eq_of_lt hk

def From17 (b : Block) : Prop := b = .b29 ∨ b = .b32
def ToCover (b : Block) : Prop := b = .b30 ∨ b = .b33

theorem possible_pairs {a b : Block} {x y : Nat} (hx : x % order a = 1) (hy : y % order b = 1)
    (h17 : (x*y) % 17 ≠ 1) (h19 : (x*y) % 19 ≠ 1) :
    (From17 a ∧ ToCover b) ∨ (From17 b ∧ ToCover a) := by
  cases a <;> cases b <;> unfold From17 ToCover <;> first
    | decide
    | exact False.elim (shared_order_blocked (by decide) (by decide) (by decide) hx hy h17)
    | exact False.elim (shared_order_blocked (by decide) (by decide) (by decide) hx hy h19)

theorem cover30_exact : ExactWindow cover30 B end30 1 := by
  constructor <;> decide +kernel

theorem cover33_exact (l : Lane) :
    ExactWindow (laneProgression l) B (row l).last (row l).residue := by
  cases l <;> constructor <;> decide +kernel

private theorem select_lane {r : Nat} (hr : r ∈ gates17) : ∃ l, r = (row l).gate := by
  have h : gates17.all (fun t => lanes.any (fun l => t == (row l).gate)) = true := by decide
  obtain ⟨l, _, he⟩ := List.any_eq_true.mp (List.all_eq_true.mp h _ hr)
  exact ⟨l, by simpa only [Nat.beq_eq_true_eq] using he⟩

/-- Each covered mod-17 class and the doubled order class determine the
old literal block-33 progression. The cap is inclusive. -/
theorem cover33_subset {p cap : Nat} (hlo : B ≤ p) (hhi : p ≤ cap)
    (hCap : ∀ l : Lane, cap ≤ (row l).last) (hOrder : p % outerStride = 1)
    (hGate : p % 17 ∈ gates17) : ∃ l, OnLane l p := by
  obtain ⟨l, hl⟩ := select_lane hGate
  have hMod := lane_crt (l := l) hOrder hl
  refine ⟨l, (cover33_exact l).address_iff.mp ⟨hlo, Nat.le_trans hhi (hCap l), ?_⟩⟩
  simpa only [laneProgression, (row_geometry l).2.2.1] using hMod

/-- The true unit folds of the archived covers, with the original stock identities. -/
structure NativeCovers (stock : Block → Nat) : Prop where
  stock30 : stock .b30 = modulus30
  stock33 : stock .b33 = modulus33
  unit30 : TrueUnit modulus30 cover30
  unit33 : ∀ l : Lane, TrueUnit modulus33 (laneProgression l)

private def closedCap : Nat := closedHeight.2 / B

theorem closed_cap_fits :
    closedCap = 72187981397655 ∧ closedCap ≤ end30 ∧ ∀ l : Lane, closedCap ≤ (row l).last := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  intro l
  cases l <;> decide +kernel

private theorem route_side {stock : Block → Nat} {a b : Block} {x y u : Nat}
    (hCover : NativeCovers stock) (ha : From17 a) (hb : ToCover b)
    (hx : StockFactor stock a x) (hy : StockFactor stock b y)
    (hyCap : y ≤ closedCap) (he : x*y = u) (hg : u % 17 ∈ gates17) : False := by
  have hyLarge : 1 < y := Nat.lt_of_lt_of_le (by decide : 1 < B) hy.floor_le
  rcases hb with rfl | rfl
  · have hm : InProgression cover30 y :=
      exact_subset cover30_exact (Nat.le_refl _) closed_cap_fits.2.1 (by decide) (by decide)
        ⟨hy.floor_le, hyCap, hy.thirty_class rfl⟩
    exact exclude_member hCover.unit30 hyLarge (hCover.stock30 ▸ hy.divides) hm
  · have hx17 : x % 17 = 1 := by
      rcases ha with rfl | rfl <;> exact reduce_one (by decide) (by decide) hx.order_one
    have hy17 : y % 17 = u % 17 := by
      rw [← he, Nat.mul_mod, hx17, Nat.one_mul, Nat.mod_mod]
    obtain ⟨l, hl⟩ := cover33_subset hy.floor_le hyCap closed_cap_fits.2.2
      (hy.thirtyThree_class rfl) (hy17 ▸ hg)
    exact exclude_member (hCover.unit33 l) hyLarge (hCover.stock33 ▸ hy.divides) hl

/-- For the actual key (6529,1), the archived band premise and literal signed
height suffice to transfer the old covers through both factor orientations. -/
theorem closed_6529 {stock : Block → Nat} {u : Nat} (hCover : NativeCovers stock)
    (hBand : u % 323 ∈ closedBands) (hHeight : SignedHeight 6529 u)
    (hAlloc : Allocation stock u) : False := by
  obtain ⟨hg, h17, h19⟩ := closed_archived_gates hBand
  have hUp : u ≤ closedHeight.2 := by
    rw [literal_heights.2.1]
    exact ((signed_height_iff (by decide)).mp hHeight).2
  cases hAlloc with
  | singleton b h => exact singleton_blocked h.order_one h17 h19
  | pair a b x y hx hy he =>
    have caps := pair_caps (by decide : 0 < B) hx.floor_le hy.floor_le (he ▸ hUp)
    have edges := possible_pairs hx.order_one hy.order_one
      (by simpa only [he] using h17) (by simpa only [he] using h19)
    rcases edges with ⟨ha, hb⟩ | ⟨hb, ha⟩
    · exact route_side hCover ha hb hx hy caps.2 he hg
    · exact route_side hCover hb ha hy hx caps.1 ((Nat.mul_comm y x).trans he) hg

theorem literal_adverse :
    adverseE = sourceScale*55777*adverseU ∧ SignedHeight 55777 adverseU ∧
    adverseE % 32 = 1 ∧
    adverseE % (3^19) = (phaseOneRoot*(1+3^18)) % (3^19) ∧
    adverseU % 323 ∈ adverseBands ∧ adverseU % 17 = 7 ∧ 7 ∉ gates17 := by
  unfold SignedHeight
  decide +kernel

theorem adverse_misses_all_lanes {p : Nat} (h : p % 17 = adverseU % 17) :
    ∀ l : Lane, ¬ OnLane l p := by
  intro l hp
  have he := (lane_label hp).symm.trans (h.trans literal_adverse.2.2.2.2.2.1)
  cases l <;> exact (by decide : _ ≠ 7) he

/-- An actual integer in the order class and the safe height cap for the
uncovered residue. This is a geometric control, with no stock claim. -/
theorem adverse_geometric_point :
    B ≤ 296728589953 ∧ 296728589953 ≤ adverseHeight.2 / B ∧
    (296728589953 : Nat) % outerStride = 1 ∧
    ∀ l : Lane, ¬ OnLane l 296728589953 := by
  exact ⟨by decide, by decide, by decide, adverse_misses_all_lanes (by decide)⟩

end Transfer3021

#print axioms CoverTransfer.true_unit_of_receipt
#print axioms CoverTransfer.exact_subset
#print axioms CoverTransfer.exclude_member
#print axioms CoverTransfer.exclude_pair
#print axioms CoverTransfer.pair_caps
#print axioms Transfer3021.signed_height_iff
#print axioms Transfer3021.literal_heights
#print axioms Transfer3021.closed_archived_gates
#print axioms Transfer3021.possible_pairs
#print axioms Transfer3021.cover30_exact
#print axioms Transfer3021.cover33_exact
#print axioms Transfer3021.cover33_subset
#print axioms Transfer3021.closed_cap_fits
#print axioms Transfer3021.closed_6529
#print axioms Transfer3021.literal_adverse
#print axioms Transfer3021.adverse_misses_all_lanes
#print axioms Transfer3021.adverse_geometric_point
