import ClockTower
import OddValuation

open MovingOffset.ClockLift

namespace MovingOffset.CoupledClocks

theorem exactOfResidue (p e : Nat) (hp : 1<p) (F a : Int)
    (h : Congruent ((p : Int)^(e+1)) F ((p : Int)^e*a))
    (hu : ¬ (p : Int) ∣ a) : ExactPower p e F := by
  apply (exactPower_congr p e h).mpr
  exact (exactPower_iff_factor p e hp _).mpr ⟨a,rfl,hu⟩

/-- An affine first digit and a second clock frozen on the zero digit
cover all addresses with exact declared caps. -/
theorem cover (F : Nat → Int) (p q e f : Nat) (c inv a : Int)
    (hp : 1<p) (hq : 1<q) (hc : Congruent (p : Int) (c*inv) 1)
    (ha : ¬ (q : Int) ∣ a)
    (affine : ∀ t, Congruent ((p : Int)^(e+1)) (F t) ((p : Int)^e*(c*(t : Int))))
    (freeze : ∀ k, Congruent ((q : Int)^(f+1)) (F (p*k)) ((q : Int)^f*a))
    (t : Nat) :
    (t%p≠0 → ExactPower p e (F t)) ∧ (t%p=0 → ExactPower q f (F t)) := by
  constructor
  · intro ht
    apply exactOfResidue p e hp (F t) (c*(t : Int)) (affine t)
    intro h
    have hh : (p : Int) ∣ inv*(c*(t : Int)) := Int.dvd_mul_of_dvd_right h
    rw [show inv*(c*(t : Int))=(c*inv)*(t : Int) by grind only] at hh
    have hx := hc.mul (Congruent.refl (p : Int) (t : Int))
    rw [Int.one_mul] at hx
    have hv := (hx.dvd_iff.mp hh)
    exact ht (Nat.mod_eq_zero_of_dvd (Int.natCast_dvd_natCast.mp hv))
  · intro ht
    have he : t=p*(t/p) := by
      have hd := Nat.mod_add_div t p
      rw [ht,Nat.zero_add] at hd
      exact hd.symm
    rw [he]
    exact exactOfResidue q f hq _ a (freeze _) ha

/-- A unit scalar preserves an exact p-power cap. -/
theorem exactPower_unitScale (p e : Nat) (F c : Int) (hc : Int.gcd (p : Int) c=1) :
    ExactPower p e (c*F) ↔ ExactPower p e F := by
  have step (k : Nat) : ((p : Int)^k ∣ c*F) ↔ ((p : Int)^k ∣ F) := by
    have hg : Int.gcd ((p : Int)^k) c=1 := Int.gcd_pow_left_of_gcd_eq_one hc
    have h := Int.dvd_gcd_mul_iff_dvd_mul (k := (p : Int)^k) (n := c) (m := F)
    simpa [hg] using h.symm
  unfold ExactPower
  rw [step,step]

end MovingOffset.CoupledClocks
