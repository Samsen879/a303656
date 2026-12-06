import FullStateReturn3557
import ReflectionControls3557

namespace InertPrimeControls3557

open InertPrime3557 SplitReflection3557 FreshnessLock3557
open FreshWitness3557 ReflectionControls3557 FullStateReturn3557

private theorem prime_of_trial (p : Nat) (hp : 2≤p)
    (ht : ∀ d : Fin p, 2≤d.val → p%d.val≠0) : IsPrime p := by
  refine ⟨hp,?_⟩
  intro d hd
  have hpos : 0<p := by omega
  have hle := Nat.le_of_dvd hpos hd
  by_cases h1 : d=1
  · exact Or.inl h1
  by_cases h2 : d=p
  · exact Or.inr h2
  have hdpos : 0<d := by
    by_cases he : d=0
    · simp [he] at hd
      omega
    · omega
  have hmin : 2≤d := by omega
  exact False.elim (ht ⟨d,by omega⟩ hmin (Nat.mod_eq_zero_of_dvd hd))

private theorem prime3 : IsPrime 3 := prime_of_trial 3 (by decide) (by decide)
private theorem prime7 : IsPrime 7 := prime_of_trial 7 (by decide) (by decide)

theorem even_depth_rejected :
    (63:Nat)%4=3 ∧ IsPrime 3 ∧ (3:Nat)%4=3 ∧ ExactPow 3 2 63 ∧
    ¬ ExactPow 3 1 63 ∧ IsPrime 7 ∧ (7:Nat)%4=3 ∧ ExactPow 7 1 63 :=
  ⟨by decide,prime3,by decide,by decide,by decide,prime7,by decide,by decide⟩

theorem depth_three_control : IsPrime 3 ∧ ExactPow 3 3 27 ∧ ¬ ExactPow 3 1 27 :=
  ⟨prime3,by decide,by decide⟩

theorem missing_protection :
    (0:Int)<3 ∧ (4*1:Int)∣(3+1) ∧ ¬ Protects 1 3 [] ∧
    ¬ ∃ p n, IsPrime p ∧ n%2=1 ∧ Int.gcd (p:Int) 3=1 ∧ Depth (p:Int) n 3 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · intro hf
    exact (by decide : ¬ (3:Int)∣1) (hf 3 prime3 (Or.inl (by decide)))
  · rintro ⟨p,n,hp,hn,hg,hD⟩
    have hpd : (p:Int)∣3 := by
      cases n with
      | zero => omega
      | succ n =>
        exact Int.dvd_trans ⟨(p:Int)^n,by rw [Int.pow_succ,Int.mul_comm]⟩ hD.1
    have hp3 : p=3 := by
      rcases prime3.2 p (Int.natCast_dvd_natCast.mp hpd) with h | h
      · have := hp.1
        omega
      · exact h
    subst p
    exact (by decide : Int.gcd 3 3 ≠ 1) hg

private theorem protects_330 : Protects 330 2640 [2,3,5,11] := by
  intro p hp h
  rcases h with hd | hf
  · by_cases hd8 : (p:Int)∣8
    · have hle := Int.le_of_dvd (by decide : 0<(8:Int)) hd8
      have h8 : p ∣ 8 := Int.natCast_dvd_natCast.mp hd8
      have table : ∀ d : Fin 9, 2≤d.val → d.val∣8 → 2∣d.val := by decide
      have hd2 := table ⟨p,by omega⟩ hp.1 h8
      rcases hp.2 2 hd2 with hbad | htwo
      · omega
      · subst p
        decide
    · have hg := gcd_one_of_prime_nondvd hp hd8
      have hmul : (p:Int)∣8*330 := hd
      simpa [hg] using (Int.dvd_gcd_mul_iff_dvd_mul (k:=(p:Int)) (n:=8) (m:=330)).mpr hmul
  · simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
    rcases hf with h | h | h | h <;> subst p <;> decide

/-- The original shift-52 reflection at j=659 feeds the new existential
    theorem directly. The coprimality source is the actual F=330. -/
theorem reflected52_exists :
    ∃ p n, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉([2,3,5,11]:List Nat) ∧
      Int.gcd (p:Int) 2640=1 ∧
      Depth (p:Int) n (left 5 6 (orbit 659)/11) ∧
      Depth (p:Int) n (height (orbit 659)-52) := by
  have hf : Protects 330 (2*5*6*4*right 5 6 (orbit 0)) [2,3,5,11] := by
    rw [reflected52_control.1]
    exact protects_330
  have hc : 4*right 5 6 (orbit 0)*330 ∣
      left 5 6 (orbit 659)-left 5 6 (signedOrbit (Int.negSucc 0)) := by
    rw [reflected52_control.1]
    exact reflected52_control.2.1
  have hm := height_mono (Nat.zero_le 659)
  change 74≤height (orbit 659) at hm
  have he := fresh_at_reflected published_factors.2.1 (by omega : 52<height (orbit 659)) hf hc
  rw [reflected52_control.1] at he
  exact he

theorem reflected52_named :
    IsPrime 227 ∧ (227:Nat)%4=3 ∧
    Depth 227 1 (left 5 6 (orbit 659)/11) ∧ Depth 227 1 (height (orbit 659)-52) :=
  ⟨prime_of_trial 227 constructed_prime227.1 constructed_prime227.2.2,
    constructed_prime227.2.1,reflected52_control.2.2.2.1,reflected52_fresh⟩

/-- Modulo 3 the first coordinate returns immediately, while the second
    changes. One-coordinate coincidence is an invalid period certificate. -/
theorem single_coordinate_rejected :
    (walk (modStep 3) 1 (red 3 (1,1))).1=(red 3 (1,1)).1 ∧ ¬ Returns 3 1 := by
  refine ⟨by decide,?_⟩
  intro h
  exact (by decide : (walk (modStep 3) 1 (red 3 (1,1))).2≠(red 3 (1,1)).2)
    (congrArg Prod.snd h.2)

theorem original52_progression :
    ∃ i p n h : Nat, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧
      p∉([2,3,5,11]:List Nat) ∧ 0<h ∧
      ∀ r : Nat, 0<height (orbit (0+1*(i+h*r)))-52 ∧
        Depth (p:Int) n (height (orbit (0+1*(i+h*r)))-52) :=
  fresh_from_original_square (s:=52) (R:=120) (e:=0) (k:=1) [2,3,5,11]
    (by decide) (by decide) (by decide) (by decide)

end InertPrimeControls3557

#print axioms InertPrimeControls3557.even_depth_rejected
#print axioms InertPrimeControls3557.depth_three_control
#print axioms InertPrimeControls3557.missing_protection
#print axioms InertPrimeControls3557.reflected52_exists
#print axioms InertPrimeControls3557.reflected52_named

#print axioms InertPrimeControls3557.single_coordinate_rejected
#print axioms InertPrimeControls3557.original52_progression
