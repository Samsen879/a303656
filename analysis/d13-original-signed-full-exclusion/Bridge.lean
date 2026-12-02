import Window
import Gate17

namespace D13SourceBridge

open D13Conditional RouteKernel

structure NativeResidues (R G N H sigma A : Nat) : Prop where
  gate17 : D13Gate17.RawResidues17 N H sigma A
  gate19 : D13Gate19.RawResidues G N H sigma A
  stock17 : R % 17 = D13Gate17.stockResidue17

/-- Source-facing premise: the original exact check at s=1 for each eligible index. -/
def NativeEquationWitnesses (eligible : Nat → Prop) (R G N H sigma A : Nat) : Prop :=
  ∀ x, eligible x →
    InPhysicalWindow x ∧
    ∃ k T L M, D13Gate19.Equations D13FullData.physicalScale G N H sigma A
      (nativeU x) k T L M ∧ Nat.gcd (physicalExponent x) R = physicalExponent x

/-- The original route and prime allocation, with the two checked obligations removed. -/
def NativeRouteAllocation (eligible : Nat → Prop) : Prop :=
  ∀ x, eligible x → ∃ rule ∈ NativeD13.actualRoutes,
    routeAt rule NativeD13.firstU NativeD13.stepU x = true ∧
    ∀ block ∈ NativeD13.stock, block.id ∈ rule.edge →
      ∃ p, PrimewiseOrder.IsPrime p ∧ p ∣ block.modulus ∧ p ∣ nativeU x

/-- Both previous bundles name the same physical scale, progression and gate predicate. -/
theorem native_checker_identity :
    D13FullData.physicalScale = D13Gate19.nativeF ∧
    NativeD13.firstU = D13Gate19.firstU ∧ NativeD13.stepU = D13Gate19.stepU ∧
    NativeD13.lateGates = [(17, D13Gate19.previousResidues17),
                           (19, D13Gate19.previousResidues19)] := by
  decide +kernel

theorem native_gate_check_from_equations {R G N H sigma A x k T L M : Nat}
    (h : NativeResidues R G N H sigma A)
    (he : D13Gate19.Equations D13FullData.physicalScale G N H sigma A (nativeU x) k T L M)
    (hs : Nat.gcd (physicalExponent x) R = physicalExponent x) :
    gatesAt NativeD13.lateGates NativeD13.firstU NativeD13.stepU x = true := by
  obtain ⟨hF, hFirst, hStep, hGates⟩ := native_checker_identity
  rw [hGates, hFirst, hStep]
  exact D13Gate17.native_both_late_gates (k := k) (T := T) (L := L) (M := M)
    h.gate17 h.gate19 (by simpa only [nativeU, hF, hFirst, hStep] using he)
    h.stock17 (by simpa only [physicalExponent, nativeU, hF, hFirst, hStep] using hs)

theorem reconstruct_candidate_allocation {R G N H sigma A : Nat} {eligible : Nat → Prop}
    (hResidues : NativeResidues R G N H sigma A)
    (hWitnesses : NativeEquationWitnesses eligible R G N H sigma A)
    (hRoutes : NativeRouteAllocation eligible) :
    CandidateAllocationComplete eligible := by
  intro x hx
  obtain ⟨hWindow, k, T, L, M, hEq, hSupport⟩ := hWitnesses x hx
  exact ⟨(physical_window_iff_index_bound x).mp hWindow,
    native_gate_check_from_equations hResidues hEq hSupport, hRoutes x hx⟩

/-- Conditional original (1,1) exclusion using the verified 16,001-clip whole report. -/
theorem original_full_exclusion {R G N H sigma A : Nat} {eligible : Nat → Prop}
    {terminals : Nat → List Nat}
    (hResidues : NativeResidues R G N H sigma A)
    (hWitnesses : NativeEquationWitnesses eligible R G N H sigma A)
    (hRoutes : NativeRouteAllocation eligible)
    (hTerminalCapture : NativeTerminalComplete eligible terminals)
    (hReceiptProducts :
      AuthenticReceiptProducts D13FullData.modulus terminals D13FullData.fullGroups) :
    ∀ x, ¬ eligible x :=
  D13FullProofs.actual_conditional_exclusion
    (reconstruct_candidate_allocation hResidues hWitnesses hRoutes)
    hTerminalCapture hReceiptProducts

end D13SourceBridge
