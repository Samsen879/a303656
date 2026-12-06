import ClockTower
import OddValuation

open MovingOffset.ClockLift

namespace MovingOffset.FiniteClocks

private theorem bezout (a b : Nat) :
    ∃ x y : Int, (Nat.gcd a b : Int)=(a : Int)*x+(b : Int)*y := by
  by_cases ha : a=0
  · exact ⟨0,1,by simp [ha]⟩
  · obtain ⟨x,y,h⟩ := bezout (b%a) a
    have hm : ((b%a : Nat) : Int)=(b : Int)-(a : Int)*((b/a : Nat) : Int) := by
      have hh := congrArg (fun n : Nat => (n : Int)) (Nat.mod_add_div b a)
      simp only [Int.natCast_add,Int.natCast_mul] at hh
      omega
    refine ⟨y-((b/a : Nat) : Int)*x,x,?_⟩
    rw [Nat.gcd_rec,h,hm]
    grind only
termination_by a
decreasing_by exact Nat.mod_lt _ (by omega)

/-- Extend a fixed progression by any residue at a coprime modulus. -/
theorem crtAlong (a M b m : Nat) (hm : 0<m) (hc : Nat.Coprime M m) :
    ∃ k : Nat, k<m ∧ (a+M*k)%m=b%m := by
  obtain ⟨x,y,h⟩ := bezout M m
  have hg : Nat.gcd M m=1 := hc
  rw [hg] at h
  let z : Int := (x*((b : Int)-(a : Int)))%(m : Int)
  let k := z.toNat
  have h0 : 0≤z := Int.emod_nonneg _ (by omega)
  have h1 : z < (m : Int) := Int.emod_lt_of_pos _ (by omega)
  have hk : (k : Int)=z := Int.toNat_of_nonneg h0
  have hz : Congruent (m : Int) (k : Int) (x*((b : Int)-(a : Int))) := by
    rw [hk]
    exact Congruent.reverse (show Congruent (m : Int) _ z from Int.dvd_self_sub_emod)
  have h₁ := (Congruent.refl (m : Int) (a : Int)).add ((Congruent.refl _ (M : Int)).mul hz)
  have h₂ : Congruent (m : Int) ((a : Int)+(M : Int)*(x*((b : Int)-(a : Int)))) (b : Int) := by
    exact ⟨-y*((b : Int)-(a : Int)),by grind only⟩
  have hF := congruent_iff_remainder.mp (h₁.trans h₂)
  refine ⟨k,by omega,?_⟩
  exact_mod_cast hF

structure Refines (a M A T : Nat) : Prop where
  positive : 0<T
  anchor : ∃ s : Nat, A=a+M*s
  stride : M∣T

theorem Refines.onProgression {a M A T : Nat} (h : Refines a M A T) (x : Nat) :
    ∃ y : Nat, A+T*x=a+M*y := by
  obtain ⟨s,hs⟩ := h.anchor
  obtain ⟨k,hk⟩ := h.stride
  refine ⟨s+k*x,?_⟩
  rw [hs,hk,Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]

theorem Refines.trans {a M b N c P : Nat} (h : Refines a M b N) (h' : Refines b N c P) :
    Refines a M c P := by
  obtain ⟨t,ht⟩ := h'.anchor
  rw [ht]
  exact ⟨h'.positive,h.onProgression t,Nat.dvd_trans h.stride h'.stride⟩

theorem moduloAlong (a M m t : Nat) (hd : m∣M) : (a+M*t)%m=a%m := by
  obtain ⟨d,hd⟩ := hd
  rw [hd,Nat.mul_assoc,Nat.add_mul_mod_self_left]

theorem refineResidue (a M b m : Nat) (hM : 0<M) (hm : 0<m)
    (hc : Nat.Coprime M m) :
    ∃ A, Refines a M A (M*m) ∧ ∀ t, (A+(M*m)*t)%m=b%m := by
  obtain ⟨k,_,hk⟩ := crtAlong a M b m hm hc
  refine ⟨a+M*k,⟨Nat.mul_pos hM hm,⟨k,rfl⟩,Nat.dvd_mul_right _ _⟩,?_⟩
  intro t
  rw [moduloAlong _ _ _ _ (Nat.dvd_mul_left _ _)]
  exact hk

theorem primeCoprime {p N : Nat} (hp : PrimeByDivisors p) (h : ¬p∣N) :
    Nat.Coprime p N := by
  change Nat.gcd p N=1
  rcases hp _ (Nat.gcd_dvd_left p N) with h1 | h2
  · exact h1
  · exact False.elim (h (h2 ▸ Nat.gcd_dvd_right p N))

/-- An odd r-or-larger prime cannot be a divisor of a clock period
which divides r-1 or r+1. Parity handles the endpoint r+1. -/
theorem noLargeOddFactor (r s period : Nat) (hr : 1<r) (hro : r%2=1)
    (hs : r≤s) (hso : s%2=1)
    (hperiod : period∣r-1 ∨ period∣r+1) : ¬s∣period := by
  intro h
  rcases hperiod with hminus | hplus
  · have he := Nat.le_of_dvd (by omega : 0<r-1) (Nat.dvd_trans h hminus)
    omega
  · obtain ⟨k,hk⟩ := Nat.dvd_trans h hplus
    have hk0 : k≠0 := by intro he; rw [he,Nat.mul_zero] at hk; omega
    by_cases hk1 : k=1
    · rw [hk1,Nat.mul_one] at hk
      omega
    · have hm := Nat.mul_le_mul_left s (by omega : 2≤k)
      rw [← hk] at hm
      omega

/-- A local ordinary clock supplies one good p²-constraint for each
base label. The pass predicate can express valuation zero or exactly two. -/
structure OrdinaryClock where
  p : Nat
  period : Nat
  pass : Nat → Prop
  prime : PrimeByDivisors p
  gt : 1<p
  odd : p%2=1
  periodPositive : 0<period
  periodShape : period∣p-1 ∨ period∣p+1
  row : ∀ a : Nat, ∃ b : Nat, b<p^2 ∧
    ∀ t : Nat, t%period=a%period → t%p^2=b → pass t

private theorem oneClock (g : OrdinaryClock) (a M : Nat) (hM : 0<M)
    (hc : Nat.Coprime g.p M) :
    ∃ A, Refines a M A ((M*g.period)*g.p^2) ∧
      ∀ t, g.pass (A+((M*g.period)*g.p^2)*t) := by
  let W := M*g.period
  have hW : 0<W := Nat.mul_pos hM g.periodPositive
  have ho : Nat.Coprime g.p g.period :=
    primeCoprime g.prime (noLargeOddFactor g.p g.p g.period g.gt g.odd (Nat.le_refl _) g.odd g.periodShape)
  have hcp : Nat.Coprime W g.p := (hc.mul_right ho).symm
  have hp2 : Nat.Coprime W (g.p^2) := by
    rw [Nat.pow_succ,Nat.pow_one]
    exact hcp.mul_right hcp
  obtain ⟨b,hb,hrow⟩ := g.row a
  obtain ⟨A,hA,hB⟩ := refineResidue a W b (g.p^2) hW (Nat.pow_pos (Nat.lt_trans (by decide : 0<1) g.gt)) hp2
  have h0 : Refines a M a W :=
    ⟨hW,⟨0,by simp⟩,Nat.dvd_mul_right _ _⟩
  refine ⟨A,h0.trans hA,?_⟩
  intro t
  have hbase : (A+(W*g.p^2)*t)%g.period=a%g.period := by
    obtain ⟨u,hu⟩ := hA.onProgression t
    rw [hu,moduloAlong _ _ _ _ (show g.period∣W from Nat.dvd_mul_left _ _)]
  exact hrow _ hbase (by rw [hB,Nat.mod_eq_of_lt hb])

/-- The increasing-prime dependency principle, with a concrete surviving
arithmetic progression through any initially fixed coprime row. -/
theorem increasingSurvival (clocks : List OrdinaryClock)
    (sorted : clocks.Pairwise (fun g h => g.p<h.p))
    (a M : Nat) (hM : 0<M) (free : ∀ g∈clocks, Nat.Coprime g.p M) :
    ∃ A T, Refines a M A T ∧ ∀ t : Nat, ∀ g∈clocks, g.pass (A+T*t) := by
  induction clocks generalizing a M with
  | nil => exact ⟨a,M,⟨hM,⟨0,by simp⟩,Nat.dvd_refl _⟩,by simp⟩
  | cons g tail ih =>
    obtain ⟨before,rest⟩ := List.pairwise_cons.mp sorted
    obtain ⟨b,hb,good⟩ := oneClock g a M hM (free g (by simp))
    let N := (M*g.period)*g.p^2
    have hfree : ∀ h∈tail, Nat.Coprime h.p N := by
      intro h hh
      have hlt : g.p<h.p := before h hh
      have hbase := free h (List.mem_cons_of_mem _ hh)
      have hperiod := primeCoprime h.prime
        (noLargeOddFactor g.p h.p g.period g.gt g.odd (Nat.le_of_lt hlt) h.odd g.periodShape)
      have hnew : Nat.Coprime h.p g.p := by
        apply primeCoprime h.prime
        intro hd
        have hbound := Nat.le_of_dvd (Nat.lt_trans (by decide : 0<1) g.gt) hd
        omega
      change Nat.Coprime h.p ((M*g.period)*g.p^2)
      rw [Nat.pow_succ,Nat.pow_one]
      exact (hbase.mul_right hperiod).mul_right (hnew.mul_right hnew)
    obtain ⟨A,T,hA,hTail⟩ := ih rest b N hb.positive hfree
    refine ⟨A,T,hb.trans hA,?_⟩
    intro t x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · obtain ⟨u,hu⟩ := hA.onProgression t
      rw [hu]
      exact good u
    · exact hTail t x hx

def factorProduct (l : List Nat) : Nat := l.foldr (· * ·) 1

theorem primeDividesList {p : Nat} (hp : PrimeByDivisors p) (hpos : 1<p)
    (factors : List Nat) (primeFactors : ∀ r∈factors, PrimeByDivisors r)
    (hdiv : p∣factorProduct factors) : p∈factors := by
  induction factors with
  | nil =>
    change p∣1 at hdiv
    have hh := Nat.le_of_dvd (by decide : 0<1) hdiv
    omega
  | cons r rs ih =>
    change p∣r*factorProduct rs at hdiv
    by_cases hr : p∣r
    · rcases primeFactors r (by simp) p hr with h|h
      · omega
      · exact List.mem_cons.mpr (Or.inl h)
    · have hh := (primeCoprime hp hr).dvd_of_dvd_mul_left hdiv
      exact List.mem_cons_of_mem _ (ih (fun n hn => primeFactors n (List.mem_cons_of_mem _ hn)) hh)

end MovingOffset.FiniteClocks
