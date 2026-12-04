import MatrixPowerLift
import OddPrimeLift

namespace PellMatrixDigit

open MatrixPowerLift
open Mat2
open OddPrimeLift TerminalParity

set_option maxHeartbeats 5000000

def near (q : Int) (B : Mat2) : Mat2 := add ident (scale q B)

/-- The coefficient of the quadratic term is a natural triangle number,
    embedded in the integers. The remainder is divisible by q cubed. -/
theorem binomial_second_matrix (q : Int) (B : Mat2) (n : Nat) :
    ∃ R : Mat2, power (near q B) n =
      add (add (add ident (scale ((n:Int)*q) B))
        (scale (triangle n*(q*q)) (mul B B))) (scale (q*q*q) R) := by
  induction n with
  | zero =>
    refine ⟨zero,?_⟩
    apply eq_of_entries <;> simp [power,add,scale,ident,zero,triangle]
  | succ n ih =>
    obtain ⟨R,hR⟩ := ih
    refine ⟨add R (add (scale (triangle n) (mul B (mul B B))) (scale q (mul B R))),?_⟩
    rw [power,hR,triangle,Int.natCast_succ]
    apply eq_of_entries <;> simp only [near,mul,add,scale,ident] <;> grind

private theorem scaled_by_prime_pow {p w : Nat} (hw : 1≤w) :
    ∃ c : Int, (p:Int)^w=(p:Int)*c := by
  obtain ⟨t,ht⟩ := Nat.exists_eq_add_of_le hw
  refine ⟨(p:Int)^t,?_⟩
  rw [ht,Int.pow_add,Int.pow_one]

/-- At an odd base p, a pth power keeps the same full leading matrix
    digit, one power of p deeper. -/
theorem odd_step_digit {p w : Nat} (hodd : p%2=1) (hw : 1≤w) (B : Mat2) :
    ∃ C : Mat2, power (near ((p:Int)^w) B) p =
      near ((p:Int)^(w+1)) (add B (scale p C)) := by
  obtain ⟨R,hR⟩ := binomial_second_matrix ((p:Int)^w) B p
  obtain ⟨t,ht⟩ := odd_dvd_triangle hodd
  obtain ⟨i,hi⟩ := Nat.exists_eq_add_of_le (show w+2≤1+(w+w) by omega)
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show w+2≤w+w+w by omega)
  have hQ : (p:Int)*((p:Int)^w*(p:Int)^w)=(p:Int)^(w+2)*(p:Int)^i := by
    calc
      _ = (p:Int)^1*(p:Int)^(w+w) := by rw [Int.pow_one,Int.pow_add]
      _ = (p:Int)^(1+(w+w)) := (Int.pow_add _ _ _).symm
      _ = _ := by rw [hi,Int.pow_add]
  have hC : (p:Int)^w*(p:Int)^w*(p:Int)^w=(p:Int)^(w+2)*(p:Int)^j := by
    rw [← Int.pow_add,← Int.pow_add,hj,Int.pow_add]
  have hT : triangle p*((p:Int)^w*(p:Int)^w)=(p:Int)^(w+2)*((p:Int)^i*t) := by
    rw [ht]
    calc
      _ = ((p:Int)*((p:Int)^w*(p:Int)^w))*t := by ac_rfl
      _ = _ := by rw [hQ]; ac_rfl
  refine ⟨add (scale ((p:Int)^i*t) (mul B B)) (scale ((p:Int)^j) R),?_⟩
  rw [hR,(Int.pow_succ' (p:Int) w).symm,hT,hC,
    show (p:Int)^(w+2)=(p:Int)^(w+1)*(p:Int) by rw [show w+2=(w+1)+1 by omega,Int.pow_succ]]
  apply eq_of_entries <;> simp only [near,add,scale] <;> grind

theorem iterated_digit {p w : Nat} (hodd : p%2=1) (hw : 1≤w) (B : Mat2) (s : Nat) :
    ∃ C : Mat2, power (near ((p:Int)^w) B) (p^s) =
      near ((p:Int)^(w+s)) (add B (scale p C)) := by
  induction s with
  | zero =>
    refine ⟨zero,?_⟩
    simp only [Nat.pow_zero,Nat.add_zero,power,mul_ident]
    apply eq_of_entries <;> simp [near,add,scale,zero]
  | succ s ih =>
    obtain ⟨C,hC⟩ := ih
    obtain ⟨D,hD⟩ := odd_step_digit (w:=w+s) hodd (by omega) (add B (scale p C))
    refine ⟨add C D,?_⟩
    rw [Nat.pow_succ,power_mul,hC,hD,Nat.add_succ]
    apply eq_of_entries <;> simp only [near,add,scale] <;> grind

theorem digit_times {p w : Nat} (hodd : p%2=1) (hw : 1≤w) (B : Mat2) (s m : Nat) :
    ∃ C : Mat2, power (near ((p:Int)^w) B) (p^s*m) =
      near ((p:Int)^(w+s)) (add (scale m B) (scale p C)) := by
  obtain ⟨C,hC⟩ := iterated_digit hodd hw B s
  obtain ⟨D,hD⟩ := first_order ((p:Int)^(w+s)) (add B (scale p C)) m
  obtain ⟨f,hf⟩ := scaled_by_prime_pow (p:=p) (w:=w+s) (by omega)
  have hf' : (p:Int)^(w+s)*(p:Int)^(w+s)=(p:Int)^(w+s)*p*f := by
    calc
      _ = (p:Int)^(w+s)*((p:Int)*f) := congrArg (fun x => (p:Int)^(w+s)*x) hf
      _ = _ := by ac_rfl
  refine ⟨add (scale m C) (scale f D),?_⟩
  rw [power_mul,hC]
  change power (add ident (scale ((p:Int)^(w+s)) (add B (scale p C)))) m = _
  rw [hD,hf']
  apply eq_of_entries <;> simp only [near,add,scale] <;> grind

private theorem powers_near_mod {p w : Nat} (hw : 1≤w) (B : Mat2) (i : Nat) :
    ∃ C : Mat2, power (near ((p:Int)^w) B) i = near p C := by
  obtain ⟨R,hR⟩ := first_order ((p:Int)^w) B i
  obtain ⟨f,hf⟩ := scaled_by_prime_pow (p:=p) hw
  refine ⟨add (scale ((i:Int)*f) B) (scale (p*f*f) R),?_⟩
  change power (add ident (scale ((p:Int)^w) B)) i = _
  rw [hR,hf]
  apply eq_of_entries <;> simp only [near,add,scale] <;> grind

def read (W A : Mat2) : Int := W.a*A.a+W.b*A.b+W.c*A.c+W.d*A.d

/-- The full leading digit yields the first possible nonzero digit
    at every shifted starting power in each integral linear readout. -/
theorem read_difference_digit {p w : Nat} (hodd : p%2=1) (hw : 1≤w)
    (B W : Mat2) (i s m : Nat) :
    let A := near ((p:Int)^w) B
    ∃ z : Int, read W (power A (i+p^s*m))-read W (power A i) =
      (p:Int)^(w+s)*((m:Int)*read W B+(p:Int)*z) := by
  obtain ⟨C,hC⟩ := digit_times hodd hw B s m
  obtain ⟨D,hD⟩ := powers_near_mod (p:=p) hw B i
  let E := add (scale m B) (scale p C)
  refine ⟨read W (add C (mul E D)),?_⟩
  dsimp only
  rw [power_add,hC,hD]
  simp only [read,near,add,scale,ident,mul,E]
  grind

end PellMatrixDigit

#print axioms PellMatrixDigit.binomial_second_matrix
#print axioms PellMatrixDigit.odd_step_digit
#print axioms PellMatrixDigit.iterated_digit
#print axioms PellMatrixDigit.digit_times
#print axioms PellMatrixDigit.read_difference_digit
