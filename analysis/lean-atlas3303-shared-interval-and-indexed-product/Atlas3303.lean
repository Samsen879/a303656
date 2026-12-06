import AtlasRows3303
import IndexedProduct

namespace Atlas3303

open PartnerWindow AtlasRows3303

def InBounds (x : Int) : List Bounds → Prop
  | [] => False
  | w::ws => w.Contains x ∨ InBounds x ws

def Hit (x : Int) (ws : List Bounds) : Prop :=
  InBounds x ws ∧ period ∣ x-residue

def bandCount (w : Bounds) : Nat :=
  ((w.hi-first residue period w.lo)/period+1).toNat

theorem bandCount_exact (w : Bounds) :
    bandCount w = (w.points residue period).length :=
  (count w residue period (by decide)).symm

/-- The actual class-62017 components of the three named keys have exactly
this common part. The distant second component of (55969,1) is retained. -/
theorem shared_exact (x : Int) :
    (Hit x after_1649_17 ∧ Hit x after_55969_1 ∧ Hit x after_74593_17) ↔
      shared.Contains x ∧ period ∣ x-residue := by
  have hb : (InBounds x after_1649_17 ∧ InBounds x after_55969_1 ∧
      InBounds x after_74593_17) ↔ shared.Contains x := by
    simp only [after_1649_17,after_55969_1,after_74593_17,shared,InBounds,
      Bounds.Contains,or_false]
    omega
  constructor
  · rintro ⟨⟨h1,hr⟩,⟨h2,_⟩,⟨h3,_⟩⟩
    exact ⟨hb.1 ⟨h1,h2,h3⟩,hr⟩
  · rintro ⟨hs,hr⟩
    obtain ⟨h1,h2,h3⟩ := hb.2 hs
    exact ⟨⟨h1,hr⟩,⟨h2,hr⟩,⟨h3,hr⟩⟩

theorem named_counts :
    before_1649_17.map bandCount = [378814597] ∧
    after_1649_17.map bandCount = [375657200] ∧
    before_55969_1.map bandCount = [29111763,188509341925479664] ∧
    after_55969_1.map bandCount = [25954366,188509341925479664] ∧
    before_74593_17.map bandCount = [3843212] ∧
    after_74593_17.map bandCount = [685815] ∧
    bandCount priorUnit = 3157397 ∧ priorUnit.hi+period = shared.lo ∧
    bandCount shared = terms := by decide

theorem shared_length : (shared.points residue period).length = 685815 := by
  rw [← bandCount_exact]
  decide

def shortened : Bounds := ⟨shared.lo,shared.hi-period⟩

/-- The real one-address omission is an exact difference, not merely a
difference in the declared lengths. -/
theorem omitted_exact (x : Int) (hr : period ∣ x-residue) :
    (shared.Contains x ∧ ¬ shortened.Contains x) ↔ x = shared.hi := by
  constructor
  · rintro ⟨⟨hL,hU⟩,hs⟩
    by_cases he : x = shared.hi
    · exact he
    · have hd := Int.dvd_sub (by decide : period ∣ shared.hi-residue) hr
      rw [show (shared.hi-residue)-(x-residue) = shared.hi-x by omega] at hd
      have hpos : 0 < shared.hi-x := by omega
      have hdist := Int.le_of_dvd hpos hd
      exact False.elim (hs ⟨hL,by change x ≤ shared.hi-period; omega⟩)
  · rintro rfl
    simp only [Bounds.Contains]
    decide

theorem omitted_count :
    (shortened.points residue period).length = 685814 ∧
    shared.hi ∈ shared.points residue period ∧
    shared.hi ∉ shortened.points residue period := by
  rw [← bandCount_exact]
  rw [Bounds.points,Bounds.points,ClippedCRT.mem_clip_iff (by decide : 0 < period),
    ClippedCRT.mem_clip_iff (by decide : 0 < period)]
  decide

/-- Same-class role control at the excluded successor of the limiting
(74593,17) component. The physical cut alone leaves only the diagonal
for weak forward order. The original tag vetoes that diagonal as well.
The calculation does not supply any raw typed orientation. -/
def limitingE : Int := denominator*74593
def limitingL : Int := ClippedCRT.lowIndex 0 limitingE physicalLo
def limitingU : Int := ClippedCRT.highIndex 0 limitingE physicalHi
def successor : Int := shared.hi+period

theorem endpoint_role_control :
    limitingL = 1835404339067241249444877 ∧ limitingU = 1874877200996097484659386 ∧
    successor = 1369261527649 ∧
    (orderedBounds factorFloor successor limitingL limitingU (some shared.lo) .pLeQ).points
      residue period = [successor] ∧
    (orderedBounds factorFloor successor limitingL limitingU (some shared.lo) .pLtQ).points
      residue period = [] ∧
    (limitingE*(successor*successor))%32 = 1 ∧
    (limitingE*(successor*successor))%32 ≠ 17 := by decide

/-- Conditional application to a genuine clipped atlas subrange.
An exact parent unit receipt is a hypothesis. -/
theorem shared_unit_transfer (f : Int → Int) (stock : Int)
    (hu : Int.gcd (ClippedCRT.productOn f
      ((⟨1177869763969,106013275603297⟩ : Bounds).points residue period) % stock) stock = 1) :
    Int.gcd (ClippedCRT.productOn f (shared.points residue period) % stock) stock = 1 := by
  simpa only [List.map_cons,List.map_nil,List.flatten_cons,List.flatten_nil,List.append_nil] using
    IndexedProduct.clipped_unit ⟨1177869763969,106013275603297⟩ [shared] residue period
      (by decide) (by intro w hw; obtain rfl := List.mem_singleton.1 hw; decide)
      (by simp) f stock hu

end Atlas3303

#print axioms Atlas3303.bandCount_exact
#print axioms Atlas3303.shared_exact
#print axioms Atlas3303.named_counts
#print axioms Atlas3303.shared_length
#print axioms Atlas3303.omitted_exact
#print axioms Atlas3303.omitted_count
#print axioms Atlas3303.endpoint_role_control
#print axioms Atlas3303.shared_unit_transfer
