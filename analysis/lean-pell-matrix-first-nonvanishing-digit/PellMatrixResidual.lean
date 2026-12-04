import PellMatrixDigit

namespace PellMatrixResidual

open MatrixPowerLift Mat2 TerminalParity OddPrimeLift PellMatrixDigit

set_option maxHeartbeats 5000000

def value (p w : Nat) (B W : Mat2) (t : Nat) : Int :=
  read W (power (near ((p:Int)^w) B) t)

/-- A unit leading readout digit gives exact divisibility at every
    finite depth, starting at any matrix power. -/
theorem ordered_read_divisibility {p w : Nat} (hp : 2≤p) (hodd : p%2=1) (hw : 1≤w)
    {B W : Mat2} (hunit : Int.gcd (p:Int) (read W B)=1) (i e n : Nat) :
    (p:Int)^(w+e)∣value p w B W (i+n)-value p w B W i ↔ p^e∣n := by
  constructor
  · induction e with
    | zero => exact fun _ => Nat.one_dvd _
    | succ e ih =>
      intro hd
      have hlow := Int.dvd_trans (pow_dvd_of_le (p:Int) (show w+e≤w+e.succ by omega)) hd
      obtain ⟨k,hk⟩ := ih hlow
      obtain ⟨z,hz⟩ := read_difference_digit hodd hw B W i e k
      change value p w B W (i+p^e*k)-value p w B W i =
        (p:Int)^(w+e)*((k:Int)*read W B+(p:Int)*z) at hz
      rw [hk,hz,show w+e.succ=(w+e)+1 by omega,Int.pow_succ] at hd
      have hp0 : (p:Int)≠0 := by omega
      have hh := Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero hp0) hd
      have hmul := Int.dvd_sub hh (Int.dvd_mul_right (p:Int) z)
      rw [Int.add_sub_cancel] at hmul
      have hk' : (p:Int)^1∣(k:Int) :=
        (pow_dvd_coprime_mul hunit 1).mp
          (by simpa only [Int.pow_one,Int.mul_comm (read W B) (k:Int)] using hmul)
      rw [Int.pow_one] at hk'
      rw [hk,Nat.pow_succ]
      exact Nat.mul_dvd_mul_left _ (Int.natCast_dvd_natCast.mp hk')
  · rintro ⟨k,rfl⟩
    obtain ⟨z,hz⟩ := read_difference_digit hodd hw B W i e k
    change value p w B W (i+p^e*k)-value p w B W i =
      (p:Int)^(w+e)*((k:Int)*read W B+(p:Int)*z) at hz
    rw [hz]
    exact Int.dvd_mul_right _ _

theorem read_divisibility {p w : Nat} (hp : 2≤p) (hodd : p%2=1) (hw : 1≤w)
    {B W : Mat2} (hunit : Int.gcd (p:Int) (read W B)=1) (e i j : Nat) :
    (p:Int)^(w+e)∣value p w B W i-value p w B W j ↔ (p:Int)^e∣(i:Int)-j := by
  have hOrdered (i j : Nat) (h : j≤i) :
      (p:Int)^(w+e)∣value p w B W i-value p w B W j ↔ (p:Int)^e∣(i:Int)-j := by
    obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
    rw [ordered_read_divisibility hp hodd hw hunit,Int.natCast_add,
      show (j:Int)+(d:Int)-(j:Int)=(d:Int) by omega,← Int.natCast_pow,
      Int.natCast_dvd_natCast]
  by_cases h : j≤i
  · exact hOrdered i j h
  · rw [show value p w B W i-value p w B W j=-(value p w B W j-value p w B W i) by omega,
      Int.dvd_neg,show (i:Int)-j=-((j:Int)-i) by omega,Int.dvd_neg]
    exact hOrdered j i (by omega)

def squareResidual (p w : Nat) (B W : Mat2) (C D : Int) (t : Nat) : Int :=
  C*(value p w B W t)^2+D

/-- A first nonzero digit of the exponent gap is the first nonzero
    readout digit shifted by the return depth. -/
theorem read_exact_depth {p w : Nat} (hp : 2≤p) (hodd : p%2=1) (hw : 1≤w)
    {B W : Mat2} (hunit : Int.gcd (p:Int) (read W B)=1) {e i j : Nat}
    (hgap : Depth (p:Int) e ((i:Int)-j)) :
    Depth (p:Int) (w+e) (value p w B W i-value p w B W j) := by
  refine ⟨(read_divisibility hp hodd hw hunit e i j).mpr hgap.1,?_⟩
  intro hd
  apply hgap.2
  apply (read_divisibility hp hodd hw hunit (e+1) i j).mp
  simpa only [← Nat.add_assoc] using hd

/-- A unit derivative propagates the coordinate digit to exact residual differences. -/
theorem square_residual_differences {p w : Nat} (hp : 2≤p) (hodd : p%2=1) (hw : 1≤w)
    {B W : Mat2} {C D : Int} (hunit : Int.gcd (p:Int) (read W B)=1)
    (hderiv : Int.gcd (p:Int) (2*C*read W ident)=1) (e t v : Nat) :
    (p:Int)^(w+e)∣squareResidual p w B W C D t-squareResidual p w B W C D v
      ↔ (p:Int)^e∣(t:Int)-v := by
  let u := value p w B W
  let R := squareResidual p w B W C D
  change (p:Int)^(w+e)∣R t-R v ↔ _
  have u0 : u 0=read W ident := rfl
  have hd (t : Nat) : (p:Int)∣u t-u 0 := by
    have h : (p:Int)^w∣u t-u 0 := by
      have q := (read_divisibility hp hodd hw hunit 0 t 0).mpr (by simp)
      simpa only [Nat.add_zero] using q
    simpa only [Int.pow_one] using Int.dvd_trans (pow_dvd_of_le (p:Int) hw) h
  have hc : Int.gcd (p:Int) (C*(u t+u v))=1 := by
    apply coprime_of_difference (c:=2*C*read W ident) hderiv
    have hh := Int.dvd_mul_of_dvd_right (Int.dvd_add (hd t) (hd v)) (b:=C)
    have he : C*(u t-u 0+(u v-u 0))=C*(u t+u v)-2*C*read W ident := by
      rw [u0]
      grind
    rwa [he] at hh
  have he : R t-R v=C*(u t+u v)*(u t-u v) := by
    change C*(u t)^2+D-(C*(u v)^2+D)=_
    simp only [Int.pow_succ,Int.pow_zero,Int.one_mul]
    grind
  rw [he,pow_dvd_coprime_mul hc]
  exact read_divisibility hp hodd hw hunit e t v

/-- The actual square-type residual has an isometric normalized quotient
    when its initial residue vanishes to depth w and its derivative is a unit. -/
theorem square_residual_isometry {p w : Nat} (hp : 2≤p) (hodd : p%2=1) (hw : 1≤w)
    {B W : Mat2} {C D : Int} (hunit : Int.gcd (p:Int) (read W B)=1)
    (hroot : (p:Int)^w∣C*(read W ident)^2+D)
    (hderiv : Int.gcd (p:Int) (2*C*read W ident)=1) :
    Isometry p (fun t => squareResidual p w B W C D t/(p:Int)^w) := by
  let R := squareResidual p w B W C D
  have h0 : (p:Int)^w∣R 0 := hroot
  have hR := square_residual_differences (D:=D) hp hodd hw hunit hderiv
  have hdiv (t : Nat) : (p:Int)^w∣R t := by
    have hd := (hR 0 t 0).mpr (by simp)
    rw [Nat.add_zero] at hd
    have h := Int.dvd_add hd h0
    rwa [Int.sub_add_cancel] at h
  intro e t v
  have hs : (p:Int)^w*(R t/(p:Int)^w-R v/(p:Int)^w)=R t-R v := by
    rw [Int.mul_sub,Int.mul_ediv_cancel_of_dvd (hdiv t),Int.mul_ediv_cancel_of_dvd (hdiv v)]
  have hscale : (p:Int)^(w+e)∣R t-R v ↔ (p:Int)^e∣R t/(p:Int)^w-R v/(p:Int)^w := by
    rw [Int.pow_add,← hs]
    exact ⟨Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by omega)),Int.mul_dvd_mul_left _⟩
  exact hscale.symm.trans (hR e t v)

end PellMatrixResidual

#print axioms PellMatrixResidual.ordered_read_divisibility
#print axioms PellMatrixResidual.read_divisibility
#print axioms PellMatrixResidual.read_exact_depth
#print axioms PellMatrixResidual.square_residual_differences
#print axioms PellMatrixResidual.square_residual_isometry

