import Gate17

namespace D13Gate17

open RouteKernel D13Gate19

/-- Replay the reduced height and square reads directly, including the unit exclusion. -/
def checkControl17 (c : Nat × Nat × Nat × Nat × Nat × Bool) : Bool :=
  let (x, u, t, left, right, passes) := c
  let physical := nativeF*(firstU+stepU*x)
  let square := t*t % 17
  ((firstU+stepU*x)%17 == u) &&
    ((17 - (13*rawH17*physical)%17)%17 == t) &&
    ((rawSigma17+17-square)%17 == left) &&
    ((rightLift%17+17-square)%17 == right) &&
    (gate17.residues.contains u == passes)

theorem native_reads17_checked : nativeControls17.all checkControl17 = true := by
  decide +kernel

theorem native_gates_independent :
    gatesAt [(17, previousResidues17)] firstU stepU 0 = true ∧
    gatesAt [(19, previousResidues19)] firstU stepU 0 = false ∧
    gatesAt [(17, previousResidues17)] firstU stepU 2 = false ∧
    gatesAt [(19, previousResidues19)] firstU stepU 2 = true ∧
    gatesAt [(17, previousResidues17), (19, previousResidues19)] firstU stepU 11 = true := by
  decide +kernel

structure Fixture where
  x : Nat
  R : Nat
  G : Nat
  N : Nat
  sigma : Nat
  A : Nat
  k : Nat
  T : Nat
  L : Nat
  M : Nat

def Fixture.u (f : Fixture) : Nat := firstU + stepU*f.x

def Fixture.raw17 (f : Fixture) : Prop := RawResidues17 f.N 1 f.sigma f.A
def Fixture.raw19 (f : Fixture) : Prop := RawResidues f.G f.N 1 f.sigma f.A
def Fixture.equations (f : Fixture) : Prop :=
  Equations nativeF f.G f.N 1 f.sigma f.A f.u f.k f.T f.L f.M
def Fixture.stock (f : Fixture) : Prop :=
  Nat.gcd (nativeF*f.u) f.R = nativeF*f.u

-- Raw arithmetic is synthetic. These are exact original progression indices.
def supported : Fixture :=
  { x := 11
    R := 42366386395185446664943764156627846175476906674949326253799
    G := 4253916083303037001392339146967390634895574230523520733
    N := 111944097537907145930685694548712663265945837979980391198609472
    sigma := 25062310084265
    A := 842407332
    k := 18496
    T := 5006227
    L := 1144
    M := 209300 }

def unsupported : Fixture :=
  { x := 25
    R := 11
    G := 22576881456749777638710821797574555797781306170777705062
    N := 21092408083888755240162433897419033418392958787537203810809725
    sigma := 963692674129
    A := 23535148
    k := 3485
    T := 981665
    L := 5148
    M := 35360 }

theorem synthetic_support_positive :
    gatesAt [(17, previousResidues17), (19, previousResidues19)] firstU stepU supported.x =
      true := by
  have h17 : supported.raw17 := by constructor <;> decide +kernel
  have h19 : supported.raw19 := by unfold Fixture.raw19 RawResidues; decide +kernel
  have hE : supported.equations := by constructor <;> decide +kernel
  have hGcd : supported.stock := by unfold Fixture.stock; decide +kernel
  exact native_both_late_gates h17 h19 hE (by decide +kernel) hGcd

/-- The original equations, both sets of gate data and the signed exponent still allow
a failing zero at 17 when the original divisor-support condition is omitted. -/
theorem synthetic_support_necessary :
    unsupported.raw17 ∧ unsupported.raw19 ∧ unsupported.equations ∧
    unsupported.R % 17 = stockResidue17 ∧ nativeF*unsupported.u % 96 = 1 ∧
    unsupported.u % 17 = 0 ∧ ¬ unsupported.stock ∧
    previousResidues19.contains (unsupported.u % 19) = true ∧
    previousResidues17.contains (unsupported.u % 17) = false := by
  refine ⟨?_, by unfold Fixture.raw19 RawResidues; decide +kernel, ?_, ?_⟩
  · constructor <;> decide +kernel
  · constructor <;> decide +kernel
  · unfold Fixture.stock
    decide +kernel

end D13Gate17
