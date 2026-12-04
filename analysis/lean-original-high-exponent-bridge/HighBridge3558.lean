import PellPhases3558
import RemainingCharts3563

namespace HighBridge3558

open SyncResidues
open ChartAdapter
open Chart3563 (Pair Spec Checked layer shift)

def checks (seed : Pair) (specs : List Spec) : Bool :=
  specs.all (fun d => decide (Checked seed d))

def bRows (m : Nat) (state : State) : List Nat :=
  state.rows.map fun row => (row.b+3)%m

/-- Certified synchronization can tighten an absolute exponent mask.
    The requested modulus must divide the final quotient modulus. -/
theorem project_b {mask : Mask} {seed : Pair} {specs : List Spec} {m : Nat}
    (ha : 0 < mask.aMod) (hb : 0 < mask.bMod)
    (hc : checks seed specs = true)
    (hd : m ∣ (run mask seed specs).moduli.b)
    {a b j : Nat} (ha8 : 8 ≤ a) (hb3 : 3 ≤ b) (hm : mask.Matches a b)
    (he : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) :
    b%m ∈ bRows m (run mask seed specs) := by
  have hv : ∀ l ∈ specs.map (layer seed), Valid (Solution mask seed) l := by
    intro l hl
    obtain ⟨d, hd', rfl⟩ := List.mem_map.mp hl
    exact layer_valid (of_decide_eq_true ((List.all_eq_true.mp hc) d hd'))
  have hi : Survives (Solution mask seed) mask.initial :=
    fun _ h => mask_to_initial ha hb h.1
  have hmpos : Positive mask.initial.moduli := ⟨ha,hb,Nat.zero_lt_one⟩
  let x : Row := ⟨a-8,b-3,j⟩
  have hx : Solution mask seed x := by
    change mask.Matches (a-8+8) (b-3+3) ∧
      (3:Int)^(a-8+8) + (5:Int)^(b-3+3) = (walk shift j seed).1
    rw [Nat.sub_add_cancel ha8,Nat.sub_add_cancel hb3]
    exact ⟨hm,he⟩
  have hrun := replay_preserves (specs.map (layer seed)) mask.initial hmpos hi hv x hx
  apply List.mem_map.mpr
  refine ⟨canon (run mask seed specs).moduli x,hrun,?_⟩
  change ((b-3) % (run mask seed specs).moduli.b + 3) % m = b % m
  rw [Nat.add_mod_eq_add_mod_right 3 (Nat.mod_mod_of_dvd _ hd), Nat.sub_add_cancel hb3]

def Routes (mask : Mask) (seed : Pair) (specs : List Spec) (allowed : List Nat) : Prop :=
  checks seed specs = true ∧
    60 ∣ (run mask seed specs).moduli.b ∧
    (bRows 60 (run mask seed specs)).all (fun r => decide (r ∈ allowed)) = true

theorem transfer_b {mask : Mask} {seed : Pair} {specs : List Spec} {allowed : List Nat}
    (ha : 0 < mask.aMod) (hb : 0 < mask.bMod) (route : Routes mask seed specs allowed)
    {a b j : Nat} (ha8 : 8 ≤ a) (hb3 : 3 ≤ b) (hm : mask.Matches a b)
    (he : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) :
    b%60 ∈ allowed := by
  have hx := project_b ha hb route.1 route.2.1 ha8 hb3 hm he
  exact of_decide_eq_true ((List.all_eq_true.mp route.2.2) _ hx)

def parityMask (aa bb : Nat) : Mask := ⟨4,2,[(aa,bb)]⟩
def evenMask : Mask := parityMask 2 0
def oddAMask : Mask := parityMask 3 0
def oddBMask : Mask := parityMask 3 1

def evenAllowed : List Nat := [2]
def oddAllowed : List Nat := [2,22]

def oddBSpecs : List Spec := [⟨275,⟨20,5,5⟩⟩,⟨61,⟨10,30,6⟩⟩]
def evenSpecs : List Spec := oddBSpecs ++ [⟨16,⟨4,4,1⟩⟩]
def oddSpecs : List Spec := [⟨275,⟨20,5,5⟩⟩,⟨63,⟨6,6,3⟩⟩,⟨16,⟨4,4,2⟩⟩,⟨41,⟨8,20,21⟩⟩]

set_option maxRecDepth 8192 in
theorem oddB_receipt : checks (32,452) oddBSpecs = true ∧
    (run oddBMask (32,452) oddBSpecs).rows = [] := by decide

set_option maxRecDepth 8192 in
theorem even34_receipt : Routes evenMask (34,754) evenSpecs evenAllowed := by
  unfold Routes
  decide

set_option maxRecDepth 8192 in
theorem even274_receipt : Routes evenMask (274,15874) evenSpecs evenAllowed := by
  unfold Routes
  decide

set_option maxRecDepth 8192 in
theorem odd112_receipt : Routes oddAMask (112,5812) oddSpecs oddAllowed := by
  unfold Routes
  decide

set_option maxRecDepth 8192 in
theorem odd52_receipt : Routes oddAMask (52,2032) oddSpecs oddAllowed := by
  unfold Routes
  decide

set_option maxRecDepth 8192 in
/-- Omitting mod 16 leaves the modulus of b at 30 for the (34,754) route. -/
theorem omitted16 :
    (run evenMask (34,754) (evenSpecs.take 2)).moduli.b = 30 ∧
    ¬ Routes evenMask (34,754) (evenSpecs.take 2) evenAllowed := by
  unfold Routes
  decide

theorem walk_matches_chart (j : Nat) (seed : Pair) :
    PellReduction3558.walk PellPhases3558.chartStep j seed =
    walk shift j seed := by
  induction j generalizing seed with
  | zero => rfl
  | succ j ih => exact ih _

private theorem label_ge32 {a b : Nat} (ha : 8 ≤ a) :
    32 ≤ (3:Int)^a + (5:Int)^b := by
  have h3 : (3:Int)^a = 6561 * (3:Int)^(a-8) := by
    calc
      _ = (3:Int)^(8+(a-8)) := congrArg (fun n : Nat => (3:Int)^n) (by omega)
      _ = _ := by rw [Int.pow_add]; rfl
  have hp : 0 < (3:Int)^(a-8) := Int.pow_pos (by decide)
  have hb : 0 ≤ (5:Int)^b := Int.pow_nonneg (by decide)
  omega

private theorem match_parity {a b u v : Nat} (ha : a%4 = u) (hb : b%2 = v) :
    (parityMask u v).Matches a b := by
  simp [Mask.Matches, parityMask, ha, hb]

/-- The original high-exponent square condition supplies an exact masked
    chart equation in the already verified four-chart interface. -/
theorem original_high_to_four (a b : Nat) (r : Int) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h : PellReduction3558.SquareTest ((3:Int)^a+(5:Int)^b) r) :
    ∃ j : Nat, RemainingCharts3563.NativeHighChart a b j := by
  obtain ⟨i,j,hEq,hc⟩ := PellPhases3558.original_high_to_coarse_phase a b r ha hb (label_ge32 ha) h
  rw [walk_matches_chart] at hEq
  rcases hc with ⟨hi,h4,h2⟩ | ⟨hi,h4,h2⟩ | ⟨hi,h4,h2⟩
  · have e : i = (0 : Fin 6) := Fin.ext hi
    subst i
    exact False.elim (excludes (by decide) (by decide)
      oddB_receipt.1 oddB_receipt.2 ha hb (match_parity h4 h2) hEq)
  · rcases hi with hi|hi
    · have e : i = (2 : Fin 6) := Fin.ext hi
      subst i
      have h60 := transfer_b (by decide) (by decide) even34_receipt ha hb (match_parity h4 h2) hEq
      have hm : b%60 = 2 := by simpa [evenAllowed] using h60
      exact ⟨j,Or.inl ⟨h4,hm,Or.inl hEq⟩⟩
    · have e : i = (5 : Fin 6) := Fin.ext hi
      subst i
      have h60 := transfer_b (by decide) (by decide) even274_receipt ha hb (match_parity h4 h2) hEq
      have hm : b%60 = 2 := by simpa [evenAllowed] using h60
      exact ⟨j,Or.inl ⟨h4,hm,Or.inr hEq⟩⟩
  · rcases hi with hi|hi
    · have e : i = (3 : Fin 6) := Fin.ext hi
      subst i
      have h60 := transfer_b (by decide) (by decide) odd112_receipt ha hb (match_parity h4 h2) hEq
      have hm : b%60 = 2 ∨ b%60 = 22 := by simpa [oddAllowed] using h60
      exact ⟨j,Or.inr ⟨h4,hm,Or.inl hEq⟩⟩
    · have e : i = (4 : Fin 6) := Fin.ext hi
      subst i
      have h60 := transfer_b (by decide) (by decide) odd52_receipt ha hb (match_parity h4 h2) hEq
      have hm : b%60 = 2 ∨ b%60 = 22 := by simpa [oddAllowed] using h60
      exact ⟨j,Or.inr ⟨h4,hm,Or.inr hEq⟩⟩

theorem original_high_excluded (a b : Nat) (r : Int) (ha : 8 ≤ a) (hb : 3 ≤ b) :
    ¬ PellReduction3558.SquareTest ((3:Int)^a+(5:Int)^b) r := by
  intro h
  obtain ⟨j,hj⟩ := original_high_to_four a b r ha hb h
  exact RemainingCharts3563.all_four_chart_cores a b j ha hb hj

#print axioms project_b
#print axioms transfer_b
#print axioms oddB_receipt
#print axioms even34_receipt
#print axioms even274_receipt
#print axioms odd112_receipt
#print axioms odd52_receipt
#print axioms omitted16
#print axioms original_high_to_four
#print axioms original_high_excluded

end HighBridge3558
