import Std

namespace D13ResiduePrune

/-- The original signed test with z=3-2i. Keep Y-X in the shown order. -/
def OriginalPhase (X Y I T : Int) : Prop :=
  (13 : Int) ∣ T ∧ (338 : Int) ∣ 5*(Y-X)+12*I ∧
    (338 : Int) ∣ -12*(Y-X)+5*I

def phaseRead (M I r : Int) : Int := M-r^2-268*I*r

/-- H is the squared offset. For original rows it is an actual power of 3. -/
def normRead (M H r : Int) : Int := (M+r^2)^2-676*H*r^2

/-- This read does not require the left factor to be a unit. -/
def gapRead (M H g : Int) : Int := g^2+4*M-676*H

def leftNorm (x t : Int) : Int := (13*x)^2+t^2
def rightNorm (J K : Int) : Int := J^2+K^2

/-- Scaled original Gaussian coordinates. For the plus output the input
is I+52*T, where T=13*a*d. Both outputs have denominator 338. -/
def realNum (g i : Int) : Int := 5*g+12*i
def imagNum (g i : Int) : Int := -12*g+5*i

/-- Directly compare the signed numerators with the two original products
in the (3-2i,2+3i) rectangle. The products include their factor of two. -/
theorem signed_coordinates (a s d t : Rat) :
    let w := (3*s+2*t-13*(3*a+2*d))/26
    let v := (-2*s+3*t-13*(-2*a+3*d))/26
    let g := s^2+(13*d)^2-t^2-(13*a)^2
    let i := 2*(s*t-169*a*d)
    let T := 13*a*d
    let wA := w+3*a
    let vA := v-2*a
    let wD := w+2*d
    let vD := v+3*d
    676*(w*(w+3*a+2*d)-v*(v-2*a+3*d)) = 5*g+12*i ∧
    676*(w*(v-2*a+3*d)+v*(w+3*a+2*d)) = -12*g+5*i ∧
    676*(wA*wD-vA*vD) = 5*g+12*(i+52*T) ∧
    676*(wA*vD+vA*wD) = -12*g+5*(i+52*T) := by
  dsimp only
  let A := 3*s+2*t-13*(3*a+2*d)
  let L := -2*s+3*t-13*(-2*a+3*d)
  let w := A/26
  let v := L/26
  change
    676*(w*(w+3*a+2*d)-v*(v-2*a+3*d)) = _ ∧
    676*(w*(v-2*a+3*d)+v*(w+3*a+2*d)) = _ ∧
    676*((w+3*a)*(w+2*d)-(v-2*a)*(v+3*d)) = _ ∧
    676*((w+3*a)*(v+3*d)+(v-2*a)*(w+2*d)) = _
  have hw : 26*w=A := by
    unfold w
    rw [Rat.mul_comm,Rat.div_mul_cancel (by decide)]
  have hv : 26*v=L := by
    unfold v
    rw [Rat.mul_comm,Rat.div_mul_cancel (by decide)]
  refine ⟨?_,?_,?_,?_⟩
  · calc
      _ = (26*w)*(26*w+78*a+52*d)-(26*v)*(26*v-52*a+78*d) := by grind only
      _ = _ := by rw [hw,hv]; dsimp [A,L]; grind only
  · calc
      _ = (26*w)*(26*v-52*a+78*d)+(26*v)*(26*w+78*a+52*d) := by grind only
      _ = _ := by rw [hw,hv]; dsimp [A,L]; grind only
  · calc
      _ = (26*w+78*a)*(26*w+52*d)-(26*v-52*a)*(26*v+78*d) := by grind only
      _ = _ := by rw [hw,hv]; dsimp [A,L]; grind only
  · calc
      _ = (26*w+78*a)*(26*v+78*d)+(26*v-52*a)*(26*w+52*d) := by grind only
      _ = _ := by rw [hw,hv]; dsimp [A,L]; grind only

theorem original_outputs {A S x J K t X Y U I T : Int}
    (a : x*K=A) (s : J*t=13*S)
    (xy : X*Y=leftNorm x t*rightNorm J K) (tr : X+Y=26*U)
    (i : I=2*(K*t-13*x*J)) (tt : T=x*J) :
    realNum (Y-X) I ^ 2 + imagNum (Y-X) I ^ 2 =
      338^2*(U^2-(A+S)^2) ∧
    realNum (Y-X) (I+52*T) ^ 2 + imagNum (Y-X) (I+52*T) ^ 2 =
      338^2*(U^2-(S-A)^2) := by
  have ml : 4*(leftNorm x t*rightNorm J K)=676*(A+S)^2+I^2 := by
    have n : 13*(A+S)=13*(x*K)+J*t := by omega
    have n2 := congrArg (fun v : Int => v^2) n
    unfold leftNorm rightNorm
    grind only
  have mr : 4*(leftNorm x t*rightNorm J K)=676*(S-A)^2+(I+52*T)^2 := by
    have n : 13*(S-A)=J*t-13*(x*K) := by omega
    have n2 := congrArg (fun v : Int => v^2) n
    unfold leftNorm rightNorm
    grind only
  have tr2 := congrArg (fun v : Int => v^2) tr
  unfold realNum imagNum
  constructor <;> grind only

theorem plus_minus_integral_gate {g i T : Int} (h : (13 : Int) ∣ T) :
    ((338 : Int) ∣ realNum g i ∧ (338 : Int) ∣ imagNum g i) ↔
    ((338 : Int) ∣ realNum g (i+52*T) ∧ (338 : Int) ∣ imagNum g (i+52*T)) := by
  obtain ⟨k,hk⟩ := h
  unfold realNum imagNum
  constructor
  · rintro ⟨⟨u,hu⟩,⟨v,hv⟩⟩
    exact ⟨⟨u+24*k,by omega⟩,⟨v+10*k,by omega⟩⟩
  · rintro ⟨⟨u,hu⟩,⟨v,hv⟩⟩
    exact ⟨⟨u-24*k,by omega⟩,⟨v-10*k,by omega⟩⟩

private theorem same_dvd {m f g : Int} (h : m ∣ f-g) : (m ∣ f) ↔ (m ∣ g) := by
  constructor
  · intro d
    have t := Int.dvd_sub d h
    rwa [show f-(f-g)=g by omega] at t
  · intro d
    have t := Int.dvd_add h d
    rwa [show f-g+g=f by omega] at t

private theorem cancel_left {m a b : Int} (u : m.gcd a=1) :
    (m ∣ a*b) ↔ (m ∣ b) := by
  have h := @Int.dvd_gcd_mul_iff_dvd_mul m a b
  rw [u,Int.ofNat_one,Int.one_mul] at h
  exact h.symm

private theorem cancel_sq {m a b : Int} (u : m.gcd a=1) :
    (m ∣ a^2*b) ↔ (m ∣ b) := by
  rw [show a^2*b=a*(a*b) by grind only, cancel_left u, cancel_left u]

theorem unit_transport {m X r : Int} (h : m ∣ X-r) (u : m.gcd r=1) :
    m.gcd X=1 := by
  let d := m.gcd X
  have dm : (d : Int)∣m := Int.gcd_dvd_left m X
  have dx : (d : Int)∣X := Int.gcd_dvd_right m X
  have dr : (d : Int)∣r := (same_dvd (Int.dvd_trans dm h)).mp dx
  have h1 : d ∣ 1 := u ▸ Int.dvd_gcd dm dr
  exact Nat.eq_one_of_dvd_one h1

private theorem signed_residue {X Y I T : Int} (even : (2 : Int)∣I) :
    OriginalPhase X Y I T ↔ (13 : Int)∣T ∧ (338 : Int)∣Y-X-268*I := by
  constructor
  · rintro ⟨d,⟨k,hk⟩,_⟩
    exact ⟨d,⟨203*k-3*(Y-X)-8*I,by omega⟩⟩
  · rintro ⟨d,⟨k,hk⟩⟩
    obtain ⟨l,hl⟩ := even
    exact ⟨d,⟨5*k+4*I,by omega⟩,⟨-12*k-19*l,by omega⟩⟩

theorem phase_transport {X Y M I r : Int}
    (xy : X*Y=M) (h : (338 : Int)∣X-r) :
    ((338 : Int)∣phaseRead M I r) ↔ ((338 : Int)∣X*(Y-X-268*I)) := by
  apply same_dvd
  unfold phaseRead
  have diff : M-r^2-268*I*r-X*(Y-X-268*I)=(X-r)*(X+r+268*I) := by
    grind only
  rw [diff]
  exact Int.dvd_mul_of_dvd_left h

/-- A failing signed probe excludes this residue even at a nonunit. -/
theorem phase_necessary {X Y M I T r : Int}
    (xy : X*Y=M) (h : (338 : Int)∣X-r) (even : (2 : Int)∣I)
    (orig : OriginalPhase X Y I T) :
    (13 : Int)∣T ∧ (338 : Int)∣phaseRead M I r := by
  obtain ⟨a,b⟩ := (signed_residue even).mp orig
  exact ⟨a,(phase_transport xy h).mpr (Int.dvd_mul_of_dvd_right b)⟩

theorem phase_exact {X Y M I T r : Int}
    (xy : X*Y=M) (h : (338 : Int)∣X-r) (even : (2 : Int)∣I)
    (u : (338 : Int).gcd r=1) :
    OriginalPhase X Y I T ↔ (13 : Int)∣T ∧ (338 : Int)∣phaseRead M I r := by
  rw [signed_residue even,phase_transport xy h,cancel_left (unit_transport h u)]

theorem norm_transport {m M H X r : Int} (h : m∣X-r) :
    (m∣normRead M H r) ↔ (m∣normRead M H X) := by
  apply same_dvd
  unfold normRead
  have diff : (M+r^2)^2-676*H*r^2-((M+X^2)^2-676*H*X^2)=
      -((X-r)*(X+r)*(2*M+r^2+X^2-676*H)) := by grind only
  rw [diff,Int.dvd_neg]
  exact Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left h)

/-- Reduce M and H before evaluating the probe. -/
theorem norm_parameters {m M M' H H' r : Int} (a : m∣M-M') (b : m∣H-H') :
    (m∣normRead M H r) ↔ (m∣normRead M' H' r) := by
  apply same_dvd
  unfold normRead
  have d : (M+r^2)^2-676*H*r^2-((M'+r^2)^2-676*H'*r^2) =
      (M-M')*(M+M'+2*r^2)-(H-H')*(676*r^2) := by grind only
  rw [d]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_left a) (Int.dvd_mul_of_dvd_left b)

theorem phase_parameters {M M' I I' r : Int} (a : (338 : Int)∣M-M')
    (b : (338 : Int)∣I-I') :
    ((338 : Int)∣phaseRead M I r) ↔ ((338 : Int)∣phaseRead M' I' r) := by
  apply same_dvd
  unfold phaseRead
  have d : M-r^2-268*I*r-(M'-r^2-268*I'*r) =
      (M-M')-(I-I')*(268*r) := by grind only
  rw [d]
  exact Int.dvd_sub a (Int.dvd_mul_of_dvd_left b)

/-- The zero residue is impossible when the product is nonzero there. -/
theorem left_zero_impossible {m X Y M : Int} (xy : X*Y=M) (hm : ¬ m∣M) :
    ¬ m∣X := fun hx => hm (xy ▸ Int.dvd_mul_of_dvd_left hx)

theorem norm_exact {m X Y M U H r : Int} (xy : X*Y=M) (tr : X+Y=26*U)
    (h : m∣X-r) (u : m.gcd r=1) (u26 : m.gcd 26=1) :
    (m∣normRead M H r) ↔ (m∣U^2-H) := by
  rw [norm_transport h]
  have e : normRead M H X = X^2*(26^2*(U^2-H)) := by
    unfold normRead
    have z : M+X^2=X*(26*U) := by grind only
    rw [z]
    grind only
  rw [e,cancel_sq (unit_transport h u),cancel_sq u26]

theorem gap_exact {m X Y M U H g : Int} (xy : X*Y=M) (tr : X+Y=26*U)
    (h : m∣Y-X-g) (u26 : m.gcd 26=1) :
    (m∣gapRead M H g) ↔ (m∣U^2-H) := by
  have hd : m∣gapRead M H g-676*(U^2-H) := by
    have e : gapRead M H g-676*(U^2-H) = -((Y-X-g)*(Y-X+g)) := by
      unfold gapRead
      have tr2 := congrArg (fun v : Int => v^2) tr
      grind only
    rw [e,Int.dvd_neg]
    exact Int.dvd_mul_of_dvd_left h
  exact (same_dvd hd).trans (cancel_sq u26)

/-- If both factors vanish at a local modulus, the norm nondivisibility
test is automatic when that modulus misses the squared offset. -/
theorem zero_factors_clear {m X Y U H : Int} (tr : X+Y=26*U)
    (a : m∣X) (b : m∣Y) (u26 : m.gcd 26=1) (nc : ¬ m∣H) : ¬ m∣U^2-H := by
  have hu : m∣U := (cancel_left u26).mp (tr ▸ Int.dvd_add a b)
  have sq : m∣U^2 := by rw [Int.pow_succ,Int.pow_one]; exact Int.dvd_mul_of_dvd_left hu
  intro d
  exact nc ((same_dvd d).mp sq)

/-- Local rejection at the original shell p^j exactly transports to the
same shell for a unit left residue. It is valid at all j independently. -/
theorem norm_shell {p X Y M U H r : Int} {j : Nat}
    (xy : X*Y=M) (tr : X+Y=26*U)
    (h : p^(j+1)∣X-r) (uj : (p^j : Int).gcd r=1)
    (uk : (p^(j+1) : Int).gcd r=1) (vj : (p^j : Int).gcd 26=1)
    (vk : (p^(j+1) : Int).gcd 26=1) :
    ((p^j∣normRead M H r) ∧ ¬p^(j+1)∣normRead M H r) ↔
      ((p^j∣U^2-H) ∧ ¬p^(j+1)∣U^2-H) := by
  have low : p^j ∣ X-r := Int.dvd_trans ⟨p,Int.pow_succ ..⟩ h
  rw [norm_exact xy tr low uj vj,norm_exact xy tr h uk vk]

structure Read where
  modulus : Int
  offsetSquared : Int
  residue : Int

/-- A joint branch may contain arbitrary local moduli and squared offsets.
A single rejected entry excludes every realization of the branch. -/
theorem unit_branch_exact {X Y M U I T r : Int} (tests : List Read)
    (xy : X*Y=M) (tr : X+Y=26*U) (even : (2 : Int)∣I)
    (sat : (338 : Int)∣X-r) (pu : (338 : Int).gcd r=1)
    (classes : ∀ t ∈ tests, t.modulus∣X-t.residue)
    (units : ∀ t ∈ tests, t.modulus.gcd t.residue=1 ∧ t.modulus.gcd 26=1) :
    (OriginalPhase X Y I T ∧ ∀ t ∈ tests, ¬ t.modulus∣U^2-t.offsetSquared) ↔
      ((13 : Int)∣T ∧ (338 : Int)∣phaseRead M I r) ∧
        ∀ t ∈ tests, ¬ t.modulus∣normRead M t.offsetSquared t.residue := by
  rw [phase_exact xy sat even pu]
  constructor
  · rintro ⟨s,ok⟩
    exact ⟨s,fun t ht hit => ok t ht
      ((norm_exact xy tr (classes t ht) (units t ht).1 (units t ht).2).mp hit)⟩
  · rintro ⟨s,ok⟩
    exact ⟨s,fun t ht hit => ok t ht
      ((norm_exact xy tr (classes t ht) (units t ht).1 (units t ht).2).mpr hit)⟩

end D13ResiduePrune

#print axioms D13ResiduePrune.original_outputs
#print axioms D13ResiduePrune.plus_minus_integral_gate
#print axioms D13ResiduePrune.phase_necessary
#print axioms D13ResiduePrune.unit_branch_exact
#print axioms D13ResiduePrune.gap_exact
#print axioms D13ResiduePrune.zero_factors_clear
#print axioms D13ResiduePrune.norm_shell

#print axioms D13ResiduePrune.signed_coordinates
