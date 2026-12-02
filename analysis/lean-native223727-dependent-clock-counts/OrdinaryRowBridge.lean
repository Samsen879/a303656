import FiniteClockCRT

open MovingOffset.ClockLift

namespace MovingOffset.FiniteClocks

theorem addMulResidueCancel {a M m x y : Nat} (hc : Nat.Coprime M m)
    (he : (a+M*x)%m=(a+M*y)%m) : x%m=y%m := by
  have he' : ((a : Int)+(M : Int)*x)%(m : Int)=((a : Int)+(M : Int)*y)%(m : Int) := by
    exact_mod_cast he
  have hd := congruent_iff_remainder.mpr he'
  have hmul : (m : Int)∣(M : Int)*((x : Int)-(y : Int)) := by
    rw [show (M : Int)*((x : Int)-(y : Int)) =
      ((a : Int)+(M : Int)*x)-((a : Int)+(M : Int)*y) by grind only]
    exact hd
  have hg : Int.gcd (m : Int) (M : Int)=1 := hc.symm
  have hdiv := Int.dvd_gcd_mul_iff_dvd_mul.mpr hmul
  have hr : Congruent (m : Int) (x : Int) (y : Int) := by
    simpa only [hg,Int.natCast_one,Int.one_mul] using hdiv
  exact_mod_cast congruent_iff_remainder.mp hr

theorem chooseSecondDigit {F : Nat → Int} {p a b : Nat} (hp : 1<p)
    (first : RootClass F p 1 1 a) (second : RootClass F p 1 2 b) :
    ∃ k : Nat, k<p^2 ∧ ∀ t : Nat, t%p^2=k → ExactPower p 2 (F t) := by
  have ha : a<p := by simpa only [Nat.pow_one] using first.canonical
  let k := if a=b then a+p else a
  have hp2 : a+p<p^2 := by
    rw [Nat.pow_succ,Nat.pow_one]
    have hh := Nat.mul_le_mul_left p (by omega : 2≤p)
    rw [Nat.mul_two] at hh
    omega
  have hk : k<p^2 := by
    unfold k
    split <;> omega
  have hkmod : k%p=a := by
    unfold k
    split
    · rw [show a+p=a+p*1 by simp,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt ha]
    · exact Nat.mod_eq_of_lt ha
  have hne : k≠b := by
    unfold k
    split <;> omega
  refine ⟨k,hk,?_⟩
  intro t ht
  have hh := congrArg (fun n : Nat => n%p) ht
  change t%p^2%p=k%p at hh
  rw [Nat.pow_succ,Nat.pow_one,Nat.mod_mul_right_mod,hkmod] at hh
  exact first.exactAtWrongDigit second t (by simpa only [Nat.pow_one] using hh)
    (fun h => hne (ht.symm.trans h))

/-- A base row is either a unit throughout, or a simple ordinary lift
with its first two finite Taylor rows and invertible slope. -/
def BaseRow (p : Nat) (F : Nat → Int) : Prop :=
  (∀ t, ExactPower p 0 (F t)) ∨
    ∃ c inv : Int, Congruent (p : Int) (c*inv) 1 ∧
      (p : Int)^1 ∣ F 0 ∧ TaylorThrough F p 1 2 c

theorem baseRowSurvivor (p : Nat) (F : Nat → Int) (hp : 1<p) (cert : BaseRow p F) :
    ∃ k : Nat, k<p^2 ∧ ∀ t : Nat, t%p^2=k →
      ExactPower p 0 (F t) ∨ ExactPower p 2 (F t) := by
  rcases cert with h | ⟨c,inv,hu,h0,ht⟩
  · exact ⟨0,Nat.pow_pos (by omega),fun t _ => Or.inl (h t)⟩
  · have chars := rootClassThroughFromOrigin F p 1 2 c inv hp (by decide) hu h0 ht
    obtain ⟨a,ha⟩ := chars 1 (by decide)
    obtain ⟨b,hb⟩ := chars 2 (by decide)
    obtain ⟨k,hk,hgood⟩ := chooseSecondDigit hp ha hb
    exact ⟨k,hk,fun t h => Or.inr (hgood t h)⟩

theorem ordinaryRowFromClocks (p period : Nat) (F : Nat → Int) (hp : 1<p)
    (hperiod : 0<period) (hc : Nat.Coprime period (p^2))
    (rows : ∀ a<period, BaseRow p (fun k => F (a+period*k))) :
    ∀ a : Nat, ∃ b : Nat, b<p^2 ∧
      ∀ t : Nat, t%period=a%period → t%p^2=b →
        ExactPower p 0 (F t) ∨ ExactPower p 2 (F t) := by
  intro a
  let i := a%period
  obtain ⟨k,hk,hgood⟩ := baseRowSurvivor p (fun z => F (i+period*z)) hp (rows i (Nat.mod_lt _ hperiod))
  let b := (i+period*k)%p^2
  refine ⟨b,Nat.mod_lt _ (Nat.pow_pos (by omega)),?_⟩
  intro t ht ht2
  have he : t=i+period*(t/period) := by
    have h := Nat.mod_add_div t period
    rw [ht] at h
    exact h.symm
  have hh : (i+period*(t/period))%p^2=(i+period*k)%p^2 := by
    rw [← he]
    exact ht2
  have hp2 := addMulResidueCancel hc hh
  rw [Nat.mod_eq_of_lt hk] at hp2
  have hgood := hgood (t/period) hp2
  rwa [← he] at hgood

def clockFromTaylor (p period : Nat) (F : Nat → Int)
    (hp : PrimeByDivisors p) (hgt : 1<p) (hodd : p%2=1) (hperiod : 0<period)
    (hshape : period∣p-1 ∨ period∣p+1)
    (rows : ∀ a<period, BaseRow p (fun k => F (a+period*k))) : OrdinaryClock := by
  have hcop : Nat.Coprime period p :=
    (primeCoprime hp (noLargeOddFactor p p period hgt hodd (Nat.le_refl _) hodd hshape)).symm
  have hcop2 : Nat.Coprime period (p^2) := by rw [Nat.pow_succ,Nat.pow_one]; exact hcop.mul_right hcop
  exact ⟨p,period,fun t => ExactPower p 0 (F t) ∨ ExactPower p 2 (F t),
    hp,hgt,hodd,hperiod,hshape,ordinaryRowFromClocks p period F hgt hperiod hcop2 rows⟩

end MovingOffset.FiniteClocks
