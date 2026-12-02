import Physical

namespace EvenHalfGap.Controls

def canonical19 : SignedPair := ⟨⟨1,4⟩,⟨2,3⟩⟩

def swapped19 : SignedPair := ⟨⟨4,1⟩,⟨2,3⟩⟩

def at19Odd : OddVectors 1 := ⟨canonical19,by decide,by decide⟩
def at19Even : EvenVectors 1 := ⟨swapped19,by decide,by decide⟩

def images (v : Vec) : List Vec :=
  [v,⟨v.y,v.x⟩].flatMap (fun w => ([-1,1] : List Int).flatMap (fun e =>
    ([-1,1] : List Int).map (fun f => ⟨e*w.x,f*w.y⟩)))

def signed19 : List SignedPair :=
  (images canonical19.u).flatMap (fun u => (images canonical19.v).map (SignedPair.mk u))

theorem distinctSignedImages :
    signed19.length=64 ∧ signed19.Nodup ∧ signed19.all (fun p => decide (point 2 p=19 ∧ p.gap=4)) := by
  decide +kernel

theorem signedSplit :
    canonical19.sumDiff.odd ∧ swapped19.sumDiff.even ∧
      signed19.countP (fun p => decide p.sumDiff.even)=32 ∧
      signed19.countP (fun p => decide p.sumDiff.odd)=32 := by
  decide +kernel

theorem signedMatrices :
    (oddForward at19Odd).val=⟨0,-1,2,5⟩ ∧ (evenForward at19Even).val=⟨1,-1,-2,3⟩ ∧
      (oddForward at19Odd).val.frob=30 ∧ (evenForward at19Even).val.frob=15 := by
  decide +kernel

def at6 : EvenVectors 1 := ⟨⟨⟨0,2⟩,zeroVec⟩,by decide,by decide⟩
def at7 : OddVectors 1 := ⟨⟨⟨1,2⟩,⟨0,1⟩⟩,by decide,by decide⟩

theorem nativeEndpoint :
    lowerShift 2 1=6 ∧ point 2 at6.val=6 ∧ point 2 at7.val=7 ∧
      (evenForward at6).val.frob=2*(evenForward at6).val.det ∧
      (oddForward at7).val.frob-2*(oddForward at7).val.det=2 := by
  decide +kernel

abbrev Label := Nat × Nat

def shift (l : Label) : Int := ((3^l.1+5^l.2 : Nat) : Int)

def lowerLabels : List Label := [(1,2),(3,0)]

def at28 : EvenVectors 5 := ⟨⟨⟨2,4⟩,zeroVec⟩,by decide,by decide⟩
def at33 : OddVectors 5 := ⟨⟨⟨0,5⟩,⟨1,2⟩⟩,by decide,by decide⟩

def labelled28 : List (Label × Gap 5) :=
  lowerLabels.map (fun l => (l,⟨at28.val,at28.property.1⟩))

def transport {α : Type} {J : Int} (p : α × Gap J) : α × Sum (EvenMatrix J) (OddMatrix J) :=
  (p.1,toCharts p.2)

def restore {α : Type} {J : Int} (p : α × Sum (EvenMatrix J) (OddMatrix J)) : α × Gap J :=
  (p.1,fromCharts p.2)

theorem labelledRoundtrip {α : Type} {J : Int} (p : α × Gap J) :
    restore (transport p)=p := Prod.ext rfl (from_toCharts _)

theorem nativeLabels :
    shift (1,1)=8 ∧ lowerLabels.map shift=[28,28] ∧
    (labelled28.map transport).map Prod.fst=[(1,2),(3,0)] ∧
    (labelled28.map transport).map restore=labelled28 := by
  refine ⟨by decide,by decide,by decide,?_⟩
  rw [List.map_map]
  have inv : (restore ∘ transport) = (id : Label × Gap 5 → Label × Gap 5) :=
    funext labelledRoundtrip
  rw [inv,List.map_id]

theorem fractionalWindow :
    point 8 at28.val=28 ∧ point 8 at33.val=33 ∧
      (35 < 4*(evenForward at28).val.frob ∧ 4*(evenForward at28).val.frob ≤ 142) ∧
      (70 < 4*(oddForward at33).val.frob ∧ 4*(oddForward at33).val.frob ≤ 284) := by
  decide +kernel

end EvenHalfGap.Controls
