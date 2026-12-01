import D13MarkedStock

namespace D13MarkedPanel

open D13SquareShell D13MarkedStock

set_option exponentiation.threshold 200000
set_option maxRecDepth 35000
set_option maxHeartbeats 0

def e (i : Fin 7) : Nat := #[20748,45220,13260,184756,15708,20020,12540][i.val]!
def mark (i : Fin 7) : Int := #[73,1181,29,5501,53,956353,5301533][i.val]!
def inert (i : Fin 6) : Int := #[7,11,19,23,31,101399][i.val]!

def grade (i j : Fin 7) : Nat :=
  let both := (i.val+1) &&& (j.val+1)
  if Bool.xor (both.testBit 0) (Bool.xor (both.testBit 1) (both.testBit 2)) then 1 else 0

def row (i : Fin 7) (U : Int) : Prop :=
  ∀ j : Fin 7, Shell (mark i) (grade i j) (U^2-(3:Int)^e j)

def full_marked (U : Int) : Prop := ∀ i : Fin 7, row i U

theorem full_marked_rejected {X Y U : Int} (pair : X*Y=M) (trace : X+Y=26*U) :
    ¬ full_marked U := by
  intro h
  exact reject_near pair trace (h 1 1)

def Xmark (i : Fin 7) : Int :=
  #[468,13,38,10269376,556,340568460782,4956428569561][i.val]!
def Ymark (i : Fin 7) : Int :=
  #[4887,13,829,19991651,2279,574042599853,23149823580554][i.val]!
def Xinert (i : Fin 6) : Int := #[2,2,1,1,1,1][i.val]!
def Yinert (i : Fin 6) : Int := #[11,118,44,480,913,8322185710][i.val]!
def Uinert (i : Fin 6) : Int := #[25,107,210,283,183,2297345066][i.val]!

def localPair (m P r s U : Int) : Prop :=
  (r*s)%m=P%m ∧ (r+s-26*U)%m=0

private theorem markDiv : ∀ i : Fin 7, (mark i)^2 ∣ combined := by decide +kernel
private theorem inertDiv : ∀ i : Fin 6, (inert i)^2 ∣ combined := by decide +kernel

private theorem product_read {m : Int} (d : m∣combined) :
    M % m = readCombined % m :=
  (Int.emod_emod_of_dvd M d).symm.trans
    (congrArg (fun z : Int => z % m) near_literal.2.2.2.2.1)

/-- Positive certificates at the other six exact marked rows. The first
coordinate is a unit at each of these local choices. -/
theorem other_marks : ∀ i : Fin 7, i≠1 →
    localPair ((mark i)^2) M (Xmark i) (Ymark i) 1 ∧
    (mark i).gcd (Xmark i)=1 ∧ row i 1 := by
  have check : ∀ i : Fin 7, i≠1 →
      localPair ((mark i)^2) readCombined (Xmark i) (Ymark i) 1 ∧
      (mark i).gcd (Xmark i)=1 ∧ row i 1 := by
    unfold localPair row Shell
    decide +kernel
  intro i ne
  simpa only [localPair, product_read (markDiv i)] using check i ne

/-- The obstructing mark retains its full coarse divisibility pattern. -/
theorem coarse_at1181 :
    localPair 1181 M 13 13 1 ∧
    ∀ j : Fin 7, ((1181 : Int)∣1-(3:Int)^e j) ↔ grade 1 j=1 := by
  have d : (1181 : Int)∣combined := by decide
  rw [localPair,product_read d]
  decide +kernel

/-- Check all six inert coordinates at the original squared read
moduli. Their specified read is exact zero valuation. -/
theorem inert_witnesses : ∀ i : Fin 6,
    localPair ((inert i)^2) M (Xinert i) (Yinert i) (Uinert i) ∧
    ∀ j : Fin 7, Shell (inert i) 0 ((Uinert i)^2-(3:Int)^e j) := by
  have check : ∀ i : Fin 6,
      localPair ((inert i)^2) readCombined (Xinert i) (Yinert i) (Uinert i) ∧
      ∀ j : Fin 7, Shell (inert i) 0 ((Uinert i)^2-(3:Int)^e j) := by
    unfold localPair Shell
    decide +kernel
  intro i
  simpa only [localPair,product_read (inertDiv i)] using check i

/-- Phase and both head conditions on a common residue. The signed
gap is 28029-961. The fixed T=13*x*d is divisible by 13. -/
theorem phase_heads :
    localPair 64896 M 961 28029 1115 ∧
    (338 : Int)∣5*(28029-961)+12*I ∧
    (338 : Int)∣-12*(28029-961)+5*I ∧
    (1115 : Int)%64=27 ∧ (1115 : Int)%3=2 := by
  rw [localPair, product_read (by decide : (64896 : Int)∣combined)]
  have r := near_literal.2.2.2.2.2.1
  have i := residue_dvd r
  have a1 : (338 : Int)∣5*(28029-961)+12*I := by
    apply (same_dvd (y := 5*(28029-961)+12*270) _).mpr (by decide)
    simpa only [show 5*(28029-961)+12*I-(5*(28029-961)+12*270)=12*(I-270) by omega]
      using Int.dvd_mul_of_dvd_right (b := 12) i
  have b1 : (338 : Int)∣-12*(28029-961)+5*I := by
    apply (same_dvd (y := -12*(28029-961)+5*270) _).mpr (by decide)
    simpa only [show -12*(28029-961)+5*I-(-12*(28029-961)+5*270)=5*(I-270) by omega]
      using Int.dvd_mul_of_dvd_right (b := 5) i
  exact ⟨⟨by decide,by decide⟩,a1,b1,by decide,by decide⟩

theorem cofactor53 : 53*(M/53)=M ∧ (M/53)%2809=2178 := by
  have h := near_literal.2.2.2.2.2.2.1
  change M%148877=115434 at h
  constructor <;> omega

private theorem read53 : ∀ j : Fin 7,
    Shell 53 (grade 4 j) (Probe 53 2178 ((3:Int)^e j) 1368) := by
  unfold Probe Shell
  decide +kernel

/-- The local 53 entry may be used with the nonunit on the left. Retain
the extra X digit. Every original 53 shell is recovered from a cofactor. -/
theorem nonunit53 {X Y U : Int} (xy : X*Y=M) (tr : X+Y=26*U) (hx : X%148877=72504) :
    row 4 U := by
  intro j
  have eq : X=53*(X/53) := by omega
  have red : (X/53)*Y=M/53 := by
    apply Int.eq_of_mul_eq_mul_left (by decide : (53 : Int)≠0)
    rw [← Int.mul_assoc,← eq,xy,cofactor53.1]
  have cls : (53 : Int)^3∣X-53*1368 := by
    change (148877 : Int)∣X-72504
    exact residue_dvd hx
  have q := residue_dvd cofactor53.2
  have below : grade 4 j = 0 ∨ grade 4 j = 1 := by
    exact (by decide : ∀ j : Fin 7, grade 4 j = 0 ∨ grade 4 j = 1) j
  change Shell 53 (grade 4 j) (U^2-(3:Int)^e j)
  have base := read53 j
  unfold Shell at base
  rcases below with r | r
  · rw [r] at base ⊢
    exact (cofactor_shell (p := 53) (H := (3:Int)^e j) (a := 1) (k := 0)
      (by decide) eq red tr (Int.dvd_trans (by decide) cls) (by decide) (by decide)).mp
      ⟨by simp, fun hit => base.2
        ((probe_material (Int.dvd_trans (by decide : (53 : Int)^1∣2809) q)).mp hit)⟩
  · rw [r] at base ⊢
    exact (cofactor_shell (p := 53) (H := (3:Int)^e j) (a := 1) (k := 1)
      (by decide) eq red tr cls (by decide) (by decide)).mp
      ⟨(probe_material (Int.dvd_trans (by decide : (53 : Int)^1∣2809) q)).mpr base.1,
        fun hit => base.2 ((probe_material q).mp hit)⟩

theorem nonunit_local_pair :
    localPair 148877 M 72504 556 2810 ∧
    (53 : Int)∣72504 ∧ (53 : Int)∣M ∧
    (53 : Int)^2∣Probe 1 265 ((3:Int)^20748) 2279 := by
  have h := near_literal.2.2.2.2.2.2.1
  change M%148877=115434 at h
  rw [localPair,h]
  refine ⟨by decide, by decide,?_,by unfold Probe; decide +kernel⟩
  exact ⟨M/53,cofactor53.1.symm⟩

def crtX : Int := 5886961926129403303261009790671788798086492137893399592336625539361888833
def crtY : Int := 4567872156959218397429949505088262843571873989985537766114677258918533501
def crtU : Int := 7184221069141338401231245034003257831701757477442000358110925681655220315

/-- A single CRT triple checks all the positive controls simultaneously.
Only the 1181 factor uses first-power precision in its joint modulus. -/
theorem common_coarse :
    localPair (combined/1181) M crtX crtY crtU ∧
    (338 : Int)∣5*(crtY-crtX)+12*I ∧
    (338 : Int)∣-12*(crtY-crtX)+5*I ∧
    crtU%64=27 ∧ crtU%3=2 ∧
    (∀ i : Fin 7, i≠1 → row i crtU) ∧
    (∀ i : Fin 6, ∀ j : Fin 7, Shell (inert i) 0 (crtU^2-(3:Int)^e j)) ∧
    (∀ j : Fin 7, ((1181 : Int)∣crtU^2-(3:Int)^e j) ↔ grade 1 j=1) := by
  have hm := product_read (by decide : combined/1181∣combined)
  have hp : localPair (combined/1181) M crtX crtY crtU := by
    unfold localPair
    rw [hm]
    decide +kernel
  have di := residue_dvd near_literal.2.2.2.2.2.1
  have s1 : (338 : Int)∣5*(crtY-crtX)+12*I := by
    apply (same_dvd (y := 5*(crtY-crtX)+12*270) _).mpr (by decide +kernel)
    simpa only [show 5*(crtY-crtX)+12*I-(5*(crtY-crtX)+12*270)=12*(I-270) by omega]
      using Int.dvd_mul_of_dvd_right (b := 12) di
  have s2 : (338 : Int)∣-12*(crtY-crtX)+5*I := by
    apply (same_dvd (y := -12*(crtY-crtX)+5*270) _).mpr (by decide +kernel)
    simpa only [show -12*(crtY-crtX)+5*I-(-12*(crtY-crtX)+5*270)=5*(I-270) by omega]
      using Int.dvd_mul_of_dvd_right (b := 5) di
  refine ⟨hp,s1,s2,by decide,by decide,?_,?_,?_⟩
  · unfold row Shell
    decide +kernel
  · unfold Shell
    decide +kernel
  · decide +kernel

end D13MarkedPanel

#print axioms D13MarkedPanel.full_marked_rejected
#print axioms D13MarkedPanel.coarse_at1181
#print axioms D13MarkedPanel.other_marks
#print axioms D13MarkedPanel.inert_witnesses
#print axioms D13MarkedPanel.phase_heads
#print axioms D13MarkedPanel.nonunit53
#print axioms D13MarkedPanel.nonunit_local_pair

#print axioms D13MarkedPanel.common_coarse
