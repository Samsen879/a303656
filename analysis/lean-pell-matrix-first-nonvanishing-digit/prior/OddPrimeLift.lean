import TerminalParity

namespace OddPrimeLift

open TerminalParity

/-- The ordinary divisor characterization of a positive natural prime. -/
abbrev Prime (p : Nat) : Prop := 2≤p ∧ ∀ d : Nat, d∣p → d=1 ∨ d=p

def divisorMask (p : Nat) : Bool :=
  (List.range (p+1)).all fun d => decide (d∣p → d=1 ∨ d=p)

theorem prime_of_mask {p : Nat} (hp : 2≤p) (hmask : divisorMask p=true) : Prime p := by
  refine ⟨hp,?_⟩
  intro d hd
  have hm : d∈List.range (p+1) :=
    List.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_of_dvd (by omega) hd))
  exact (of_decide_eq_true (List.all_eq_true.mp hmask _ hm)) hd

def triangle : Nat → Int
  | 0 => 0
  | n+1 => triangle n+(n:Int)

theorem triangle_doubled (n : Nat) : 2*triangle n=(n:Int)*((n:Int)-1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [triangle,Int.natCast_succ]
    grind

theorem odd_dvd_triangle {p : Nat} (hodd : p%2=1) : (p:Int)∣triangle p := by
  have hp : (p:Int)=2*((p/2:Nat):Int)+1 := by
    have h := Nat.mod_add_div p 2
    rw [hodd] at h
    exact_mod_cast (by omega : p=2*(p/2)+1)
  refine ⟨(p/2:Nat),?_⟩
  have h := triangle_doubled p
  have he : ((p:Int)-1)=2*((p/2:Nat):Int) := by omega
  rw [he] at h
  grind

/-- A division-free binomial formula with the full cubic remainder. -/
theorem binomial_second (z : Int) (n : Nat) :
    ∃ B : Int, (1+z)^n=1+(n:Int)*z+triangle n*(z*z)+(z*z*z)*B := by
  induction n with
  | zero => exact ⟨0,by simp [triangle]⟩
  | succ n ih =>
    obtain ⟨B,hB⟩ := ih
    refine ⟨triangle n+(1+z)*B,?_⟩
    rw [Int.pow_succ,hB,triangle,Int.natCast_succ]
    grind

theorem pow_dvd_coprime_mul {p c x : Int} (h : Int.gcd p c=1) (e : Nat) :
    p^e∣c*x ↔ p^e∣x := by
  have he := Int.gcd_pow_left_of_gcd_eq_one (k:=e) h
  have q := (Int.dvd_gcd_mul_iff_dvd_mul (k:=p^e) (n:=c) (m:=x)).symm
  simpa only [he,Int.natCast_one,Int.one_mul] using q

theorem coprime_of_difference {p b c : Int} (h : Int.gcd p c=1) (hd : p∣b-c) :
    Int.gcd p b=1 := by
  have hp := Int.gcd_dvd_left p b
  have hb := Int.gcd_dvd_right p b
  have hc := (dvd_transfer (Int.dvd_trans hp hd)).mp hb
  have hg := Int.dvd_gcd hp hc
  rw [h] at hg
  exact Nat.dvd_one.mp hg

private theorem coprime_exponent {p n : Nat} (hp : Prime p) (h : ¬ p∣n) :
    Int.gcd (p:Int) (n:Int)=1 := by
  rw [Int.gcd_natCast_natCast]
  rcases hp.2 _ (Nat.gcd_dvd_left p n) with h1 | h2
  · exact h1
  · exact False.elim (h (h2 ▸ Nat.gcd_dvd_right p n))

private theorem square_depth_dvd {p z : Int} {w : Nat} (hz : p^w∣z) :
    p^(w+w)∣z*z := by
  rw [Int.pow_add]
  exact Int.mul_dvd_mul hz hz

private theorem cube_depth_dvd {p z : Int} {w : Nat} (hz : p^w∣z) :
    p^(w+w+w)∣z*z*z := by
  rw [Int.pow_add]
  exact Int.mul_dvd_mul (square_depth_dvd hz) hz

/-- A positive initial depth persists after any natural power. -/
theorem power_preserves_truncation {p a : Int} {w : Nat} (h : p^w∣a-1) (n : Nat) :
    p^w∣a^n-1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Int.pow_succ,show a^n*a-1=a^n*(a-1)+(a^n-1) by grind]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right h) ih

/-- An exponent coprime to p preserves the exact initial depth. -/
theorem coprime_power {p : Nat} {a : Int} {w n : Nat} (hw : 1≤w)
    (ha : Depth (p:Int) w (a-1)) (hn : Int.gcd (p:Int) (n:Int)=1) :
    Depth (p:Int) w (a^n-1) := by
  obtain ⟨B,hB⟩ := binomial_second (a-1) n
  rw [show 1+(a-1)=a by omega] at hB
  have h2 : (p:Int)^(w+1)∣triangle n*((a-1)*(a-1)) :=
    Int.dvd_mul_of_dvd_right (Int.dvd_trans (pow_dvd_of_le _ (by omega)) (square_depth_dvd ha.1))
  have h3 : (p:Int)^(w+1)∣((a-1)*(a-1)*(a-1))*B :=
    Int.dvd_mul_of_dvd_left (Int.dvd_trans (pow_dvd_of_le _ (by omega)) (cube_depth_dvd ha.1))
  have hh := Int.dvd_add h2 h3
  have he : a^n-1-(n:Int)*(a-1) = triangle n*((a-1)*(a-1))+((a-1)*(a-1)*(a-1))*B := by
    rw [hB]
    omega
  rw [← he] at hh
  exact (depth_transfer hh).mpr
    ⟨(pow_dvd_coprime_mul hn w).mpr ha.1,fun h => ha.2 ((pow_dvd_coprime_mul hn (w+1)).mp h)⟩

/-- Raising to an odd base p increases the exact depth by one.
    This step itself uses oddness and positivity, with no primality. -/
theorem odd_base_step {p : Nat} {a : Int} {w : Nat} (hp : 2≤p)
    (hodd : p%2=1) (hw : 1≤w) (ha : Depth (p:Int) w (a-1)) :
    Depth (p:Int) (w+1) (a^p-1) := by
  obtain ⟨B,hB⟩ := binomial_second (a-1) p
  rw [show 1+(a-1)=a by omega] at hB
  have h2' : (p:Int)^(1+(w+w))∣triangle p*((a-1)*(a-1)) := by
    rw [Int.pow_add,Int.pow_one]
    exact Int.mul_dvd_mul (odd_dvd_triangle hodd) (square_depth_dvd ha.1)
  have h2 := Int.dvd_trans (pow_dvd_of_le (p:Int) (show (w+1)+1≤1+(w+w) by omega)) h2'
  have h3' := cube_depth_dvd ha.1
  have h3 : (p:Int)^((w+1)+1)∣((a-1)*(a-1)*(a-1))*B :=
    Int.dvd_mul_of_dvd_left (Int.dvd_trans (pow_dvd_of_le _ (by omega)) h3')
  have hrem := Int.dvd_add h2 h3
  have he : a^p-1-(p:Int)*(a-1)=triangle p*((a-1)*(a-1))+((a-1)*(a-1)*(a-1))*B := by
    rw [hB]
    omega
  rw [← he] at hrem
  have hs := (scale_depth (p:=(p:Int)) (x:=a-1) (by omega) 1 w).mpr ha
  rw [Nat.add_comm 1 w,Int.pow_one] at hs
  exact (depth_transfer hrem).mpr hs

/-- Exact divisibility form of odd-prime lifting. It applies to all
    powers, including exponent zero. -/
theorem pow_divisibility {p : Nat} (hp : Prime p) (hodd : p%2=1)
    {a : Int} {w : Nat} (hw : 1≤w) (ha : Depth (p:Int) w (a-1)) (e n : Nat) :
    (p:Int)^(w+e)∣a^n-1 ↔ (p:Int)^e∣(n:Int) := by
  induction e generalizing w a n with
  | zero =>
    rw [Nat.add_zero,Int.pow_zero]
    exact ⟨fun _ => Int.one_dvd _,fun _ => power_preserves_truncation ha.1 n⟩
  | succ e ih =>
    by_cases h : p∣n
    · obtain ⟨j,rfl⟩ := h
      have hh := ih (w:=w+1) (a:=a^p) (by omega) (odd_base_step hp.1 hodd hw ha) j
      rw [Int.pow_mul,show w+e.succ=(w+1)+e by omega,hh,Int.natCast_mul,
        show (p:Int)^e.succ=(p:Int)*(p:Int)^e by rw [Int.pow_succ']]
      exact ⟨Int.mul_dvd_mul_left _,
        Int.dvd_of_mul_dvd_mul_left (show (p:Int)≠0 by have := hp.1; omega)⟩
    · have hc := coprime_power hw ha (coprime_exponent hp h)
      constructor
      · intro h'
        exact False.elim (hc.2 (Int.dvd_trans (pow_dvd_of_le _ (by omega)) h'))
      · intro h'
        have hd : (p:Int)∣(n:Int) := by
          simpa only [Int.pow_one] using
            Int.dvd_trans (pow_dvd_of_le (p:Int) (show 1≤e.succ by omega)) h'
        exact False.elim (h (Int.natCast_dvd_natCast.mp hd))

theorem exact_power_depth {p w s n : Nat} (hp : Prime p) (hodd : p%2=1)
    {a : Int} (hw : 1≤w) (ha : Depth (p:Int) w (a-1)) (hn : Depth (p:Int) s (n:Int)) :
    Depth (p:Int) (w+s) (a^n-1) :=
  ⟨(pow_divisibility hp hodd hw ha s n).mpr hn.1,fun h =>
    hn.2 ((pow_divisibility hp hodd hw ha (s+1) n).mp (by simpa only [Nat.add_assoc] using h))⟩

/-- Standard near-identity unit form, with an exact depth on the exponent. -/
theorem integral_unit_lift {p w s n : Nat} (hp : Prime p) (hodd : p%2=1) (hw : 1≤w)
    {u : Int} (hu : ¬ (p:Int)∣u) (hn : Depth (p:Int) s (n:Int)) :
    Depth (p:Int) (w+s) ((1+(p:Int)^w*u)^n-1) := by
  have h : Depth (p:Int) 0 u := by simpa only [Depth,Int.pow_zero,Nat.zero_add,Int.pow_one] using
    (show (1:Int)∣u ∧ ¬(p:Int)∣u from ⟨Int.one_dvd _,hu⟩)
  have hd := (scale_depth (p:=(p:Int)) (x:=u) (by have := hp.1; omega) w 0).mpr h
  apply exact_power_depth hp hodd hw _ hn
  rw [show 1+(p:Int)^w*u-1=(p:Int)^w*u by omega]
  simpa only [Nat.add_zero] using hd

theorem even_base_adverse : Depth 2 1 ((3:Int)-1) ∧ Depth 2 3 ((3:Int)^2-1) ∧
    ¬ Depth 2 2 ((3:Int)^2-1) := by decide

end OddPrimeLift

#print axioms OddPrimeLift.binomial_second
#print axioms OddPrimeLift.odd_base_step
#print axioms OddPrimeLift.pow_divisibility
#print axioms OddPrimeLift.exact_power_depth
#print axioms OddPrimeLift.integral_unit_lift
#print axioms OddPrimeLift.even_base_adverse
