import RouteProofs
import OrderProofs
import PublishedData

namespace D13Conditional

open ClipLedger ReceiptFold RouteKernel

/-- Terms owned by an interval of original clip IDs, with coalescing permitted. -/
def intervalTerms (terminals : Nat → List Nat) (clip : Clip) : List Nat :=
  (List.range' clip.lo (clip.hi - clip.lo)).flatMap terminals

/-- Semantic receipt premise. The checker supplies geometry, while this supplies the factors. -/
def AuthenticReceiptProducts (m : Nat) (terminals : Nat → List Nat) (rs : List Receipt) : Prop :=
  ∀ receipt ∈ rs,
    receipt.factor % m = exactProduct (intervalTerms terminals receipt.clip) % m

/-- A whole unit report is incompatible with any shared divisor on an authentic covered term. -/
theorem whole_unit_excludes_term {m n claim out clipIndex p u : Nat}
    {original : List Clip} {rs : List Receipt} {terminals : Nat → List Nat}
    (hProducts : AuthenticReceiptProducts m terminals rs)
    (hReport : reportUnit m n claim original rs = some out)
    (hIndex : clipIndex < n) (hPrimeGt : 1 < p) (hBlock : p ∣ m)
    (hTerm : u ∈ terminals clipIndex) (hDiv : p ∣ u) : False := by
  have hCoverage := (reportUnit_sound hReport).2.1.coverage clipIndex
  obtain ⟨clip, hClip, hCovers⟩ := hCoverage.mp hIndex
  obtain ⟨receipt, hMem, hEq⟩ := List.mem_map.mp hClip
  have hRCovers : receipt.clip.Covers clipIndex := by rw [hEq]; exact hCovers
  obtain ⟨hLo, hHi⟩ := hRCovers
  have hID : clipIndex ∈ List.range' receipt.clip.lo (receipt.clip.hi - receipt.clip.lo) :=
    List.mem_range'_1.mpr ⟨hLo, by omega⟩
  have hOccurrence : u ∈ intervalTerms terminals receipt.clip :=
    List.mem_flatMap.mpr ⟨clipIndex, hID, hTerm⟩
  have hFactor : p ∣ receipt.factor := by
    apply (Nat.dvd_mod_iff hBlock).mp
    rw [hProducts receipt hMem]
    exact (Nat.dvd_mod_iff hBlock).mpr (dvd_exactProduct_of_mem hOccurrence hDiv)
  have hReject : reportUnit m n claim original rs = none :=
    reportUnit_none_of_shared_divisor hPrimeGt hBlock hFactor (List.mem_map_of_mem hMem)
  rw [hReject] at hReport
  cases hReport

private theorem zip_map_mem {α β : Type} (f : α → β) {rules : List α} {r : α}
    (hr : r ∈ rules) : (r, f r) ∈ rules.zip (rules.map f) := by
  induction rules with
  | nil => simp at hr
  | cons s ss ih =>
    rcases List.mem_cons.mp hr with h | h
    · subst s
      exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (ih h)

/-- Any route with a matching finite lane contributes its exact edge to the projection. -/
theorem live_edge_mem {period a b : Nat} {gates : List (Nat × List Nat)}
    {rules : List Route} {r : Route} {lane : Nat}
    (hr : r ∈ rules) (hLane : lane ∈ compatibleLanes period a b gates r) :
    r.edge ∈ projectEdges rules (incidence period a b gates rules) := by
  have hNonempty : (!(compatibleLanes period a b gates r).isEmpty) = true := by
    cases h : compatibleLanes period a b gates r with
    | nil => simp [h] at hLane
    | cons _ _ => rfl
  apply List.mem_map.mpr
  exact ⟨(r, compatibleLanes period a b gates r),
    List.mem_filter.mpr ⟨zip_map_mem _ hr, hNonempty⟩, rfl⟩

def nativeU (x : Nat) : Nat := NativeD13.firstU + NativeD13.stepU*x

def nativeClip (x : Nat) : Nat := x / PublishedD13.clipWidth

theorem native_identity :
    NativeD13.firstU = PublishedD13.firstU ∧ NativeD13.stepU = PublishedD13.stepU ∧
    NativeD13.nativeSize = PublishedD13.nativeSize ∧ PublishedD13.wholeEnd = 16001 ∧
    PublishedD13.clipWidth = 2^39 ∧
    (PublishedD13.wholeEnd-1)*PublishedD13.clipWidth < NativeD13.nativeSize ∧
    NativeD13.nativeSize ≤ PublishedD13.wholeEnd*PublishedD13.clipWidth := by
  decide +kernel

theorem selected_modulus_is_block31 :
    StockCover.combinedModulus NativeD13.stock NativeD13.selected = NativeBlock31.modulus := by
  decide +kernel

theorem native_clip_bound {x : Nat} (hx : x < NativeD13.nativeSize) :
    nativeClip x < PublishedD13.wholeEnd :=
  (Nat.div_lt_iff_lt_mul (by decide : 0 < PublishedD13.clipWidth)).mpr
    (Nat.lt_of_lt_of_le hx native_identity.2.2.2.2.2.2)

/-- External allocation classification, at an actual native index. -/
def CandidateAllocationComplete (eligible : Nat → Prop) : Prop :=
  ∀ x, eligible x →
    x < NativeD13.nativeSize ∧
    gatesAt NativeD13.lateGates NativeD13.firstU NativeD13.stepU x = true ∧
    ∃ rule ∈ NativeD13.actualRoutes,
      routeAt rule NativeD13.firstU NativeD13.stepU x = true ∧
      ∀ block ∈ NativeD13.stock, block.id ∈ rule.edge →
        ∃ p, PrimewiseOrder.IsPrime p ∧ p ∣ block.modulus ∧ p ∣ nativeU x

/-- External capture claim about actual terminal lists at original clip IDs. -/
def NativeTerminalComplete (eligible : Nat → Prop) (terminals : Nat → List Nat) : Prop :=
  ∀ x, eligible x → ∀ p, PrimewiseOrder.IsPrime p → p ∣ NativeBlock31.modulus →
    p ∣ nativeU x → PrimewiseOrder.ExactOrder 3 p 5168 →
    nativeU x ∈ terminals (nativeClip x)

theorem candidate_prime31 {eligible : Nat → Prop} {x : Nat}
    (hClassify : CandidateAllocationComplete eligible) (hx : eligible x) :
    ∃ p, PrimewiseOrder.IsPrime p ∧ p ∣ NativeBlock31.modulus ∧
      p ∣ nativeU x ∧ PrimewiseOrder.ExactOrder 3 p 5168 := by
  obtain ⟨_, hGate, rule, hr, hRule, hAllocation⟩ := hClassify x hx
  have hLane := NativeD13.lanes_of_matching_index x rule hr hGate hRule
  have hEdge : rule.edge ∈ NativeD13.actualEdges := live_edge_mem hr hLane
  obtain ⟨block, hStock, hSelected, hOnEdge⟩ :=
    (StockCover.checkCover_iff _ _ _).mp NativeD13.native_cover.1 rule.edge hEdge
  obtain ⟨p, hp, hBlock, hpU⟩ := hAllocation block hStock hOnEdge
  have hSelectedBlock : block ∈ StockCover.selectedBlocks NativeD13.stock NativeD13.selected :=
    List.mem_filter.mpr ⟨hStock, List.contains_iff_mem.mpr hSelected⟩
  have hM : p ∣ StockCover.combinedModulus NativeD13.stock NativeD13.selected :=
    dvd_exactProduct_of_mem (List.mem_map_of_mem hSelectedBlock) hBlock
  rw [selected_modulus_is_block31] at hM
  exact ⟨p, hp, hM, hpU, NativeBlock31.block31_primewise_order hp hM⟩

def reportNativeUnit (claim : Nat) (original : List Clip) (rs : List Receipt) : Option Nat :=
  reportUnit NativeBlock31.modulus PublishedD13.wholeEnd claim original rs

/-- The actual (1,1) conditional exclusion. Every premise is explicit and the endpoint is fixed. -/
theorem whole_unit_excludes_native {eligible : Nat → Prop} {terminals : Nat → List Nat}
    {rs : List Receipt} {original : List Clip} {claim out : Nat}
    (hClassify : CandidateAllocationComplete eligible)
    (hComplete : NativeTerminalComplete eligible terminals)
    (hProducts : AuthenticReceiptProducts NativeBlock31.modulus terminals rs)
    (hWhole : reportNativeUnit claim original rs = some out) :
    ∀ x, ¬ eligible x := by
  intro x hx
  have hBound := native_clip_bound (hClassify x hx).1
  obtain ⟨p, hp, hBlock, hpU, hOrder⟩ := candidate_prime31 hClassify hx
  have hTerm := hComplete x hx p hp hBlock hpU hOrder
  exact whole_unit_excludes_term hProducts hWhole hBound hp.1 hBlock hTerm hpU

end D13Conditional
