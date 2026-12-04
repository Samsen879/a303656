import OddPrimeLift

namespace ExpResidualLift

open TerminalParity OddPrimeLift

private theorem near_unit {p : Nat} {a : Int} {w : Nat} (hw : 1≤w)
    (ha : Depth (p:Int) w (a-1)) : Int.gcd (p:Int) a=1 := by
  apply coprime_of_difference (c:=1) (by simp)
  simpa only [Int.pow_one] using Int.dvd_trans (pow_dvd_of_le (p:Int) hw) ha.1

/-- Exact exponent-difference test on ordinary integer powers. -/
theorem pow_difference {p : Nat} (hp : Prime p) (hodd : p%2=1) {a : Int}
    {w : Nat} (hw : 1≤w) (ha : Depth (p:Int) w (a-1)) (e u v : Nat) :
    (p:Int)^(w+e)∣a^u-a^v ↔ (p:Int)^e∣(u:Int)-v := by
  have ordered (i j : Nat) (hji : j≤i) :
      (p:Int)^(w+e)∣a^i-a^j ↔ (p:Int)^e∣(i:Int)-j := by
    obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hji
    have hunit : Int.gcd (p:Int) (a^j)=1 := Int.gcd_pow_right_of_gcd_eq_one (near_unit hw ha)
    rw [Int.pow_add a j d,show a^j*a^d-a^j=a^j*(a^d-1) by grind,pow_dvd_coprime_mul hunit,
      pow_divisibility hp hodd hw ha,Int.natCast_add,
      show (j:Int)+(d:Int)-(j:Int)=(d:Int) by omega]
  by_cases h : v≤u
  · exact ordered u v h
  · rw [show a^u-a^v=-(a^v-a^u) by omega,Int.dvd_neg,
      show (u:Int)-v=-((v:Int)-u) by omega,Int.dvd_neg]
    exact ordered v u (by omega)

/-- A divisible residual with a certified unit difference multiplier
    has an isometric normalized quotient. -/
theorem normalized_isometry {p : Nat} (hp : Prime p) (hodd : p%2=1) {a : Int}
    {w : Nat} (hw : 1≤w) (ha : Depth (p:Int) w (a-1)) {R : Nat → Int}
    (hdiv : ∀ t, (p:Int)^w∣R t)
    (hfactor : ∀ u v : Nat, ∃ c : Int, Int.gcd (p:Int) c=1 ∧ R u-R v=c*(a^u-a^v)) :
    Isometry p (fun t => R t/(p:Int)^w) := by
  have hp0 : (p:Int)≠0 := by have := hp.1; omega
  intro e u v
  have hs : (p:Int)^w*(R u/(p:Int)^w-R v/(p:Int)^w)=R u-R v := by
    rw [Int.mul_sub,Int.mul_ediv_cancel_of_dvd (hdiv u),Int.mul_ediv_cancel_of_dvd (hdiv v)]
  have hscale : (p:Int)^(w+e)∣R u-R v ↔ (p:Int)^e∣R u/(p:Int)^w-R v/(p:Int)^w := by
    rw [Int.pow_add,← hs]
    exact ⟨Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero hp0),Int.mul_dvd_mul_left _⟩
  obtain ⟨c,hc,he⟩ := hfactor u v
  change (p:Int)^e∣R u/(p:Int)^w-R v/(p:Int)^w ↔ _
  rw [← hscale,he,pow_dvd_coprime_mul hc,pow_difference hp hodd hw ha]

def quadratic (A B C x : Int) : Int := A*x*x+B*x+C

theorem quadratic_divisible {p : Nat} {a A B C : Int} {w : Nat}
    (ha : (p:Int)^w∣a-1) (hroot : (p:Int)^w∣A+B+C) (t : Nat) :
    (p:Int)^w∣quadratic A B C (a^t) := by
  have hz := power_preserves_truncation ha t
  have h := Int.dvd_add (Int.dvd_mul_of_dvd_left hz (c:=A*(a^t+1)+B)) hroot
  have he : (a^t-1)*(A*(a^t+1)+B)+(A+B+C)=quadratic A B C (a^t) := by
    unfold quadratic
    grind
  rwa [he] at h

/-- For a quadratic readout with a simple root at the initial residue,
    derive the normalized isometry from the exact odd-prime lift. -/
theorem quadratic_isometry {p : Nat} (hp : Prime p) (hodd : p%2=1) {a A B C : Int}
    {w : Nat} (hw : 1≤w) (ha : Depth (p:Int) w (a-1))
    (hroot : (p:Int)^w∣A+B+C) (hsimple : Int.gcd (p:Int) (2*A+B)=1) :
    Isometry p (fun t => quadratic A B C (a^t)/(p:Int)^w) := by
  apply normalized_isometry hp hodd hw ha (quadratic_divisible ha.1 hroot)
  intro u v
  have hk (t : Nat) : (p:Int)∣a^t-1 := by
    have hx := power_preserves_truncation ha.1 t
    simpa only [Int.pow_one] using Int.dvd_trans (pow_dvd_of_le (p:Int) hw) hx
  let c := A*(a^u+a^v)+B
  have hd : (p:Int)∣c-(2*A+B) := by
    have he : c-(2*A+B)=A*((a^u-1)+(a^v-1)) := by unfold c; grind
    rw [he]
    exact Int.dvd_mul_of_dvd_right (Int.dvd_add (hk u) (hk v))
  refine ⟨c,coprime_of_difference hsimple hd,?_⟩
  unfold c quadratic
  grind

/-- The derived isometry supplies an index with positive parameter
    and odd exact depth for the integral quadratic readout. -/
theorem quadratic_positive_odd {p : Nat} (hp : Prime p) (hodd : p%2=1)
    {a A B C : Int} {w : Nat} (hw : 1≤w) (ha : Depth (p:Int) w (a-1))
    (hroot : (p:Int)^w∣A+B+C) (hsimple : Int.gcd (p:Int) (2*A+B)=1) :
    ∃ t e : Nat, 0<t ∧ e%2=1 ∧ Depth (p:Int) e (quadratic A B C (a^t)) := by
  obtain ⟨t,e,ht,he,hd⟩ := scaled_odd hp.1 (quadratic_isometry hp hodd hw ha hroot hsimple)
  have hdiv := quadratic_divisible ha.1 hroot t
  change Depth (p:Int) e ((p:Int)^w*(quadratic A B C (a^t)/(p:Int)^w)) at hd
  rw [Int.mul_ediv_cancel_of_dvd hdiv] at hd
  exact ⟨t,e,ht,he,hd⟩

/-- For (x-1)^2 at x=4^t, the multiplier is nonunit. The normalized
    residues at t=0 and t=1 already collide modulo 3. -/
theorem nonsimple_adverse :
    ¬ Isometry 3 (fun t => quadratic 1 (-2) 1 ((4:Int)^t)/3) := by
  intro h
  exact (by decide : ¬ (3:Int)^1∣(1:Int)-0) ((h 1 1 0).mp (by decide))

end ExpResidualLift

#print axioms ExpResidualLift.pow_difference
#print axioms ExpResidualLift.normalized_isometry
#print axioms ExpResidualLift.quadratic_isometry
#print axioms ExpResidualLift.quadratic_positive_odd
#print axioms ExpResidualLift.nonsimple_adverse
