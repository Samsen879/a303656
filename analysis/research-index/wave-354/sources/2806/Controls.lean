import Window
import Witnesses

namespace LabelCube.Controls

open EvenNorm

def normPairs (cap : Nat) (k : Int) : List Pair :=
  (pairs cap).filter (fun p => decide ((p.norm : Int)=k))

theorem normPairs_exact (cap : Nat) (k : Int) (bound : k<(((cap+1)*(cap+1) : Nat) : Int))
    (p : Pair) : p ∈ normPairs cap k ↔ (p.norm : Int)=k := by
  simp only [normPairs,List.mem_filter,mem_pairs,decide_eq_true_eq]
  refine ⟨And.right,fun eq => ⟨?_,eq⟩⟩
  by_cases h : p.b≤cap
  · exact h
  · have hb : cap+1≤p.b := by omega
    have hs : (cap+1)*(cap+1)≤p.b*p.b := Nat.mul_le_mul hb hb
    unfold Pair.norm at eq
    omega

theorem normPairs_unique (cap : Nat) (k : Int) : (normPairs cap k).Nodup :=
  List.filter_sublist.nodup (pairs_nodup cap)

def labelShift (l : Label) : Int := l.shift

def nativeLabels : List Label :=
  (List.range 4).flatMap (fun c => (List.range 3).map (fun d => ⟨c,d⟩))

theorem native_eligible (l : Label) : l ∈ nativeLabels ↔ l.shift≤53 := by
  have mem : l ∈ nativeLabels ↔ l.c<4 ∧ l.d<3 := by
    constructor
    · intro h
      obtain ⟨c,hc,remaining⟩ := List.mem_flatMap.mp h
      obtain ⟨d,hd,rfl⟩ := List.mem_map.mp remaining
      exact ⟨List.mem_range.mp hc,List.mem_range.mp hd⟩
    · rintro ⟨hc,hd⟩
      exact List.mem_flatMap.mpr ⟨l.c,List.mem_range.mpr hc,List.mem_map.mpr
        ⟨l.d,List.mem_range.mpr hd,by cases l; rfl⟩⟩
  rw [mem]
  unfold Label.shift
  constructor
  · rintro ⟨hc,hd⟩
    have a := Nat.pow_le_pow_right (n := 3) (by decide) (show l.c≤3 by omega)
    have b := Nat.pow_le_pow_right (n := 5) (by decide) (show l.d≤2 by omega)
    omega
  · intro h
    constructor
    · by_cases nc : l.c<4
      · exact nc
      · have a := Nat.pow_le_pow_right (n := 3) (by decide) (show 4≤l.c by omega)
        have upper : 3^l.c≤53 := Nat.le_trans (Nat.le_add_right _ _) h
        omega
    · by_cases nd : l.d<3
      · exact nd
      · have b := Nat.pow_le_pow_right (n := 5) (by decide) (show 3≤l.d by omega)
        have upper : 5^l.d≤53 := Nat.le_trans (Nat.le_add_left _ _) h
        omega

def r (k : Int) : Nat := (normPairs 7 k).length
def rAt (n : Int) (l : Label) : Nat := r (n-labelShift l)

theorem native_norm_cover (n : Int) (l : Label) (hn : n≤53) (p : Pair) :
    p ∈ normPairs 7 (n-labelShift l) ↔ (p.norm : Int)=n-labelShift l := by
  apply normPairs_exact
  unfold labelShift
  omega

def labels28 : List Label := nativeLabels.filter (fun l => labelShift l == 28)

theorem actual_labels :
    nativeLabels.length=12 ∧ nativeLabels.Nodup ∧ labels28=[⟨1,2⟩,⟨3,0⟩] ∧
    (⟨1,2⟩ : Label)≠⟨3,0⟩ ∧ (labels28.map labelShift)=[28,28] := by
  decide +kernel

theorem native_cuts (n : Int) :
    (n ∈ integerWindow 0 107 4 ↔ 0<n ∧ n≤26) ∧
    (n ∈ integerWindow 107 214 4 ↔ 26<n ∧ n≤53) := by
  rw [mem_integerWindow 0 107 4 n (by decide),mem_integerWindow 107 214 4 n (by decide)]
  omega

theorem atom_28 :
    r 0=1 ∧ normPairs 7 0=[zeroPair] ∧
    groupWeight nativeLabels labelShift (rAt 28) 28=2 ∧
    (direct labels28 labelShift (rAt 28)).equal=8 ∧
    (grouped labels28 labelShift (rAt 28)).equal=8 := by
  decide +kernel

theorem atom_window :
    integerWindow 111 112 4=[28] ∧ integerWindow 112 113 4=[] ∧
    (sumParts (integerWindow 111 112 4) (fun n => grouped labels28 labelShift (rAt n))).equal=8 ∧
    (sumParts (integerWindow 112 113 4) (fun n => grouped labels28 labelShift (rAt n))).equal=0 := by
  decide +kernel

def native52 : List Label := [⟨0,0⟩,⟨3,2⟩]

theorem orientations_52 :
    native52.map labelShift=[2,52] ∧ r 50=2 ∧ r 0=1 ∧
    (let g := groupWeight native52 labelShift (rAt 52)
     3*(g 2)^2*g 52=12 ∧ 3*(g 52)^2*g 2=6) ∧
    grouped native52 labelShift (rAt 52)=⟨9,18,0⟩ := by
  decide +kernel

/-- A value per label computed once for the executable window controls. -/
def weightedLabels (n : Int) : List (Label × Nat) :=
  nativeLabels.map (fun l => (l,rAt n l))

def nativeDirect (L U D : Int) : Parts :=
  sumParts (integerWindow L U D)
    (fun n => direct (weightedLabels n) (fun row => labelShift row.1) Prod.snd)

def nativeGrouped (L U D : Int) : Parts :=
  sumParts (integerWindow L U D)
    (fun n => grouped (weightedLabels n) (fun row => labelShift row.1) Prod.snd)

theorem native_agreement (L U D : Int) : nativeDirect L U D=nativeGrouped L U D := by
  unfold nativeDirect nativeGrouped
  have e : (fun n => direct (weightedLabels n) (fun row => labelShift row.1) Prod.snd)=
      (fun n => grouped (weightedLabels n) (fun row => labelShift row.1) Prod.snd) :=
    funext (fun n => exact_partition (weightedLabels n) _ _)
  rw [e]

def sourceLabels28 : List Label := [⟨0,2⟩,⟨1,2⟩,⟨3,0⟩]

theorem source_cut_28 :
    (sumParts (integerWindow 27 28 1) (fun n => grouped sourceLabels28 labelShift (rAt n)))=
      ⟨9,18,0⟩ ∧
    (sumParts (integerWindow 28 28 1) (fun n => grouped sourceLabels28 labelShift (rAt n)))=
      ⟨0,0,0⟩ := by
  decide +kernel

def unequalWeightRows : List (Int × Nat) := [(0,2),(0,3),(1,1),(2,4)]

theorem unequal_weight_control :
    groupWeight unequalWeightRows Prod.fst Prod.snd 0=5 ∧
    direct unequalWeightRows Prod.fst Prod.snd=⟨190,690,120⟩ ∧
    grouped unequalWeightRows Prod.fst Prod.snd=⟨190,690,120⟩ := by
  decide +kernel

end LabelCube.Controls
