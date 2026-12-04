import InertNonresidue
import InertSquareDescent
import FreshWitness3557

namespace OddInertNorm

open InertPrime3557 InertNonresidue

private theorem bezout (a b : Nat) :
    ∃ u v : Int, (Nat.gcd a b:Int)=(a:Int)*u+(b:Int)*v := by
  induction a using Nat.strongRecOn generalizing b with
  | ind a ih =>
    by_cases hz : a=0
    · subst a
      exact ⟨0,1,by simp⟩
    have ha : 0<a := by omega
    obtain ⟨u,v,h⟩ := ih (b%a) (Nat.mod_lt b ha) a
    have hr : ((b%a:Nat):Int)=(b:Int)-(a:Int)*((b/a:Nat):Int) := by
      have hx : (↑(b%a):Int)+(↑a:Int)*(↑(b/a):Int)=b := by
        exact_mod_cast Nat.mod_add_div b a
      omega
    refine ⟨v-((b/a:Nat):Int)*u,u,?_⟩
    rw [Nat.gcd_rec,h,hr]
    grind

private theorem gcd_one {p a : Nat} (hp : IsPrime p) (ha : ¬p∣a) :
    Nat.gcd p a=1 :=
  FreshWitness3557.gcd_one_of_prime_nondvd hp (fun h => ha (Int.natCast_dvd_natCast.mp h))

private theorem prime_product {p a b : Nat} (hp : IsPrime p) (hd : p∣a*b) :
    p∣a ∨ p∣b := by
  by_cases ha : p∣a
  · exact Or.inl ha
  · have h := (Nat.dvd_gcd_mul_iff_dvd_mul (k:=p) (n:=a) (m:=b)).mpr hd
    simpa [gcd_one hp ha] using (Or.inr h : p∣a ∨ p∣Nat.gcd p a*b)

private theorem root_of_nonzero_partner {p x y : Nat} (hp : IsPrime p)
    (hy : ¬p∣y) (h : p∣x^2+y^2) :
    ∃ a : Int, (a*a)%(p:Int)=(-1)%(p:Int) := by
  obtain ⟨v,u,hb⟩ := bezout p y
  rw [gcd_one hp hy] at hb
  let X : Int := x
  let Y : Int := y
  let P : Int := p
  have hb' : (1:Int)=P*v+Y*u := hb
  obtain ⟨z,hz⟩ := h
  have he : X*X+Y*Y=P*(z:Int) := by
    change (x:Int)*(x:Int)+(y:Int)*(y:Int)=(p:Int)*(z:Int)
    have hz' : x*x+y*y=p*z := by simpa only [Nat.pow_succ,Nat.pow_zero,Nat.one_mul] using hz
    exact_mod_cast hz'
  have hd : P ∣ (X*u)*(X*u)+1 := by
    refine ⟨(z:Int)*(u*u)+v*(P*v+2*Y*u),?_⟩
    calc
      (X*u)*(X*u)+1 = (X*u)*(X*u)+(P*v+Y*u)*(P*v+Y*u) := by rw [← hb',Int.one_mul]
      _ = (X*X+Y*Y)*(u*u)+P*(v*(P*v+2*Y*u)) := by grind
      _ = P*((z:Int)*(u*u)+v*(P*v+2*Y*u)) := by rw [he,Int.mul_assoc,← Int.mul_add]
  refine ⟨X*u,Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr ?_⟩
  have hh := Int.emod_eq_zero_of_dvd hd
  simpa only [Int.sub_neg,Int.one_mul] using hh

/-- Every prime 3 mod 4 is anisotropic for the two-square norm. -/
theorem anisotropic {p : Nat} (hp : IsPrime p) (hp4 : p%4=3) :
    InertSquareDescent.Anisotropic p := by
  intro x y h
  have hy : p∣y := by
    by_cases hh : p∣y
    · exact hh
    · obtain ⟨a,ha⟩ := root_of_nonzero_partner hp hh h
      exact False.elim (no_root_neg_one hp4 a ha)
  have hy2 : p∣y^2 := by
    simpa only [Nat.pow_succ,Nat.pow_zero,Nat.one_mul] using
      (Nat.dvd_trans hy (show y∣y*y from ⟨y,rfl⟩))
  have hx2 : p∣x^2 := by
    have ht := Nat.dvd_sub h hy2
    simpa using ht
  have hmul : p∣x*x := by
    simpa only [Nat.pow_succ,Nat.pow_zero,Nat.one_mul] using hx2
  exact ⟨(prime_product hp hmul).elim id id,hy⟩

theorem zero_has_no_exact_depth (p e : Nat) : ¬ ExactPow p e 0 :=
  fun h => h.2 (Nat.dvd_zero _)

/-- The signed target is handled separately below. This theorem directly
    reuses the checked square-factor descent on natural numbers. -/
theorem odd_depth_nat {n p e : Nat} (hp : IsPrime p) (hp4 : p%4=3)
    (ho : e%2=1) (he : ExactPow p e n) : ¬ ∃ x y : Nat, n=x^2+y^2 := by
  obtain ⟨c,hc⟩ := he.1
  have hpc : ¬ p∣c := by
    intro h
    apply he.2
    rw [hc,Nat.pow_succ]
    exact Nat.mul_dvd_mul_left _ h
  let u := p^(e/2)
  have hu : 0<u := Nat.pow_pos (by have := hp.1; omega)
  have hsplit : e=1+(e/2)*2 := by omega
  have hpw : p^e=p*u^2 := by
    calc
      p^e = p^(1+(e/2)*2) := congrArg (fun v : Nat => p^v) hsplit
      _ = p*u^2 := by rw [Nat.pow_add,Nat.pow_one,Nat.pow_mul]
  have hn : n=p*c*u^2 := by
    rw [hc,hpw]
    ac_rfl
  rw [hn]
  exact InertSquareDescent.no_square_sum_of_prime_product hp.1 (anisotropic hp hp4)
    (fun a b h => prime_product hp h) hpc u hu

def TwoSquares (n : Int) : Prop := ∃ x y : Int, n=x*x+y*y

/-- For a nonnegative target, integer and natural square representations
    agree after taking absolute values. This statement includes zero. -/
theorem two_squares_iff_natAbs {n : Int} (hn : 0≤n) :
    TwoSquares n ↔ ∃ x y : Nat, n.natAbs=x^2+y^2 := by
  constructor
  · rintro ⟨x,y,h⟩
    refine ⟨x.natAbs,y.natAbs,?_⟩
    have hc : (n.natAbs:Int)=((x.natAbs^2+y.natAbs^2:Nat):Int) := by
      rw [Int.natAbs_of_nonneg hn,h,Int.natCast_add]
      simp only [Nat.pow_succ,Nat.pow_zero,Nat.one_mul,Int.natAbs_mul_self]
    exact_mod_cast hc
  · rintro ⟨x,y,h⟩
    refine ⟨(x:Int),(y:Int),?_⟩
    have hc : (n.natAbs:Int)=((x^2+y^2:Nat):Int) := congrArg Int.ofNat h
    rw [Int.natAbs_of_nonneg hn,Int.natCast_add,Int.natCast_pow,Int.natCast_pow] at hc
    simpa only [Int.pow_succ,Int.pow_zero,Int.one_mul] using hc

/-- The nonnegative integer obstruction with exact multiplicity on natAbs. -/
theorem odd_depth_natAbs {n : Int} {p e : Nat} (hn : 0≤n)
    (hp : IsPrime p) (hp4 : p%4=3) (ho : e%2=1) (he : ExactPow p e n.natAbs) :
    ¬ TwoSquares n :=
  fun h => odd_depth_nat hp hp4 ho he ((two_squares_iff_natAbs hn).mp h)

/-- Ordinary integer divisibility and natural multiplicity on natAbs agree. -/
theorem depth_iff_natAbs (n : Int) (p e : Nat) :
    FreshnessLock3557.Depth (p:Int) e n ↔ ExactPow p e n.natAbs := by
  have hd (k : Nat) : (p:Int)^k ∣ n ↔ p^k∣n.natAbs := by
    rw [← Int.natCast_pow,Int.ofNat_dvd_left]
  exact and_congr (hd e) (not_congr (hd (e+1)))

theorem odd_integer_depth {n : Int} {p e : Nat} (hn : 0≤n)
    (hp : IsPrime p) (hp4 : p%4=3) (ho : e%2=1)
    (he : FreshnessLock3557.Depth (p:Int) e n) : ¬ TwoSquares n :=
  odd_depth_natAbs hn hp hp4 ho ((depth_iff_natAbs n p e).mp he)

theorem zero_boundary (p e : Nat) :
    TwoSquares 0 ∧ ¬ ExactPow p e (Int.natAbs 0) ∧
      ¬ FreshnessLock3557.Depth (p:Int) e 0 :=
  ⟨⟨0,0,by decide⟩,zero_has_no_exact_depth p e,
    fun h => zero_has_no_exact_depth p e ((depth_iff_natAbs 0 p e).mp h)⟩

end OddInertNorm

#print axioms OddInertNorm.anisotropic
#print axioms OddInertNorm.odd_depth_nat
#print axioms OddInertNorm.two_squares_iff_natAbs
#print axioms OddInertNorm.odd_depth_natAbs
#print axioms OddInertNorm.depth_iff_natAbs
#print axioms OddInertNorm.odd_integer_depth
#print axioms OddInertNorm.zero_boundary
