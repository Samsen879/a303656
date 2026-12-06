import GaussianCoupled

namespace GaussianFixed

open D13Descent (Integral Gaussian)
open GaussianExtract (nrm pMinus pPlus scale_integral_iff)

local macro "push_casts" : tactic =>
  `(tactic| simp only [Rat.intCast_add, Rat.intCast_sub, Rat.intCast_mul,
    Rat.intCast_pow, Rat.intCast_natCast, Rat.intCast_ofNat, Rat.intCast_neg] at *)

private theorem cancel {n x y : Rat} (hn : n ≠ 0) (h : n*x=n*y) : x=y := by
  have eq := congrArg (fun q : Rat => n⁻¹*q) h
  simpa only [← Rat.mul_assoc,Rat.inv_mul_cancel n hn,Rat.one_mul] using eq

private theorem prod_nz {x y : Rat} (hx : x ≠ 0) (hy : y ≠ 0) : x*y≠0 :=
  fun h => (Rat.mul_eq_zero.mp h).elim hx hy

private theorem fact (p : Int) (q : Rat) (hq : q≠0) :
    q*((p : Rat)/q)=(p : Rat) := by rw [Rat.mul_comm,Rat.div_mul_cancel hq]

private theorem reduced (x : Rat) : Int.gcd (x.den : Int) x.num=1 := by
  rw [Int.gcd_comm]
  exact x.reduced

private theorem num_scale (x : Rat) : (x.den : Rat)*x=(x.num : Rat) := by
  have frac := Rat.num_divInt_den x
  rw [Rat.divInt_eq_div,Rat.intCast_natCast] at frac
  conv => lhs; rhs; rw [← frac]
  rw [Rat.mul_comm,Rat.div_mul_cancel (by simp [x.den_nz])]

private theorem gcd_odd_two (N : Int) (h : N%2=1) : Int.gcd N 2=1 := by
  have hN : N=2*(N/2)+1 := by omega
  conv => lhs; lhs; rw [hN]
  rw [Int.gcd_mul_left_add_left]
  decide

private theorem drop_unit {m n j : Int} (cp : Int.gcd m n=1) (h : m ∣ n*j) : m ∣ j := by
  have dg := Int.dvd_gcd_mul_iff_dvd_mul.mpr h
  rwa [cp,Int.ofNat_one,Int.one_mul] at dg

private theorem gcd_factor {m n k : Int} (cp : Int.gcd m n=1) (h : k ∣ n) :
    Int.gcd m k=1 := by
  have dg := Int.gcd_dvd_gcd_of_dvd_right m h
  rwa [cp,Nat.dvd_one] at dg

private theorem cancel_square {m p q : Int} (cp : Int.gcd m p=1)
    (h : m^2 ∣ p^2*q) : m^2 ∣ q :=
  drop_unit (Int.pow_gcd_pow_of_gcd_eq_one cp) h

/-- The test data are integer-only. The two moduli are the reduced
denominators after norm scaling, with the minus first factor unscaled too. -/
structure Slots (N A S : Int) (D E : Nat) (x J K Y : Int) : Prop where
  positive : 0<D ∧ 0<E
  disjoint : D.gcd E=1
  parity : (¬ 2 ∣ D) ∧ (¬ 2 ∣ E)
  allocations : x*K=A ∧ J*Y=N*S
  cross_norm : N ∣ x*J
  left_reduced : Int.gcd (D : Int) (N*x)=1 ∧ Int.gcd (D : Int) Y=1
  right_reduced : Int.gcd (E : Int) J=1 ∧ Int.gcd (E : Int) K=1
  left_square : (D : Int)^2 ∣ (N*x)^2+Y^2
  right_square : (E : Int)^2 ∣ J^2+K^2

def firstA (D E : Nat) (x : Int) : Rat := (((E : Int)*x : Int) : Rat)/(D : Rat)
def secondA (D E : Nat) (K : Int) : Rat := (((D : Int)*K : Int) : Rat)/(E : Rat)
def firstS (N : Int) (D E : Nat) (J : Int) : Rat :=
  (((D : Int)*J : Int) : Rat)/((N : Rat)*(E : Rat))
def secondS (D E : Nat) (Y : Int) : Rat := (((E : Int)*Y : Int) : Rat)/(D : Rat)

def oriented (u v : Int) (D E : Nat) (x J K Y : Int) : Prop :=
  let N := nrm u v
  ∃ L R : Int, (N*x)^2+Y^2=(D : Int)^2*L ∧ J^2+K^2=(E : Int)^2*R ∧
    let c := (D : Int)^2*R-(E : Int)^2*L
    let i := 2*(K*Y-(N*x)*J)
    (2*N^2 ∣ (u^2-v^2)*c-2*u*v*i) ∧ (2*N^2 ∣ 2*u*v*c+(u^2-v^2)*i)

/-- One norm-unit product suffices. The other product may contain norm
primes, as it does in the original D=13 stock. -/
theorem extract_slots (u v A S : Int) (hn : nrm u v≠0)
    (hp : Int.gcd u v=1) (ho : nrm u v%2=1) (unit : Int.gcd (nrm u v) S=1)
    (a s d t : Rat) (ha : a*s=(A : Rat)) (hs : d*t=(S : Rat))
    (hm : (pMinus u v a s d t).integral) (hq : (pPlus u v a s d t).integral) :
    ∃ D E : Nat, ∃ x J K Y : Int, Slots (nrm u v) A S D E x J K Y ∧
      a=firstA D E x ∧ s=secondA D E K ∧ d=firstS (nrm u v) D E J ∧ t=secondS D E Y := by
  let N := nrm u v
  let alpha := (N : Rat)*a
  let delta := (N : Rat)*d
  let D := alpha.den
  let E := delta.den
  have h := GaussianCoupled.minus_forces_coupling u v hn a s d t ⟨A,ha.symm⟩ ⟨S,hs.symm⟩ hm
  obtain ⟨X,x0⟩ := h.right_cross.1
  obtain ⟨J,j0⟩ := h.left_cross.1
  obtain ⟨K,k0⟩ := h.left_cross.2
  obtain ⟨Y,y0⟩ := h.right_cross.2
  change alpha.num=(E : Int)*X at x0
  change delta.num=(D : Int)*J at j0
  change s.num=(D : Int)*K at k0
  change t.num=(E : Int)*Y at y0
  have nd : (D : Rat)≠0 := by simp [D,alpha.den_nz]
  have ne : (E : Rat)≠0 := by simp [E,delta.den_nz]
  have nn : (N : Rat)≠0 := by simpa [N] using hn
  have ax : (D : Rat)*alpha=(((E : Int)*X : Int) : Rat) := by rw [← x0]; exact num_scale alpha
  have dj : (E : Rat)*delta=(((D : Int)*J : Int) : Rat) := by rw [← j0]; exact num_scale delta
  have eS : E=s.den := h.right_eq
  have dT : D=t.den := h.left_eq
  have sk : (E : Rat)*s=(((D : Int)*K : Int) : Rat) := by rw [← k0,eS]; exact num_scale s
  have ty : (D : Rat)*t=(((E : Int)*Y : Int) : Rat) := by rw [← y0,dT]; exact num_scale t
  have a1 : X*K=N*A := by
    apply Rat.intCast_inj.mp
    push_casts
    apply cancel (prod_nz nd ne)
    dsimp only [alpha] at ax
    grind only
  have s1 : J*Y=N*S := by
    apply Rat.intCast_inj.mp
    push_casts
    apply cancel (prod_nz nd ne)
    dsimp only [delta] at dj
    grind only
  obtain ⟨b,hb⟩ := GaussianExtract.cross_product_integral u v hp ho a s d t hm hq
  have cross : 2*(X*J)=N^2*b := by
    apply Rat.intCast_inj.mp
    push_casts
    apply cancel (prod_nz nd ne)
    dsimp only [alpha] at ax
    dsimp only [delta] at dj
    grind only
  have cross' : N^2 ∣ X*J := drop_unit
    (Int.gcd_pow_left_of_gcd_eq_one (k := 2) (gcd_odd_two N ho)) ⟨b,cross⟩
  have nX : N ∣ X := by
    have h0 : N^2 ∣ (X*J)*Y := Int.dvd_trans cross' (Int.dvd_mul_right _ _)
    rw [show (X*J)*Y=N*(S*X) by grind only,show N^2=N*N by grind only] at h0
    exact drop_unit unit (Int.dvd_of_mul_dvd_mul_left (by exact hn : N≠0) h0)
  obtain ⟨x,xx⟩ := nX
  have hx : x*K=A := by
    apply Int.eq_of_mul_eq_mul_left (by exact hn : N≠0)
    grind only
  have hcross : N ∣ x*J := by
    rw [xx,show N*x*J=N*(x*J) by grind only,show N^2=N*N by grind only] at cross'
    exact Int.dvd_of_mul_dvd_mul_left (by exact hn : N≠0) cross'
  have dc : Int.gcd (D : Int) (E : Int)=1 := by
    simpa only [Int.gcd_eq_natAbs_gcd_natAbs,Int.natAbs_natCast] using h.coprime
  have ec : Int.gcd (E : Int) (D : Int)=1 := by rw [Int.gcd_comm,dc]
  have sqD : (D : Int)^2 ∣ (N*x)^2+Y^2 := by
    have e := h.left_square
    change (D : Int)^2 ∣ alpha.num^2+t.num^2 at e
    rw [x0,xx,y0,show ((E : Int)*(N*x))^2+((E : Int)*Y)^2=(E : Int)^2*((N*x)^2+Y^2)
      by grind only] at e
    exact cancel_square dc e
  have sqE : (E : Int)^2 ∣ J^2+K^2 := by
    have e := h.right_square
    change (E : Int)^2 ∣ delta.num^2+s.num^2 at e
    rw [j0,k0,show ((D : Int)*J)^2+((D : Int)*K)^2=(D : Int)^2*(J^2+K^2)
      by grind only] at e
    exact cancel_square ec e
  have ra := reduced alpha
  have rs := reduced s
  have rd := reduced delta
  have rt := reduced t
  rw [x0,xx] at ra
  rw [← h.right_eq,k0] at rs
  rw [j0] at rd
  rw [← h.left_eq,y0] at rt
  have slots : Slots N A S D E x J K Y := {
    positive := ⟨alpha.den_pos,delta.den_pos⟩
    disjoint := h.coprime
    parity := ⟨h.left_odd,h.right_odd⟩
    allocations := ⟨hx,s1⟩
    cross_norm := hcross
    left_reduced := ⟨gcd_factor ra ⟨E,by grind only⟩,gcd_factor rt ⟨E,by grind only⟩⟩
    right_reduced := ⟨gcd_factor rd ⟨D,by grind only⟩,gcd_factor rs ⟨D,by grind only⟩⟩
    left_square := sqD
    right_square := sqE
  }
  refine ⟨D,E,x,J,K,Y,slots,?_,?_,?_,?_⟩
  · apply cancel (prod_nz nd nn)
    rw [show (D : Rat)*(N : Rat)*firstA D E x=(N : Rat)*(((E : Int)*x : Int) : Rat) by
      unfold firstA
      rw [Rat.mul_comm (D : Rat) (N : Rat),Rat.mul_assoc,fact _ _ nd]]
    have e := congrArg (fun i : Int => (i : Rat)) xx
    dsimp only [alpha] at ax
    push_casts
    grind only
  · apply cancel ne
    exact sk.trans (fact _ _ ne).symm
  · apply cancel (prod_nz nn ne)
    have f : ((N : Rat)*(E : Rat))*firstS N D E J=(((D : Int)*J : Int) : Rat) :=
      fact _ _ (prod_nz nn ne)
    dsimp only [delta] at dj
    grind only
  · apply cancel nd
    exact ty.trans (fact _ _ nd).symm

private theorem evaluation (N A S : Int) (D E : Nat) (x J K Y L R : Int)
    (nn : (N : Rat)≠0) (h : Slots N A S D E x J K Y)
    (hl : (N*x)^2+Y^2=(D : Int)^2*L) (hr : J^2+K^2=(E : Int)^2*R) :
    let a := firstA D E x
    let s := secondA D E K
    let d := firstS N D E J
    let t := secondS D E Y
    a*s=(A : Rat) ∧ d*t=(S : Rat) ∧ Integral (2*(a*d)) ∧
    (((D : Int)^2*R-(E : Int)^2*L : Int) : Rat) =
      (s^2+((N : Rat)*d)^2)-(t^2+((N : Rat)*a)^2) ∧
    ((2*(K*Y-(N*x)*J) : Int) : Rat)=2*(s*t-((N : Rat)*a)*((N : Rat)*d)) := by
  let a := firstA D E x
  let s := secondA D E K
  let d := firstS N D E J
  let t := secondS D E Y
  have nzD : (D : Rat)≠0 := by simp [Nat.ne_of_gt h.positive.1]
  have nzE : (E : Rat)≠0 := by simp [Nat.ne_of_gt h.positive.2]
  have ad : (D : Rat)*a=(((E : Int)*x : Int) : Rat) := fact _ _ nzD
  have se : (E : Rat)*s=(((D : Int)*K : Int) : Rat) := fact _ _ nzE
  have de : ((N : Rat)*(E : Rat))*d=(((D : Int)*J : Int) : Rat) := fact _ _ (prod_nz nn nzE)
  have td : (D : Rat)*t=(((E : Int)*Y : Int) : Rat) := fact _ _ nzD
  have ha0 := congrArg (fun z : Int => (z : Rat)) h.allocations.1
  have hs0 := congrArg (fun z : Int => (z : Rat)) h.allocations.2
  obtain ⟨z,hz⟩ := h.cross_norm
  have hz0 := congrArg (fun z : Int => (z : Rat)) hz
  have ha : a*s=(A : Rat) := by
    apply cancel (prod_nz nzD nzE)
    push_casts
    grind only
  have hs : d*t=(S : Rat) := by
    apply cancel (prod_nz nn (prod_nz nzD nzE))
    push_casts
    grind only
  have hc : Integral (2*(a*d)) := by
    refine ⟨2*z,cancel (prod_nz nn (prod_nz nzD nzE)) ?_⟩
    push_casts
    grind only
  have hL : t^2+((N : Rat)*a)^2=(((E : Int)^2*L : Int) : Rat) := by
    apply cancel (prod_nz nzD nzD)
    have er := congrArg (fun z : Int => (z : Rat)) hl
    push_casts
    grind only
  have en : (E : Rat)*((N : Rat)*d)=(((D : Int)*J : Int) : Rat) :=
    by rw [← Rat.mul_assoc,Rat.mul_comm (E : Rat) (N : Rat)]; exact de
  have hR : s^2+((N : Rat)*d)^2=(((D : Int)^2*R : Int) : Rat) := by
    apply cancel (prod_nz nzE nzE)
    have er := congrArg (fun z : Int => (z : Rat)) hr
    clear ha0 hs0 hz0 ha hs hc ad de td hL
    push_casts
    calc
      _ = ((E : Rat)*s)^2+((E : Rat)*((N : Rat)*d))^2 := by grind only
      _ = _ := by rw [se,en]; grind only
  have st : s*t=((K*Y : Int) : Rat) := by
    apply cancel (prod_nz nzD nzE)
    push_casts
    grind only
  have off : ((N : Rat)*a)*((N : Rat)*d)=(((N*x)*J : Int) : Rat) := by
    apply cancel (prod_nz nzD nzE)
    clear ha0 hs0 hz0 ha hs hc se de td hL hR st
    push_casts
    calc
      _ = ((N : Rat)*((D : Rat)*a))*((E : Rat)*((N : Rat)*d)) := by grind only
      _ = _ := by rw [ad,en]; grind only
  refine ⟨ha,hs,hc,?_,?_⟩
  · rw [hL,hR,Rat.intCast_sub]
  · rw [st,off]
    push_casts

/-- The remaining computation for an integer slot tuple is an exact pair
of divisibilities in the original orientation. -/
theorem slots_output_iff (u v A S : Int) (D E : Nat) (x J K Y : Int)
    (hn : nrm u v≠0) (hp : Int.gcd u v=1) (ho : nrm u v%2=1)
    (h : Slots (nrm u v) A S D E x J K Y) :
    let a := firstA D E x
    let s := secondA D E K
    let d := firstS (nrm u v) D E J
    let t := secondS D E Y
    ((pMinus u v a s d t).integral ∧ (pPlus u v a s d t).integral) ↔
      oriented u v D E x J K Y := by
  let N := nrm u v
  let a := firstA D E x
  let s := secondA D E K
  let d := firstS N D E J
  let t := secondS D E Y
  have nn : (N : Rat)≠0 := by simpa [N] using hn
  constructor
  · intro outputs
    obtain ⟨L,hL⟩ := h.left_square
    obtain ⟨R,hR⟩ := h.right_square
    obtain ⟨_,_,_,hc,hi⟩ := evaluation N A S D E x J K Y L R nn h hL hR
    obtain ⟨p,q,_⟩ := (GaussianCoupled.simultaneous_phase_test u v hn hp ho a s d t _ _ hc hi).mp outputs
    exact ⟨L,R,hL,hR,p,q⟩
  · rintro ⟨L,R,hL,hR,p,q⟩
    obtain ⟨_,_,cr,hc,hi⟩ := evaluation N A S D E x J K Y L R nn h hL hR
    exact (GaussianCoupled.simultaneous_phase_test u v hn hp ho a s d t _ _ hc hi).mpr ⟨p,q,cr⟩

/-- Exact finite arithmetic characterization for fixed products and given
rational data. No integrality premise on either axis is used. -/
theorem fixed_iff (u v A S : Int) (hn : nrm u v≠0)
    (hp : Int.gcd u v=1) (ho : nrm u v%2=1) (unit : Int.gcd (nrm u v) S=1)
    (a s d t : Rat) :
    (a*s=(A : Rat) ∧ d*t=(S : Rat) ∧ (pMinus u v a s d t).integral ∧
      (pPlus u v a s d t).integral) ↔
    ∃ D E : Nat, ∃ x J K Y : Int, Slots (nrm u v) A S D E x J K Y ∧ oriented u v D E x J K Y ∧
      a=firstA D E x ∧ s=secondA D E K ∧ d=firstS (nrm u v) D E J ∧ t=secondS D E Y := by
  constructor
  · rintro ⟨ha,hs,hm,hq⟩
    obtain ⟨D,E,x,J,K,Y,h,ea,es,ed,et⟩ :=
      extract_slots u v A S hn hp ho unit a s d t ha hs hm hq
    rw [ea,es,ed,et] at hm hq
    exact ⟨D,E,x,J,K,Y,h,
      (slots_output_iff u v A S D E x J K Y hn hp ho h).mp ⟨hm,hq⟩,ea,es,ed,et⟩
  · rintro ⟨D,E,x,J,K,Y,h,p,rfl,rfl,rfl,rfl⟩
    have ⟨L,R,hL,hR,_,_⟩ := p
    have nn : ((nrm u v : Int) : Rat) ≠ 0 := by simpa using hn
    obtain ⟨ha,hs,_,_,_⟩ := evaluation (nrm u v) A S D E x J K Y L R nn h hL hR
    exact ⟨ha,hs,(slots_output_iff u v A S D E x J K Y hn hp ho h).mpr p⟩

private theorem den_fraction (p : Int) (q : Nat) (nz : q≠0)
    (cp : Int.gcd (q : Int) p=1) : (((p : Rat)/(q : Rat)).den)=q := by
  rw [← Rat.intCast_natCast,← Rat.divInt_eq_div,Rat.den_divInt,
    if_neg (by omega : (q : Int) ≠ 0),cp,Int.natAbs_natCast,Nat.div_one]

/-- The integer slots refer to the actual reduced denominators, not
arbitrary equivalent fractional presentations. -/
theorem exact_denominators {N A S : Int} {D E : Nat} {x J K Y : Int}
    (n0 : N≠0) (h : Slots N A S D E x J K Y) :
    (firstA D E x).den=D ∧ ((N : Rat)*firstS N D E J).den=E ∧
      (secondA D E K).den=E ∧ (secondS D E Y).den=D ∧ Int.gcd (D : Int) N=1 := by
  have cp : Int.gcd (D : Int) (E : Int)=1 := by
    simpa only [Int.gcd_eq_natAbs_gcd_natAbs,Int.natAbs_natCast] using h.disjoint
  have pc : Int.gcd (E : Int) (D : Int)=1 := by rw [Int.gcd_comm,cp]
  have gX : Int.gcd (D : Int) x=1 := gcd_factor h.left_reduced.1 ⟨N,by grind only⟩
  have gN : Int.gcd (D : Int) N=1 := gcd_factor h.left_reduced.1 ⟨x,rfl⟩
  have aD : Int.gcd (D : Int) ((E : Int)*x)=1 := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one cp,gX]
  have sE : Int.gcd (E : Int) ((D : Int)*K)=1 := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one pc,h.right_reduced.2]
  have dE : Int.gcd (E : Int) ((D : Int)*J)=1 := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one pc,h.right_reduced.1]
  have tD : Int.gcd (D : Int) ((E : Int)*Y)=1 := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one cp,h.left_reduced.2]
  have nzE : (E : Rat)≠0 := by simp [Nat.ne_of_gt h.positive.2]
  have nzN : (N : Rat)≠0 := by simpa using n0
  have d1 : (N : Rat)*firstS N D E J=((((D : Int)*J : Int) : Rat)/(E : Rat)) := by
    apply cancel nzE
    have f := fact ((D : Int)*J) ((N : Rat)*(E : Rat)) (prod_nz nzN nzE)
    change (N : Rat)*(E : Rat)*firstS N D E J=_ at f
    rw [fact _ _ nzE]
    grind only
  rw [d1]
  change (((((E : Int)*x : Int) : Rat)/(D : Rat)).den=D) ∧
    (((((D : Int)*J : Int) : Rat)/(E : Rat)).den=E) ∧
    (((((D : Int)*K : Int) : Rat)/(E : Rat)).den=E) ∧
    (((((E : Int)*Y : Int) : Rat)/(D : Rat)).den=D) ∧ _
  exact ⟨den_fraction _ _ (Nat.ne_of_gt h.positive.1) aD,
    den_fraction _ _ (Nat.ne_of_gt h.positive.2) dE,
    den_fraction _ _ (Nat.ne_of_gt h.positive.2) sE,
    den_fraction _ _ (Nat.ne_of_gt h.positive.1) tD,gN⟩

/-- The unscaled plus denominator can have an additional norm prime.
This exact division applies whether or not E already contains that prime. -/
theorem plus_denominator {N A S : Int} {D E : Nat} {x J K Y : Int}
    (n0 : 0<N) (h : Slots N A S D E x J K Y) :
    (firstS N D E J).den=(N.natAbs*E)/(Int.gcd N J) := by
  have cp : Int.gcd (D : Int) (E : Int)=1 := by
    simpa only [Int.gcd_eq_natAbs_gcd_natAbs,Int.natAbs_natCast] using h.disjoint
  have gN := (exact_denominators (by omega : N≠0) h).2.2.2.2
  have dUnit : Int.gcd (N*(E : Int)) (D : Int)=1 := by
    rw [Int.gcd_comm,Int.gcd_mul_right_right_of_gcd_eq_one gN,cp]
  have g : Int.gcd (N*(E : Int)) ((D : Int)*J)=Int.gcd N J := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one dUnit,
      Int.gcd_mul_left_left_of_gcd_eq_one h.right_reduced.1]
  have ne : N*(E : Int)≠0 := Int.ne_of_gt (Int.mul_pos n0 (by have := h.positive.2; omega))
  unfold firstS
  rw [← Rat.intCast_natCast,← Rat.intCast_mul,← Rat.divInt_eq_div,Rat.den_divInt,
    if_neg ne,g,Int.natAbs_mul,Int.natAbs_natCast]

private theorem abs_factors {x y A : Int} (ha : A≠0) (h : x*y=A) :
    x.natAbs ≤ A.natAbs ∧ y.natAbs ≤ A.natAbs := by
  have B : 0<A.natAbs := Int.natAbs_pos.mpr ha
  have e := congrArg Int.natAbs h
  rw [Int.natAbs_mul] at e
  exact ⟨Nat.le_of_dvd B ⟨y.natAbs,e.symm⟩,
    Nat.le_of_dvd B ⟨x.natAbs,by rw [← e,Nat.mul_comm]⟩⟩

private theorem square_cut {d : Nat} {x y : Int} (hx : x≠0)
    (cut : (d : Int)^2 ∣ x^2+y^2) :
    d^2 ≤ x.natAbs^2+y.natAbs^2 := by
  have xs : 0 ≤ x^2 := Int.pow_nonneg_of_even (by decide)
  have ys : 0 ≤ y^2 := Int.pow_nonneg_of_even (by decide)
  have pos : 0 < x.natAbs^2+y.natAbs^2 := by
    have e := Nat.pow_pos (Int.natAbs_pos.mpr hx) (n := 2)
    omega
  rw [← Int.natCast_pow] at cut
  have v := Int.ofNat_dvd_left.mp cut
  rw [Int.natAbs_add_of_nonneg xs ys,Int.natAbs_pow,Int.natAbs_pow] at v
  exact Nat.le_of_dvd pos v

/-- Explicit finite domain for fixed nonzero products. The square-divisor
tests remain sharper than these universal bounds. -/
theorem finite_bounds {N A S : Int} {D E : Nat} {x J K Y : Int}
    (hn : N≠0) (ha : A≠0) (hs : S≠0) (h : Slots N A S D E x J K Y) :
    x.natAbs ≤ A.natAbs ∧ K.natAbs ≤ A.natAbs ∧
    J.natAbs ≤ (N*S).natAbs ∧ Y.natAbs ≤ (N*S).natAbs ∧
    D^2 ≤ (N.natAbs*A.natAbs)^2+(N*S).natAbs^2 ∧ E^2 ≤ (N*S).natAbs^2+A.natAbs^2 := by
  have ns : N*S≠0 := by intro e; exact (Int.mul_eq_zero.mp e).elim hn hs
  have aB := abs_factors ha h.allocations.1
  have sB := abs_factors ns h.allocations.2
  have xx : x≠0 := by intro e; apply ha; rw [← h.allocations.1,e,Int.zero_mul]
  have jj : J≠0 := by intro e; apply ns; rw [← h.allocations.2,e,Int.zero_mul]
  have nx : N*x≠0 := by intro e; exact (Int.mul_eq_zero.mp e).elim hn xx
  have bd := square_cut nx h.left_square
  have be := square_cut jj h.right_square
  rw [Int.natAbs_mul] at bd
  refine ⟨aB.1,aB.2,sB.1,sB.2, Nat.le_trans bd ?_, Nat.le_trans be ?_⟩
  · exact Nat.add_le_add (Nat.pow_le_pow_left (Nat.mul_le_mul_left _ aB.1) _) (Nat.pow_le_pow_left sB.2 _)
  · exact Nat.add_le_add (Nat.pow_le_pow_left sB.1 _) (Nat.pow_le_pow_left aB.2 _)

private theorem prime13_gate (J : Int) : (13 : Int) ∣ J ∨ Int.gcd 13 J=1 := by
  have h : Int.gcd 13 J ∣ 13 := Int.ofNat_dvd.mp (Int.gcd_dvd_left 13 J)
  have b := Nat.le_of_dvd (by decide : 0 < 13) h
  have check : ∀ j : Fin 14, j.val ∣ 13 → j.val=1 ∨ j.val=13 := by decide +kernel
  rcases check ⟨Int.gcd 13 J,Nat.lt_succ_of_le b⟩ h with one|full
  · exact Or.inr one
  · have g := Int.gcd_dvd_right 13 J
    change Int.gcd 13 J=13 at full
    rw [full] at g
    exact Or.inl g

/-- For the original 13-stock guard, there are two precise allocation cases.
The exceptional case spends the only 13 of A in the minus first factor. -/
theorem d13_sectors {A S : Int} {D E : Nat} {x J K Y : Int}
    (uS : Int.gcd 13 S=1) (a169 : ¬ (169 : Int) ∣ A)
    (h : Slots 13 A S D E x J K Y) :
    (∃ j : Int, J=13*j ∧ j*Y=S ∧ Int.gcd 13 j=1 ∧ Int.gcd 13 Y=1) ∨
    (∃ y w : Int, Y=13*y ∧ x=13*w ∧ J*y=S ∧
      Int.gcd 13 J=1 ∧ Int.gcd 13 y=1 ∧ ¬ (13 : Int) ∣ K ∧ ¬ (13 : Int) ∣ w) := by
  rcases prime13_gate J with ⟨j,hj⟩ | unit
  · have sy : j*Y=S := by
      apply Int.eq_of_mul_eq_mul_left (by decide : (13 : Int)≠0)
      have eq := h.allocations.2
      rw [hj] at eq
      grind only
    exact Or.inl ⟨j,hj,sy,gcd_factor uS ⟨Y,sy.symm⟩,gcd_factor uS ⟨j,by grind only⟩⟩
  · have hY : (13 : Int) ∣ Y := drop_unit unit ⟨S,h.allocations.2⟩
    have hX : (13 : Int) ∣ x := drop_unit unit (by simpa only [Int.mul_comm] using h.cross_norm)
    obtain ⟨y,hy⟩ := hY
    obtain ⟨w,hw⟩ := hX
    have sy : J*y=S := by
      apply Int.eq_of_mul_eq_mul_left (by decide : (13 : Int)≠0)
      have eq := h.allocations.2
      rw [hy] at eq
      grind only
    have ax := h.allocations.1
    rw [hw] at ax
    refine Or.inr ⟨y,w,hy,hw,sy,unit,gcd_factor uS ⟨J,by grind only⟩,?_,?_⟩
    · rintro ⟨k,hk⟩
      exact a169 ⟨w*k,by grind only⟩
    · rintro ⟨z,hz⟩
      exact a169 ⟨z*K,by grind only⟩

end GaussianFixed

#print axioms GaussianFixed.fixed_iff
#print axioms GaussianFixed.exact_denominators
#print axioms GaussianFixed.plus_denominator
#print axioms GaussianFixed.finite_bounds
#print axioms GaussianFixed.d13_sectors
