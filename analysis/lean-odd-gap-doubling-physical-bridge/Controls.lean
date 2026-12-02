import Bridge

namespace OddGapBridge.Controls

open EvenNorm

set_option maxRecDepth 16000
set_option maxHeartbeats 0

def Between (L U D : Int) (n : Nat) : Prop := L<D*(n : Int) ∧ D*(n : Int)≤U

instance (L U D : Int) (n : Nat) : Decidable (Between L U D n) := by
  unfold Between
  infer_instance

def scan (left right : List Label) (u : Units) (L U D : Int) (bound cap : Nat) :
    List (Occurrence left right) :=
  ((List.range (bound+1)).filter (fun n => decide (Between L U D n))).flatMap (fun n =>
    (enumerate left u n cap).flatMap (fun w =>
      (enumerate right u n cap).map (fun v => ⟨n,w,v⟩)))

theorem scan_mem {left right : List Label} {u : Units} {L U D : Int} {bound cap : Nat}
    (covers : bound<(cap+1)*(cap+1)) (p : Occurrence left right) :
    p ∈ scan left right u L U D bound cap ↔
      p.n≤bound ∧ Between L U D p.n ∧ p.Valid u := by
  constructor
  · intro hp
    obtain ⟨n,hn,xs⟩ := List.mem_flatMap.mp hp
    have ⟨boundn,inside⟩ := List.mem_filter.mp hn
    have r := List.mem_range.mp boundn
    have coverN : n<(cap+1)*(cap+1) := by omega
    obtain ⟨w,hw,ys⟩ := List.mem_flatMap.mp xs
    obtain ⟨v,hv,rfl⟩ := List.mem_map.mp ys
    exact ⟨by change n≤bound; omega,of_decide_eq_true inside,
      (mem_enumerate coverN w).mp hw,(mem_enumerate coverN v).mp hv⟩
  · rintro ⟨boundn,inside,valid⟩
    have coverN : p.n<(cap+1)*(cap+1) := by omega
    refine List.mem_flatMap.mpr ⟨p.n,List.mem_filter.mpr
      ⟨List.mem_range.mpr (by omega),decide_eq_true inside⟩,?_⟩
    exact List.mem_flatMap.mpr ⟨p.l,(mem_enumerate coverN _).mpr valid.1,
      List.mem_map.mpr ⟨p.r,(mem_enumerate coverN _).mpr valid.2,Occurrence.ext rfl rfl rfl⟩⟩

def upperLabels : List Label := [⟨1,2⟩,⟨3,0⟩]
def lower1 : Label := ⟨0,2⟩
def lower9 : Label := ⟨2,0⟩

theorem nativeShifts :
    lower1.shift=26 ∧ lower9.shift=10 ∧ upperLabels.map Label.shift=[28,28] ∧
      (upperLabels.map (fun l => l.halfShift-lower1.halfShift)=[1,1]) ∧
      (upperLabels.map (fun l => l.halfShift-lower9.halfShift)=[9,9]) := by
  decide +kernel

def halfRows (l : Label) := scan [l] upperLabels .half 107 214 8 26 5

def wholeRows (l : Label) := scan [l] upperLabels .whole 107 214 4 53 7

theorem nativeEnd (n : Nat) : Between 107 214 4 n ↔ 26<n ∧ n≤53 := by
  unfold Between
  omega

theorem nativeHalfEnd (m : Nat) : Between 107 214 8 m ↔ 13<m ∧ m≤26 := by
  unfold Between
  omega

theorem nativeSameCut (m : Nat) : Between 107 214 8 m ↔ Between 107 214 4 (2*m) := by
  unfold Between
  omega

theorem halfRows_exhaustive (l : Label) (p : Occurrence [l] upperLabels) :
    p ∈ halfRows l ↔ Between 107 214 8 p.n ∧ p.Valid .half := by
  rw [halfRows,scan_mem (by decide)]
  exact ⟨fun h => h.2,fun h => ⟨((nativeHalfEnd p.n).mp h.1).2,h⟩⟩

theorem wholeRows_exhaustive (l : Label) (p : Occurrence [l] upperLabels) :
    p ∈ wholeRows l ↔ Between 107 214 4 p.n ∧ p.Valid .whole := by
  rw [wholeRows,scan_mem (by decide)]
  exact ⟨fun h => h.2,fun h => ⟨((nativeEnd p.n).mp h.1).2,h⟩⟩

theorem nativeOccurrenceMaps :
    (halfRows lower1).map Occurrence.double=wholeRows lower1 ∧
    (halfRows lower9).map Occurrence.double=wholeRows lower9 ∧
    (wholeRows lower1).map Occurrence.half=halfRows lower1 ∧
    (wholeRows lower9).map Occurrence.half=halfRows lower9 := by
  have h₁ : (halfRows lower1).map Occurrence.double=wholeRows lower1 := by decide +kernel
  have h₉ : (halfRows lower9).map Occurrence.double=wholeRows lower9 := by decide +kernel
  refine ⟨h₁,h₉,?_,?_⟩
  · rw [← h₁,List.map_map]
    have inv : Occurrence.half ∘ Occurrence.double =
        (id : Occurrence [lower1] upperLabels → Occurrence [lower1] upperLabels) :=
      funext Occurrence.half_double
    rw [inv,List.map_id]
  · rw [← h₉,List.map_map]
    have inv : Occurrence.half ∘ Occurrence.double =
        (id : Occurrence [lower9] upperLabels → Occurrence [lower9] upperLabels) :=
      funext Occurrence.half_double
    rw [inv,List.map_id]

theorem nativeAddresses :
    (wholeRows lower1).map Occurrence.n=[28,28,30,30,36,36,44,44,46,46] ∧
    (wholeRows lower9).map Occurrence.n=[28,28,30,30,36,36,44,44,46,46] := by
  decide +kernel

def profile {left right : List Label} (q : Nat) (rows : List (Occurrence left right)) : List Nat :=
  (List.range q).map (fun j => rows.countP (fun p => p.n%q==j))

theorem nativeProfiles :
    profile 3 (halfRows lower1)=[4,2,4] ∧ profile 3 (halfRows lower9)=[4,2,4] ∧
    profile 3 (wholeRows lower1)=[4,4,2] ∧ profile 3 (wholeRows lower9)=[4,4,2] ∧
    profile 6 (wholeRows lower1)=[4,0,2,0,4,0] ∧ profile 6 (wholeRows lower9)=[4,0,2,0,4,0] := by
  decide +kernel

def zeroLabels (l : Label) : List Label :=
  ((wholeRows l).filter (fun p => p.n==28 && p.r.pair.norm==0)).map (fun p => p.r.label)

theorem nativeZeroLabels :
    zeroLabels lower1=[⟨1,2⟩,⟨3,0⟩] ∧ zeroLabels lower9=[⟨1,2⟩,⟨3,0⟩] := by
  decide +kernel

/-- The odd-gap hypothesis is needed. Native shifts 8 and 28 admit odd n=33. -/
theorem evenGapOddPoint :
    let p : Pair := ⟨0,5,by decide⟩
    let q : Pair := ⟨1,2,by decide⟩
    ((8 : Nat)/2)%2=((28 : Nat)/2)%2 ∧ 8+p.norm=33 ∧ 28+q.norm=33 ∧ 33%2=1 := by
  decide +kernel

end OddGapBridge.Controls
