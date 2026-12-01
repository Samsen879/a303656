import Std

namespace D13SquareShell

def Shell (p : Int) (k : Nat) (n : Int) : Prop :=
  p^k∣n ∧ ¬ p^(k+1)∣n

def Probe (b M H r : Int) : Int := (M+b*r^2)^2-676*H*r^2
def Gap (M H g : Int) : Int := g^2+4*M-676*H

theorem same_dvd {m x y : Int} (h : m∣x-y) : (m∣x) ↔ (m∣y) := by
  constructor
  · intro hd
    have z := Int.dvd_sub hd h
    rwa [show x-(x-y)=y by omega] at z
  · intro hd
    have z := Int.dvd_add h hd
    rwa [show x-y+y=x by omega] at z

theorem residue_dvd {m x y : Int} (h : x % m = y) : m∣x-y :=
  ⟨x/m, by have z := Int.mul_ediv_add_emod x m; omega⟩

theorem cancel {m u b : Int} (h : m.gcd u=1) : (m∣u*b) ↔ (m∣b) := by
  have g := @Int.dvd_gcd_mul_iff_dvd_mul m u b
  rw [h, Int.ofNat_one, Int.one_mul] at g
  exact g.symm

theorem cancel_square {m u b : Int} (h : m.gcd u=1) : (m∣u^2*b) ↔ (m∣b) := by
  rw [show u^2*b=u*(u*b) by grind only, cancel h, cancel h]

theorem unit_lift {p r x : Int} {k : Nat} (h : p∣x-r) (g : p.gcd r=1) :
    (p^k : Int).gcd x=1 := by
  let d := p.gcd x
  have dp : (d:Int)∣p := Int.gcd_dvd_left p x
  have dx : (d:Int)∣x := Int.gcd_dvd_right p x
  have dr := (same_dvd (Int.dvd_trans dp h)).mp dx
  have dd : d ∣ 1 := g ▸ Int.dvd_gcd dp dr
  exact Int.gcd_pow_left_of_gcd_eq_one (Nat.eq_one_of_dvd_one dd)

private theorem probe_class {m b M H r x : Int} (h : m∣x-r) :
    (m∣Probe b M H r) ↔ (m∣Probe b M H x) := by
  apply same_dvd
  unfold Probe
  have e : (M+b*r^2)^2-676*H*r^2-((M+b*x^2)^2-676*H*x^2) =
      -((x-r)*(x+r)*(b*(2*M+b*r^2+b*x^2)-676*H)) := by grind only
  rw [e,Int.dvd_neg]
  exact Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left h)

theorem probe_material {m b Q Q' H r : Int} (h : m∣Q-Q') :
    (m∣Probe b Q H r) ↔ (m∣Probe b Q' H r) := by
  apply same_dvd
  unfold Probe
  have z : (Q+b*r^2)^2-676*H*r^2-((Q'+b*r^2)^2-676*H*r^2) =
      (Q-Q')*(Q+Q'+2*b*r^2) := by grind only
  rw [z]
  exact Int.dvd_mul_of_dvd_left h

private theorem probe_scale {X Y U L b Q H : Int}
    (xl : X=b*L) (ly : L*Y=Q) (tr : X+Y=26*U) :
    Probe b Q H L = L^2*(26^2*(U^2-H)) := by
  unfold Probe
  have z : Q+b*L^2=L*(26*U) := by grind only
  rw [z]
  grind only

private theorem shifted_divisor (p : Int) (s k : Nat) : p^k ∣ p^(k+s) :=
  ⟨p^s, Int.pow_add p k s⟩

/-- The cofactor probe uses X=bL and Q=LY=M/b. It is exact at the original
row precision using the residue of L, including when X is nonunit. -/
theorem cofactor_read {p X Y U L b Q H r : Int} {k : Nat}
    (xl : X=b*L) (ly : L*Y=Q) (tr : X+Y=26*U)
    (rClass : p^k∣L-r) (lp : p.gcd L=1) (u26 : p.gcd 26=1) :
    (p^k∣Probe b Q H r) ↔ (p^k∣U^2-H) := by
  rw [probe_class rClass,probe_scale xl ly tr,
    cancel_square (Int.gcd_pow_left_of_gcd_eq_one lp),
    cancel_square (Int.gcd_pow_left_of_gcd_eq_one u26)]

/-- To recover the cofactor residue from X, read X modulo p^(a+k+1)
together with a checked equality X=p^a*L. -/
theorem cofactor_shell {p X Y U L Q H r : Int} {a k : Nat}
    (pn : p≠0) (xl : X=p^a*L) (ly : L*Y=Q) (tr : X+Y=26*U)
    (xClass : p^(a+(k+1))∣X-p^a*r)
    (rp : p.gcd r=1) (u26 : p.gcd 26=1) :
    Shell p k (Probe (p^a) Q H r) ↔ Shell p k (U^2-H) := by
  have hi : p^(k+1)∣L-r := by
    rw [xl,Int.pow_add,show p^a*L-p^a*r=p^a*(L-r) by grind only,
      Int.mul_dvd_mul_iff_left (Int.pow_ne_zero pn)] at xClass
    exact xClass
  have lo := Int.dvd_trans (shifted_divisor p 1 k) hi
  have one : p∣L-r := by
    apply Int.dvd_trans ?_ hi
    rw [Int.pow_add,Int.pow_one]
    exact Int.dvd_mul_of_dvd_right (Int.dvd_refl p)
  have uL : p.gcd L=1 := by simpa only [Int.pow_one] using unit_lift (k := 1) one rp
  unfold Shell
  rw [cofactor_read xl ly tr lo uL u26,cofactor_read xl ly tr hi uL u26]

theorem unit_shell {p X Y M U H r : Int} {k : Nat}
    (pn : p≠0) (xy : X*Y=M) (tr : X+Y=26*U)
    (rClass : p^(k+1)∣X-r) (rp : p.gcd r=1) (u26 : p.gcd 26=1) :
    Shell p k (Probe 1 M H r) ↔ Shell p k (U^2-H) := by
  simpa only [Int.pow_zero] using
    (cofactor_shell (a := 0) (H := H) pn (by simp : X=p^0*X) xy tr
      (by simpa using rClass) rp u26)

/-- Without cofactor normalization, the same shell is shifted by 2a. -/
theorem raw_nonunit_shell {p X Y M U L H : Int} {a k : Nat}
    (pn : p≠0) (xy : X*Y=M) (tr : X+Y=26*U) (xl : X=p^a*L)
    (lp : p.gcd L=1) (u26 : p.gcd 26=1) :
    Shell p (2*a+k) (Probe 1 M H X) ↔ Shell p k (U^2-H) := by
  have z := probe_scale (b := 1) (L := X) (Q := M) (H := H)
    (by simp : X=1*X) xy tr
  have r : Probe 1 M H X = p^(2*a)*(L^2*(26^2*(U^2-H))) := by
    rw [z,xl,show 2*a=a*2 by omega,Int.pow_mul]
    grind only
  unfold Shell
  rw [r,Int.pow_add p (2*a) k,show 2*a+k+1=2*a+(k+1) by omega,
    Int.pow_add p (2*a) (k+1)]
  rw [Int.mul_dvd_mul_iff_left (Int.pow_ne_zero pn),
    Int.mul_dvd_mul_iff_left (Int.pow_ne_zero pn)]
  rw [cancel_square (Int.gcd_pow_left_of_gcd_eq_one lp),
    cancel_square (Int.gcd_pow_left_of_gcd_eq_one lp),
    cancel_square (Int.gcd_pow_left_of_gcd_eq_one u26),
    cancel_square (Int.gcd_pow_left_of_gcd_eq_one u26)]

theorem raw_nonunit_class {p X Y M U L H r : Int} {a k : Nat}
    (pn : p≠0) (xy : X*Y=M) (tr : X+Y=26*U) (xl : X=p^a*L)
    (lp : p.gcd L=1) (u26 : p.gcd 26=1) (cls : p^(2*a+k+1)∣X-r) :
    Shell p (2*a+k) (Probe 1 M H r) ↔ Shell p k (U^2-H) := by
  have lo := Int.dvd_trans (shifted_divisor p 1 (2*a+k)) cls
  exact (and_congr (probe_class lo) (not_congr (probe_class cls))).trans
    (raw_nonunit_shell pn xy tr xl lp u26)

/-- At the unnormalized square-marked precision, p|X erases every row. -/
theorem raw_square_blind {p X Y M U H : Int}
    (xy : X*Y=M) (tr : X+Y=26*U) (b : p∣X) :
    p^2∣Probe 1 M H X := by
  rw [probe_scale (b := 1) (L := X) (Q := M) (H := H)
    (by simp : X=1*X) xy tr]
  exact Int.dvd_mul_of_dvd_left ((Int.pow_dvd_pow_iff (by decide : (2:Nat)≠0)).mpr b)

theorem gap_read {m X Y M U H g : Int} (xy : X*Y=M) (tr : X+Y=26*U)
    (cls : m∣Y-X-g) (u26 : m.gcd 26=1) :
    (m∣Gap M H g) ↔ (m∣U^2-H) := by
  have sq := congrArg (fun v : Int => v^2) tr
  have e : Gap M H g-26^2*(U^2-H) = -((Y-X-g)*(Y-X+g)) := by
    unfold Gap
    grind only
  exact (same_dvd (e ▸ Int.dvd_neg.mpr (Int.dvd_mul_of_dvd_left cls))).trans
    (cancel_square u26)

theorem gap_shell {p X Y M U H g : Int} {k : Nat}
    (xy : X*Y=M) (tr : X+Y=26*U)
    (cls : p^(k+1)∣Y-X-g) (u26 : p.gcd 26=1) :
    Shell p k (Gap M H g) ↔ Shell p k (U^2-H) := by
  unfold Shell
  rw [gap_read xy tr (Int.dvd_trans (shifted_divisor p 1 k) cls)
    (Int.gcd_pow_left_of_gcd_eq_one u26),gap_read xy tr cls
    (Int.gcd_pow_left_of_gcd_eq_one u26)]

/-- Tangency kills the whole exact-one row once the coarse hit is required.
The square-kernel condition holds at any prime. No factor is assumed a unit. -/
theorem tangent_reject {p X Y M U H : Int}
    (xy : X*Y=M) (tr : X+Y=26*U)
    (kernel : ∀ z : Int, p∣z^2 → p∣z) (u26 : p.gcd 26=1)
    (tangent : p^2∣M-169*H) : ¬ Shell p 1 (U^2-H) := by
  have eq : (Y-X)^2 = 676*(U^2-H)-4*(M-169*H) := by
    have sq := congrArg (fun v : Int => v^2) tr
    grind only
  have pM : p∣M-169*H := by
    apply Int.dvd_trans ?_ tangent
    rw [Int.pow_succ,Int.pow_one]
    exact Int.dvd_mul_of_dvd_left (Int.dvd_refl p)
  rintro ⟨hit,miss⟩
  rw [Int.pow_one] at hit
  have z : p∣Y-X := kernel _ (eq ▸ Int.dvd_sub (Int.dvd_mul_of_dvd_right hit)
    (Int.dvd_mul_of_dvd_right pM))
  have z2 := (Int.pow_dvd_pow_iff (by decide : (2:Nat)≠0)).mpr z
  have d := Int.dvd_add z2 (Int.dvd_mul_of_dvd_right (b := 4) tangent)
  rw [show (Y-X)^2+4*(M-169*H)=26^2*(U^2-H) by rw [eq]; grind only] at d
  exact miss ((cancel_square (Int.gcd_pow_left_of_gcd_eq_one u26)).mp d)

end D13SquareShell

#print axioms D13SquareShell.unit_shell
#print axioms D13SquareShell.cofactor_shell
#print axioms D13SquareShell.raw_nonunit_shell
#print axioms D13SquareShell.raw_square_blind
#print axioms D13SquareShell.gap_shell
#print axioms D13SquareShell.tangent_reject

#print axioms D13SquareShell.raw_nonunit_class
