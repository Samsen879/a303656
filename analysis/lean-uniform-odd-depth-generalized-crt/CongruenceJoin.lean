import Std

namespace CongruenceJoin

private def gcdCoeffsFuel : Nat → Nat → Nat → Int × Int
  | 0,_,_ => (0,1)
  | fuel+1,m,n =>
    if m=0 then (0,1) else
      let c := gcdCoeffsFuel fuel (n%m) m
      (c.2-((n/m:Nat):Int)*c.1,c.1)

/-- Extended Euclidean coefficients, using the decreasing first modulus
    as a fuel bound. The algorithm stops when that modulus is zero. -/
def gcdCoeffs (m n : Nat) : Int × Int := gcdCoeffsFuel (m+1) m n

private theorem gcdCoeffsFuel_spec (fuel m n : Nat) (hbound : m<fuel) :
    (Nat.gcd m n:Int)=(m:Int)*(gcdCoeffsFuel fuel m n).1+
      (n:Int)*(gcdCoeffsFuel fuel m n).2 := by
  induction fuel generalizing m n with
  | zero => omega
  | succ fuel ih =>
    by_cases h : m=0
    · subst m
      simp [gcdCoeffsFuel]
    have hm : 0<m := by omega
    have hmod := Nat.mod_lt n hm
    have hs := ih (n%m) m (by omega)
    have hr : ((n%m:Nat):Int)=(n:Int)-(m:Int)*((n/m:Nat):Int) := by
      have hx : (↑(n%m):Int)+(↑m:Int)*(↑(n/m):Int)=n := by
        exact_mod_cast Nat.mod_add_div n m
      omega
    rw [gcdCoeffsFuel,if_neg h,Nat.gcd_rec]
    calc
      _ = ((n%m:Nat):Int)*(gcdCoeffsFuel fuel (n%m) m).1+
          (m:Int)*(gcdCoeffsFuel fuel (n%m) m).2 := hs
      _ = _ := by rw [hr]; grind

theorem gcdCoeffs_spec (m n : Nat) :
    (Nat.gcd m n:Int)=(m:Int)*(gcdCoeffs m n).1+(n:Int)*(gcdCoeffs m n).2 :=
  gcdCoeffsFuel_spec (m+1) m n (Nat.lt_succ_self m)

def Congruent (m : Nat) (x a : Int) : Prop := x%(m:Int)=a%(m:Int)

theorem congruent_iff_dvd (m : Nat) (x a : Int) :
    Congruent m x a ↔ (m:Int)∣x-a :=
  Int.emod_eq_emod_iff_emod_sub_eq_zero.trans
    ⟨Int.dvd_of_emod_eq_zero,Int.emod_eq_zero_of_dvd⟩

abbrev Compatible (m n : Nat) (a b : Int) : Prop := (Nat.gcd m n:Int)∣b-a

/-- A signed representative of the joined congruences when compatible. -/
def joinSeed (m n : Nat) (a b : Int) : Int :=
  a+(m:Int)*((gcdCoeffs m n).1*((b-a)/(Nat.gcd m n:Int)))

theorem joinSeed_spec {m n : Nat} {a b : Int} (h : Compatible m n a b) :
    Congruent m (joinSeed m n a b) a ∧ Congruent n (joinSeed m n a b) b := by
  let u := (gcdCoeffs m n).1
  let v := (gcdCoeffs m n).2
  let k := (b-a)/(Nat.gcd m n:Int)
  have hscale : (Nat.gcd m n:Int)*k=b-a := Int.mul_ediv_cancel_of_dvd h
  have hsum : b-a=(m:Int)*(u*k)+(n:Int)*(v*k) := by
    calc
      b-a = (Nat.gcd m n:Int)*k := hscale.symm
      _ = _ := by
        change (Nat.gcd m n:Int)*k=(m:Int)*(u*k)+(n:Int)*(v*k)
        rw [gcdCoeffs_spec m n]
        change ((m:Int)*u+(n:Int)*v)*k=(m:Int)*(u*k)+(n:Int)*(v*k)
        grind
  constructor
  · apply (congruent_iff_dvd _ _ _).mpr
    refine ⟨u*k,?_⟩
    change a+(m:Int)*(u*k)-a=(m:Int)*(u*k)
    omega
  · apply (congruent_iff_dvd _ _ _).mpr
    refine ⟨-(v*k),?_⟩
    change a+(m:Int)*(u*k)-b=(n:Int)*(-(v*k))
    rw [Int.mul_neg]
    omega

/-- Generalized CRT for two classes with arbitrary shared factors. -/
theorem has_common_iff (m n : Nat) (a b : Int) :
    (∃ x : Int, Congruent m x a ∧ Congruent n x b) ↔ Compatible m n a b := by
  constructor
  · rintro ⟨x,hx,hy⟩
    have hm : (Nat.gcd m n:Int)∣(m:Int) :=
      Int.natCast_dvd_natCast.mpr (Nat.gcd_dvd_left m n)
    have hn : (Nat.gcd m n:Int)∣(n:Int) :=
      Int.natCast_dvd_natCast.mpr (Nat.gcd_dvd_right m n)
    have hd := Int.dvd_sub (Int.dvd_trans hm ((congruent_iff_dvd _ _ _).mp hx))
      (Int.dvd_trans hn ((congruent_iff_dvd _ _ _).mp hy))
    simpa only [Compatible,show x-a-(x-b)=b-a by omega] using hd
  · intro h
    exact ⟨joinSeed m n a b,joinSeed_spec h⟩

/-- Exact merge at an lcm modulus, suitable for another CRT join. -/
theorem merge_exact {m n : Nat} {a b seed : Int}
    (hs : Congruent m seed a ∧ Congruent n seed b) (x : Int) :
    (Congruent m x a ∧ Congruent n x b) ↔ Congruent (Nat.lcm m n) x seed := by
  calc
    _ ↔ Congruent m x seed ∧ Congruent n x seed :=
      and_congr (⟨fun h => h.trans hs.1.symm,fun h => h.trans hs.1⟩)
        (⟨fun h => h.trans hs.2.symm,fun h => h.trans hs.2⟩)
    _ ↔ _ := by
      simp only [congruent_iff_dvd,Int.ofNat_dvd_left,Nat.lcm_dvd_iff]

structure ResidueClass where
  modulus : Nat
  seed : Int
  deriving DecidableEq, Repr

def ResidueClass.Holds (c : ResidueClass) (x : Int) : Prop :=
  Congruent c.modulus x c.seed

def combine (a b : ResidueClass) : Option ResidueClass :=
  if (b.seed-a.seed)%(Nat.gcd a.modulus b.modulus:Int)=0 then
    some ⟨Nat.lcm a.modulus b.modulus,joinSeed a.modulus b.modulus a.seed b.seed⟩
  else none

def solutionSet (output : Option ResidueClass) (x : Int) : Prop :=
  match output with
  | none => False
  | some c => c.Holds x

theorem combine_correct (a b : ResidueClass) (x : Int) :
    solutionSet (combine a b) x ↔ a.Holds x ∧ b.Holds x := by
  by_cases hc : Compatible a.modulus b.modulus a.seed b.seed
  · rw [combine,if_pos (Int.emod_eq_zero_of_dvd hc)]
    exact (merge_exact (joinSeed_spec hc) x).symm
  · have hn : (b.seed-a.seed)%(Nat.gcd a.modulus b.modulus:Int)≠0 :=
      fun h => hc (Int.dvd_of_emod_eq_zero h)
    rw [combine,if_neg hn]
    exact ⟨False.elim,fun h => hc ((has_common_iff _ _ _ _).mp ⟨x,h⟩)⟩

/-- An exact finite join, preserving the entire solution class at each step. -/
def solve : List ResidueClass → Option ResidueClass
  | [] => some ⟨1,0⟩
  | c::cs => (solve cs).bind (combine c)

theorem solve_correct (cs : List ResidueClass) (x : Int) :
    solutionSet (solve cs) x ↔ ∀ c∈cs, c.Holds x := by
  induction cs with
  | nil => simp [solve,solutionSet,ResidueClass.Holds,Congruent]
  | cons c cs ih =>
    rw [solve]
    cases h : solve cs with
    | none =>
      rw [h] at ih
      simp only [Option.bind_none,solutionSet,List.forall_mem_cons]
      exact ⟨False.elim,fun ht => ih.mpr ht.2⟩
    | some t =>
      rw [h] at ih
      simp only [Option.bind_some,combine_correct,List.forall_mem_cons]
      exact and_congr Iff.rfl ih

theorem solve_seed {cs : List ResidueClass} {c : ResidueClass} (h : solve cs=some c) :
    ∀ a∈cs, a.Holds c.seed := by
  apply (solve_correct cs c.seed).mp
  rw [h]
  rfl

theorem solve_modulus {cs : List ResidueClass} {c : ResidueClass} (h : solve cs=some c) :
    c.modulus=(cs.map ResidueClass.modulus).foldr Nat.lcm 1 := by
  induction cs generalizing c with
  | nil =>
    have he := Option.some.inj h
    subst c
    rfl
  | cons a as ih =>
    rw [solve] at h
    cases ha : solve as with
    | none =>
      rw [ha] at h
      cases h
    | some b =>
      have hb := ih ha
      rw [ha,Option.bind_some,combine] at h
      split at h
      · have he := Option.some.inj h
        subst c
        simp only [List.map_cons,List.foldr_cons,hb]
      · cases h

theorem solve_none_iff (cs : List ResidueClass) :
    solve cs=none ↔ ¬ ∃ x : Int, ∀ a∈cs, a.Holds x := by
  constructor
  · intro h
    rintro ⟨x,hx⟩
    have hf := (solve_correct cs x).mpr hx
    rwa [h] at hf
  · intro h
    cases hs : solve cs with
    | none => rfl
    | some c => exact False.elim (h ⟨c.seed,solve_seed hs⟩)

end CongruenceJoin

#print axioms CongruenceJoin.gcdCoeffs_spec
#print axioms CongruenceJoin.joinSeed_spec
#print axioms CongruenceJoin.has_common_iff
#print axioms CongruenceJoin.merge_exact

#print axioms CongruenceJoin.combine_correct
#print axioms CongruenceJoin.solve_correct
#print axioms CongruenceJoin.solve_none_iff
#print axioms CongruenceJoin.solve_modulus
