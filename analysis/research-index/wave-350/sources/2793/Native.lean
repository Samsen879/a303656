import Cut

namespace DyadicShell.Controls

open EvenNorm

def byNorm (labels : List Label) (cap k : Nat) : List (Witness labels) :=
  (bounded labels cap).filter (fun w => w.pair.norm==k)

theorem mem_byNorm {labels : List Label} {cap k : Nat}
    (cover : k<(cap+1)*(cap+1)) (w : Witness labels) :
    w ∈ byNorm labels cap k ↔ w.pair.norm=k := by
  simp only [byNorm,List.mem_filter,mem_bounded,beq_iff_eq]
  refine ⟨And.right,fun eq => ⟨?_,eq⟩⟩
  by_cases h : w.pair.b≤cap
  · exact h
  · have hb : cap+1≤w.pair.b := by omega
    have hs := Nat.mul_le_mul hb hb
    unfold Pair.norm at eq
    omega

def scan (left right : List Label) (h bound cap : Nat) (L U t : Int) :
    List (OffsetOccurrence left right) :=
  ((List.range (bound+1)).filter (fun k => decide (InCut L U t k))).flatMap (fun k =>
    (byNorm left cap (k+h)).flatMap (fun l =>
      (byNorm right cap k).map (fun r => ⟨k,l,r⟩)))

theorem scan_mem {left right : List Label} {h bound cap : Nat} {L U t : Int}
    (cover : bound+h<(cap+1)*(cap+1)) (p : OffsetOccurrence left right) :
    p ∈ scan left right h bound cap L U t ↔ p.n≤bound ∧ InCut L U t p.n ∧ Valid h p := by
  constructor
  · intro hp
    obtain ⟨k,km,block⟩ := List.mem_flatMap.mp hp
    obtain ⟨listed,ins⟩ := List.mem_filter.mp km
    have below := List.mem_range.mp listed
    obtain ⟨l,hl,line⟩ := List.mem_flatMap.mp block
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp line
    have coverLeft : k+h<(cap+1)*(cap+1) := by omega
    have coverRight : k<(cap+1)*(cap+1) := by omega
    exact ⟨by change k≤bound; omega,of_decide_eq_true ins,
      (mem_byNorm coverLeft l).mp hl,(mem_byNorm coverRight r).mp hr⟩
  · rintro ⟨below,ins,valid⟩
    refine List.mem_flatMap.mpr ⟨p.n,List.mem_filter.mpr
      ⟨List.mem_range.mpr (by omega),decide_eq_true ins⟩,?_⟩
    exact List.mem_flatMap.mpr ⟨p.l,(mem_byNorm (by omega) _).mpr valid.1,
      List.mem_map.mpr ⟨p.r,(mem_byNorm (by omega) _).mpr valid.2,
        OddGapBridge.Occurrence.ext rfl rfl rfl⟩⟩

private theorem unique_map (f : α → β) {xs : List α}
    (inj : ∀ ⦃x y⦄, f x=f y → x=y) (h : xs.Nodup) : (xs.map f).Nodup :=
  List.pairwise_map.mpr (h.imp (fun ne eq => ne (inj eq)))

private theorem unique_blocks {xs : List α} {f : α → List β} (key : β → α)
    (h : xs.Nodup) (each : ∀ a, (f a).Nodup) (reads : ∀ a b, b ∈ f a → key b=a) :
    (xs.flatMap f).Nodup := by
  apply List.pairwise_flatMap.mpr
  exact ⟨fun a _ => each a,h.imp (fun {a b} ne x hx y hy eq =>
    ne ((reads a x hx).symm.trans ((congrArg key eq).trans (reads b y hy))))⟩

theorem scan_nodup (left right : List Label) (h bound cap : Nat) (L U t : Int) :
    (scan left right h bound cap L U t).Nodup := by
  apply unique_blocks OddGapBridge.Occurrence.n (List.filter_sublist.nodup List.nodup_range)
  · intro k
    apply unique_blocks OddGapBridge.Occurrence.l (List.filter_sublist.nodup (bounded_nodup _ _))
    · intro l
      exact unique_map _ (fun {_ _} eq => congrArg OddGapBridge.Occurrence.r eq)
        (List.filter_sublist.nodup (bounded_nodup _ _))
    · intro l p hp
      obtain ⟨r,_,rfl⟩ := List.mem_map.mp hp
      rfl
  · intro k p hp
    obtain ⟨l,_,hr⟩ := List.mem_flatMap.mp hp
    obtain ⟨r,_,rfl⟩ := List.mem_map.mp hr
    rfl

def leftFour : List Label := [⟨1,0⟩]
def rightFour : List Label := [⟨1,1⟩]
def leftEight : List Label := [⟨0,0⟩]
def rightEight : List Label := [⟨2,0⟩]

def fourRows := scan leftFour rightFour 4 35 7 6 43 8
def eightRows := scan leftEight rightEight 8 35 7 8 45 10
def fourReduced := scan leftFour rightFour 1 8 3 (-1) 8 0
def eightReduced := scan leftEight rightEight 2 8 3 (-1) 8 0

theorem native_shifts :
    leftFour.map Label.shift=[4] ∧ rightFour.map Label.shift=[8] ∧
    leftEight.map Label.shift=[2] ∧ rightEight.map Label.shift=[10] := by
  decide +kernel

theorem four_exhaustive (p : OffsetOccurrence leftFour rightFour) :
    p ∈ fourRows ↔ InCut 6 43 8 p.n ∧ Valid 4 p := by
  rw [fourRows,scan_mem (by decide)]
  refine ⟨And.right,fun h => ⟨?_,h⟩⟩
  have hi := h.1.2
  omega

theorem eight_exhaustive (p : OffsetOccurrence leftEight rightEight) :
    p ∈ eightRows ↔ InCut 8 45 10 p.n ∧ Valid 8 p := by
  rw [eightRows,scan_mem (by decide)]
  refine ⟨And.right,fun h => ⟨?_,h⟩⟩
  have hi := h.1.2
  omega

theorem native_floors (n : Nat) :
    (27<4*(n : Int) ∧ 4*(n : Int)≤175 ↔ 6<(n : Int) ∧ (n : Int)≤43) ∧
    (35<4*(n : Int) ∧ 4*(n : Int)≤183 ↔ 8<(n : Int) ∧ (n : Int)≤45) := by
  omega

set_option maxRecDepth 16000
set_option maxHeartbeats 0

theorem native_profiles :
    profile fourRows OddGapBridge.Occurrence.n=[4,6,0,0] ∧
    profile eightRows OddGapBridge.Occurrence.n=[3,6,4,0] := by
  decide +kernel

theorem native_chart :
    fourReduced.map (raise 2)=fourRows.filter (fun p => p.n%4==0) ∧
    eightReduced.map (raise 2)=eightRows.filter (fun p => p.n%4==0) := by
  decide +kernel

def endpointRows := scan leftFour rightFour 4 1 3 7 8 8
def excludedEndpointRows := scan leftFour rightFour 4 1 3 8 9 8
def endpointReducedRows := scan leftFour rightFour 1 1 2 (-1) 0 0

theorem endpoint_controls :
    floorCut 2 8 7 = -1 ∧ floorCut 2 8 8=0 ∧ floorCut 2 8 9=0 ∧
    endpointRows.length=1 ∧ endpointRows.map OddGapBridge.Occurrence.n=[0] ∧
    (endpointRows.map (fun p => p.r.pair))=[zeroPair] ∧
    endpointReducedRows.map (raise 2)=endpointRows ∧
    excludedEndpointRows.map OddGapBridge.Occurrence.n=[1] := by
  decide +kernel

theorem no_round_toward_zero :
    InCut 7 8 8 0 ∧ InCut (-1) 0 0 0 ∧ ¬InCut 0 0 0 0 := by
  decide +kernel

end DyadicShell.Controls
