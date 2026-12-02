import ShellCounts
import NativeGateData

namespace SignedGate.Checks

open AffineCycle

private def small : Gate := ⟨-5,6,1,15⟩
private def negativeDelta : Gate := ⟨-5,6,-14,15⟩
private def impossible : Gate := ⟨-5,6,2,15⟩
private def smallChild : Gate := ⟨1,12,1,15⟩

theorem noncoprime_signed_control :
    small.g = 3 ∧ small.M = 2 ∧ small.N = 5 ∧ small.residue 3 = 1 ∧
    small.first (-29) = -4 ∧ small.last 31 = 6 ∧
    small.hits 3 (-29) 31 = [-29,1,31] ∧
    checkedCount small 3 (-29) 31 = some 3 ∧
    checkedCount negativeDelta 3 (-29) 31 = some 3 := by
  decide +kernel

theorem incompatible_and_bad_inverse :
    ¬ impossible.Compatible ∧ checkedCount impossible 0 (-29) 31 = some 0 ∧
    checkedCount small 1 (-29) 31 = none ∧ checkedCount ⟨0,0,0,15⟩ 1 (-29) 31 = none := by
  decide +kernel

theorem closed_endpoint_control :
    checkedCount small 3 (-29) 30 = some 2 ∧
    checkedCount small 3 (-29) (-29) = some 1 ∧
    checkedCount small 3 31 31 = some 1 ∧
    checkedCount small 3 31 30 = some 0 := by
  decide +kernel

theorem shell_difference_control :
    ((small.hits 3 (-29) 31).filter (fun x => !(smallChild.hits 4 (-29) 31).contains x)).length = 2 :=
  shell_count (P := 3) (C := 1) (by decide +kernel) (by decide +kernel)
    (fun _ hx => accepts_refinement (parent := small) (child := smallChild)
      (by decide) (by decide) rfl rfl hx)

private def domain : List Int := [-29,1,31]
private def P (_ : Int) : Bool := true
private def C (x : Int) : Bool := x == 1
private def Q (x : Int) : Bool := decide (1 ≤ x)
private def D (x : Int) : Bool := x == 1

theorem cross_control :
    domain.filter (fun x => (P x && !C x) && (Q x && !D x)) = [31] ∧
    domain.filter (fun x => C x && D x) = [1] ∧
    (domain.filter (fun x => (P x && !C x) && (Q x && !D x))).length +
      (domain.filter (fun x => C x && Q x)).length +
      (domain.filter (fun x => P x && D x)).length =
    (domain.filter (fun x => P x && Q x)).length +
      (domain.filter (fun x => C x && D x)).length := by
  refine ⟨by decide +kernel,by decide +kernel,cross_shell_counts (fun _ _ _ => rfl) ?_⟩
  intro x _ h
  have hx : x = 1 := beq_iff_eq.mp h
  subst x
  decide

open NativeData in
private def parentGate : Gate := ⟨parent,parentPeriod,root,rootPeriod⟩

open NativeData in
private def childGate : Gate := ⟨child,childPeriod,root,rootPeriod⟩

open NativeData in
private def throughChild : Gate := ⟨parent,parentPeriod,child,childPeriod⟩

open NativeData in
private def rivalRoot : Gate := ⟨parent,parentPeriod,otherRoot,rootPeriod⟩

open NativeData in
theorem native_823_controls :
    parentGate.N = 1 ∧ parentGate.Compatible ∧
    ¬ rivalRoot.Compatible ∧ checkedCount rivalRoot 0 lo hi = some 0 ∧
    parentGate.first lo = -5 ∧ parentGate.last hi = 4 ∧ parentGate.coord (-5) = site ∧
    checkedCount parentGate 0 lo hi = some 10 ∧
    throughChild.N = 823 ∧ throughChild.residue 1 = 11 ∧
    checkedCount throughChild 1 lo hi = some 0 ∧ checkedCount childGate 0 lo hi = some 0 := by
  decide +kernel

open NativeData in
theorem native_823_geometric_shell :
    ((parentGate.hits 0 lo hi).filter (fun x => !(childGate.hits 0 lo hi).contains x)).length = 10 :=
  shell_count (P := 10) (C := 0) (by decide +kernel) (by decide +kernel)
    (fun _ hx => accepts_refinement (parent := parentGate) (child := childGate)
      (by decide) (by decide) rfl rfl hx)

end SignedGate.Checks

#print axioms SignedGate.gcd_factors
#print axioms SignedGate.reduced_coprime
#print axioms SignedGate.reduce_gate
#print axioms SignedGate.quotient_gate
#print axioms SignedGate.no_hit_of_incompatible
#print axioms SignedGate.classCount_floor
#print axioms SignedGate.classHits_mem
#print axioms SignedGate.classHits_nodup
#print axioms SignedGate.classHits_length
#print axioms SignedGate.hits_mem
#print axioms SignedGate.accepts_one_class
#print axioms SignedGate.hits_nodup
#print axioms SignedGate.hits_length
#print axioms SignedGate.checked_count_sound
#print axioms SignedGate.accepts_refinement
#print axioms SignedGate.difference_length
#print axioms SignedGate.shell_count
#print axioms SignedGate.cross_shell_counts
#print axioms SignedGate.Checks.noncoprime_signed_control
#print axioms SignedGate.Checks.incompatible_and_bad_inverse
#print axioms SignedGate.Checks.closed_endpoint_control
#print axioms SignedGate.Checks.shell_difference_control
#print axioms SignedGate.Checks.cross_control
#print axioms SignedGate.Checks.native_823_controls
#print axioms SignedGate.Checks.native_823_geometric_shell
