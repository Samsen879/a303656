import Chart

namespace RankTwoPivot.Controls

open RankOneLine

def shift (label : Nat × Nat) : Int := (3 : Int)^label.1+5^label.2
def endpointBasis : Basis := ⟨⟨1,1⟩,⟨0,1⟩,by decide +kernel⟩
def endpoint : Pivot := Pivot.ofFirstCheck endpointBasis 1 2 20 (by decide +kernel)
  (by exact ⟨2,rfl⟩) (by decide +kernel)
def closedCut : Window := ⟨27,28,1,28⟩
def openCut : Window := ⟨28,28,1,28⟩

def endpointCandidates : Candidates endpoint closedCut 2 := by
  refine ⟨2,by decide +kernel,?_,?_⟩
  · unfold Triple.Canonical Wedge
    decide +kernel
  · unfold Pivot.InBand
    decide +kernel

def at28 : Witnesses endpoint closedCut 2 :=
  toWitness (by decide +kernel) (by decide +kernel) endpointCandidates

theorem endpoint_exact :
    closedCut.low=0 ∧ closedCut.high=0 ∧ openCut.low=1 ∧ openCut.high=0 ∧
    endpoint.B.eta 2 2=6 ∧ endpoint.dV 2 2=0 ∧
    at28.val=⟨zero,⟨1,1⟩,⟨2,4⟩⟩ ∧
    (fromWitness (by decide +kernel) (by decide +kernel) at28).val=2 := by
  decide +kernel

theorem endpoint_open_empty (v : Vec) : ¬openCut.Contains v := by
  intro h
  have cut := (floor_cut openCut v (by decide +kernel)).mp h
  rw [endpoint_exact.2.2.1,endpoint_exact.2.2.2.1] at cut
  omega

def rightLabels : List (Nat × Nat) := [(1,2),(3,0)]
def labelControls : List ((Nat × Nat) × (Nat × Nat) × (Nat × Nat) × Int) :=
  rightLabels.map (fun r => ((1,1),(0,2),r,shift r+at28.val.base.norm))

theorem endpoint_labels :
    shift (1,1)=8 ∧ shift (0,2)=26 ∧ rightLabels.map shift=[28,28] ∧
    labelControls=[((1,1),(0,2),(1,2),28),((1,1),(0,2),(3,0),28)] ∧
    closedCut.Contains at28.val.base ∧ ¬openCut.Contains at28.val.base := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,
    at28.property.inside,endpoint_open_empty _⟩

def signedBasis : Basis := ⟨⟨-1,1⟩,⟨-1,0⟩,by decide +kernel⟩
def signed : Pivot := Pivot.ofFirstCheck signedBasis 1 2 6 (by decide +kernel)
  (by exact ⟨2,rfl⟩) (by decide +kernel)
def signedCut : Window := ⟨9,10,1,8⟩

def signedCandidates : Candidates signed signedCut (-2) := by
  refine ⟨1,by decide +kernel,?_,?_⟩
  · unfold Triple.Canonical Wedge
    decide +kernel
  · unfold Pivot.InBand
    decide +kernel

def at10 : Witnesses signed signedCut (-2) :=
  toWitness (by decide +kernel) (by decide +kernel) signedCandidates

theorem negative_b_native :
    [(0,0),(0,1),(1,1)].map shift=[2,6,8] ∧
    fullMod (-2)=4 ∧ signed.numerator 1 (-2)=4 ∧ signed.v₀ 1 (-2)=-1 ∧
    signed.B.eta 1 (-2)=0 ∧ signed.dV 1 (-2)=-2 ∧
    at10.val=⟨⟨1,1⟩,⟨0,2⟩,⟨2,2⟩⟩ ∧
    (fromWitness (by decide +kernel) (by decide +kernel) at10).val=1 := by
  decide +kernel

theorem parity_false_positive :
    signed.Active 0 (-2) ∧ signed.numerator 0 (-2)=2 ∧ ¬signed.Full 0 (-2) ∧
      ¬∃ v : Vec, signed.Realizes 0 (-2) v := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
  rintro ⟨v,vh⟩
  exact (show ¬signed.Full 0 (-2) by decide +kernel) (signed.full_of_realizes 0 (-2) v vh)

theorem endpoint_candidate_iff (a : Int) : Candidate endpoint closedCut a 2 ↔ a=2 := by
  constructor
  · intro h
    have within := (endpoint.cut_iff_band closedCut a 2 (by decide +kernel)).mpr h.band
    have bounds := (floor_cut closedCut _ (by decide +kernel)).mp within
    have base : endpoint.recover a 2=zero := by
      have nn := (endpoint.recover a 2).norm_nonneg
      rw [endpoint_exact.2.1] at bounds
      exact ((endpoint.recover a 2).norm_zero).mp (by omega)
    have gap := (endpoint.recover_realizes a 2 (by decide +kernel) h.full).2
    change ((endpoint.recover a 2).add (endpoint.B.vector a 2)).norm -
      (endpoint.recover a 2).norm=20 at gap
    rw [base] at gap
    simp [zero,Vec.add,Vec.scale,Vec.norm,Vec.dot,Basis.vector,endpoint,
      Pivot.ofFirstCheck,endpointBasis] at gap
    have nonneg := h.canonical.2.2.1
    change 0≤((endpoint.recover a 2).add (endpoint.B.vector a 2)).x at nonneg
    rw [base] at nonneg
    simp [zero,Vec.add,Vec.scale,Basis.vector,endpoint,Pivot.ofFirstCheck,endpointBasis] at nonneg
    have product : (a-2)*(a+4)=0 := by grind
    rcases Int.mul_eq_zero.mp product with p | p <;> omega
  · rintro rfl
    exact endpointCandidates.property

end RankTwoPivot.Controls
