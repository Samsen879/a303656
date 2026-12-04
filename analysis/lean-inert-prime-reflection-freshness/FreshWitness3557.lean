import InertPrime3557
import FreshnessLock3557

namespace FreshWitness3557

open SplitReflection3557 FreshnessLock3557 InertPrime3557

/-- Every ordinary prime dividing the common-factor bound, and every listed
    forbidden prime, must divide the chosen protection product. -/
def Protects (F common : Int) (forbidden : List Nat) : Prop :=
  ∀ p : Nat, IsPrime p → ((p:Int) ∣ common ∨ p ∈ forbidden) → (p:Int) ∣ F

/-- A positive return of the full ordered residue state. -/
def Returns (m : Int) (h : Nat) : Prop :=
  0<h ∧ walk (modStep m) h (red m (1,1))=red m (1,1)

theorem gcd_one_of_prime_nondvd {p : Nat} {c : Int} (hp : IsPrime p)
    (hn : ¬ (p:Int)∣c) : Int.gcd (p:Int) c=1 := by
  have hg : Int.gcd (p:Int) c ∣ p :=
    Int.natCast_dvd_natCast.mp (Int.gcd_dvd_left (p:Int) c)
  rcases hp.2 _ hg with h | h
  · exact h
  · exact False.elim (hn (h ▸ Int.gcd_dvd_right (p:Int) c))

/-- The reflected quotient itself supplies a fresh prime. Its gcd with the
    original common-factor bound follows from explicit coverage by F. -/
theorem fresh_quotient {q F common : Int} {forbidden : List Nat}
    (hq : 0<q) (hs : (4*F)∣(q+1)) (hF : Protects F common forbidden) :
    ∃ p n, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧
      Int.gcd (p:Int) common=1 ∧ Depth (p:Int) n q := by
  have h4d : (4:Int)∣(q+1) := Int.dvd_trans ⟨F,rfl⟩ hs
  have h4 := Int.emod_eq_zero_of_dvd h4d
  have hq4 : q%4=3 := by omega
  obtain ⟨p,n,hp,hp4,hn,hD,hnext⟩ := positive_integer q hq hq4
  have hpd : (p:Int)∣q := by
    cases n with
    | zero => omega
    | succ n =>
      exact Int.dvd_trans ⟨(p:Int)^n,by rw [Int.pow_succ,Int.mul_comm]⟩ hD
  have hpnF : ¬ (p:Int)∣F := by
    intro hpf
    have hp4F : (p:Int)∣4*F := Int.dvd_mul_of_dvd_right hpf
    have h1 : (p:Int)∣1 := by
      have hd := Int.dvd_sub (Int.dvd_trans hp4F hs) hpd
      rwa [show q+1-q=1 by omega] at hd
    have hle := Int.le_of_dvd (by decide : 0<(1:Int)) h1
    have hmin := hp.1
    omega
  have hg := gcd_one_of_prime_nondvd hp (fun h => hpnF (hF p hp (Or.inl h)))
  exact ⟨p,n,hp,hp4,hn,fun h => hpnF (hF p hp (Or.inr h)),hg,hD,hnext⟩

/-- A single reflected point. The native Pell coordinate gcd comes from
    native_state. The prime's gcd with 2*a*b*c*d comes from hF and q+1. -/
theorem fresh_at_reflected {s c a b F : Int} {j t : Nat} {forbidden : List Nat}
    (sp : Split s c a b) (hs : s<height (orbit j))
    (hF : Protects F (2*a*b*c*right a b (orbit t)) forbidden)
    (hcopy : 4*right a b (orbit t)*F ∣
      left a b (orbit j)-left a b (signedOrbit (Int.negSucc t))) :
    ∃ p n, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧
      Int.gcd (p:Int) (2*a*b*c*right a b (orbit t))=1 ∧
      Depth (p:Int) n (left a b (orbit j)/right a b (orbit t)) ∧
      Depth (p:Int) n (height (orbit j)-s) := by
  obtain ⟨_,hq,hqmod,htransfer⟩ := reflected_candidate sp hs hcopy
  obtain ⟨p,n,hp,hp4,hn,hout,hg,hD⟩ := fresh_quotient hq hqmod hF
  exact ⟨p,n,hp,hp4,hn,hout,hg,hD,htransfer p n hg (by omega) hD⟩

/-- The first full-state return supplies a point on the original progression
    e + k*i. The signed phase is kept as an explicit congruence. -/
theorem fresh_on_progression {s c a b F : Int} {e k t h : Nat} {forbidden : List Nat}
    (sp : Split s c a b) (hs : s<height (orbit e))
    (hc : (Int.negSucc t)%(k:Int)=(e:Int)%(k:Int))
    (hF : Protects F (2*a*b*c*right a b (orbit t)) forbidden)
    (hr : Returns (4*right a b (orbit t)*F) h) :
    ∃ i p n, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧
      Int.gcd (p:Int) (2*a*b*c*right a b (orbit t))=1 ∧
      Depth (p:Int) n (left a b (orbit (e+k*i))/right a b (orbit t)) ∧
      Depth (p:Int) n (height (orbit (e+k*i))-s) := by
  obtain ⟨i,hcopy⟩ := reflected_congruence_from_return hr.1 hc hr.2
  have hi : e≤e+k*i := Nat.le_add_right _ _
  have : s<height (orbit (e+k*i)) := Int.lt_of_lt_of_le hs (height_mono hi)
  obtain ⟨p,n,hp,hp4,hn,hout,hg,hD,hrD⟩ := fresh_at_reflected sp this hF hcopy
  exact ⟨i,p,n,hp,hp4,hn,hout,hg,hD,hrD⟩

/-- If the second positive full-state return is supplied, every point in
    the subprogression has the same exact odd depth and positive residual. -/
theorem fresh_subprogression {s c a b F : Int} {e k t h : Nat} {forbidden : List Nat}
    (sp : Split s c a b) (hs : s<height (orbit e))
    (hc : (Int.negSucc t)%(k:Int)=(e:Int)%(k:Int))
    (hF : Protects F (2*a*b*c*right a b (orbit t)) forbidden)
    (hr : Returns (4*right a b (orbit t)*F) h)
    (hnext : ∀ p n : Nat, IsPrime p → p%4=3 → n%2=1 →
      ∃ h' : Nat, Returns ((p:Int)^(n+1)) h') :
    ∃ i p n h' : Nat, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧
      Int.gcd (p:Int) (2*a*b*c*right a b (orbit t))=1 ∧ 0<h' ∧
      ∀ r : Nat, 0<height (orbit (e+k*(i+h'*r)))-s ∧
        Depth (p:Int) n (height (orbit (e+k*(i+h'*r)))-s) := by
  obtain ⟨i,p,n,hp,hp4,hn,hout,hg,_,hD⟩ := fresh_on_progression sp hs hc hF hr
  obtain ⟨h',hr'⟩ := hnext p n hp hp4 hn
  refine ⟨i,p,n,h',hp,hp4,hn,hout,hg,hr'.1,?_⟩
  intro r
  have hi : e≤e+k*(i+h'*r) := Nat.le_add_right _ _
  have hh := height_mono hi
  exact ⟨by omega,lock_subprogression hr'.2 hD r⟩

private def forbiddenProduct : List Nat → Int
  | [] => 1
  | p :: ps => (max 1 p : Nat) * forbiddenProduct ps

private theorem forbiddenProduct_pos (ps : List Nat) : 0<forbiddenProduct ps := by
  induction ps with
  | nil => decide
  | cons p ps ih =>
    change 0<((max 1 p : Nat) : Int)*forbiddenProduct ps
    have h : 1≤max 1 p := Nat.le_max_left _ _
    exact Int.mul_pos (by omega) ih

private theorem dvd_forbiddenProduct {p : Nat} (hp : IsPrime p)
    {ps : List Nat} (hm : p∈ps) : (p:Int)∣forbiddenProduct ps := by
  induction ps with
  | nil => simp at hm
  | cons q qs ih =>
    rcases List.mem_cons.mp hm with h | h
    · subst q
      have h1 : 1≤p := by have := hp.1; omega
      exact ⟨forbiddenProduct qs,by simp [forbiddenProduct,Nat.max_eq_right h1]⟩
    · exact Int.dvd_mul_of_dvd_right (ih h)

/-- Original square input to a fresh, positive, odd-depth subprogression,
    conditional only on a positive return of the ordered state at each
    requested positive modulus. The protection product is built explicitly;
    repeated primes or composite entries cause no problem. -/
theorem fresh_from_square {s R : Int} {e k : Nat} (forbidden : List Nat)
    (h32 : 32<s) (hR : R*R=15*(s-4)*(s-32))
    (hs : s<height (orbit e)) (hk : 0<k)
    (return_exists : ∀ m : Int, 0<m → ∃ h : Nat, Returns m h) :
    ∃ i p n h : Nat, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧ 0<h ∧
      ∀ r : Nat, 0<height (orbit (e+k*(i+h*r)))-s ∧
        Depth (p:Int) n (height (orbit (e+k*(i+h*r)))-s) := by
  obtain ⟨c,a,b,_,sp⟩ := split_of_square h32 hR
  obtain ⟨t,_,ht⟩ := negative_address e k hk
  let d := right a b (orbit t)
  let common := 2*a*b*c*d
  let F := common*forbiddenProduct forbidden
  have htstate := native_state t
  have hd : 0<d := right_pos sp htstate.2.2.1 htstate.2.2.2
  have hcommon : 0<common :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) sp.a_pos) sp.b_pos) sp.c_pos) hd
  have hFpos : 0<F := Int.mul_pos hcommon (forbiddenProduct_pos forbidden)
  have hF : Protects F common forbidden := by
    intro p hp h
    rcases h with h | h
    · exact Int.dvd_mul_of_dvd_left h
    · exact Int.dvd_mul_of_dvd_right (dvd_forbiddenProduct hp h)
  obtain ⟨h,hr⟩ := return_exists (4*d*F) (Int.mul_pos (Int.mul_pos (by decide) hd) hFpos)
  have later : ∀ p n : Nat, IsPrime p → p%4=3 → n%2=1 →
      ∃ h' : Nat, Returns ((p:Int)^(n+1)) h' := by
    intro p n hp _ _
    have hpos : 0<(p:Int) := by have := hp.1; omega
    exact return_exists _ (Int.pow_pos hpos)
  obtain ⟨i,p,n,h',hp,hp4,hn,hout,_,hh,hD⟩ := fresh_subprogression sp hs ht hF hr later
  exact ⟨i,p,n,h',hp,hp4,hn,hout,hh,hD⟩

end FreshWitness3557

#print axioms FreshWitness3557.fresh_quotient
#print axioms FreshWitness3557.fresh_at_reflected
#print axioms FreshWitness3557.fresh_on_progression
#print axioms FreshWitness3557.fresh_subprogression

#print axioms FreshWitness3557.fresh_from_square
