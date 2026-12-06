import Std

namespace NativePhase3676

theorem mod_mul {m a b c d : Int} (h1 : a%m=c%m) (h2 : b%m=d%m) :
    (a*b)%m=(c*d)%m := by
  rw [Int.mul_emod a b,Int.mul_emod c d,h1,h2]

theorem pow_congr {m a b : Int} (h : a%m=b%m) (n : Nat) :
    (a^n)%m=(b^n)%m := by
  induction n with
  | zero => simp only [Int.pow_zero]
  | succ n ih =>
    rw [Int.pow_succ,Int.pow_succ]
    exact mod_mul ih h

/-- The binary modular exponent evaluator is exact for the stated
    bit-length bound, with no field or prime assumptions. -/
def modPow (m a : Int) : Nat → Nat → Int
  | 0,_ => 1%m
  | fuel+1,n =>
    let u := modPow m a fuel (n/2)
    let sq := (u*u)%m
    if n%2=0 then sq else (sq*a)%m

theorem modPow_correct (m a : Int) (fuel n : Nat) (hn : n<2^fuel) :
    modPow m a fuel n=(a^n)%m := by
  induction fuel generalizing n with
  | zero =>
    have hz : n=0 := by simp only [Nat.pow_zero] at hn; omega
    subst n
    simp only [modPow,Int.pow_zero]
  | succ fuel ih =>
    have hcut : n/2<2^fuel := by rw [Nat.pow_succ] at hn; omega
    have hu := ih (n/2) hcut
    have hu' : (modPow m a fuel (n/2))%m=(a^(n/2))%m := by
      rw [hu,Int.emod_emod]
    have hs : (modPow m a fuel (n/2)*modPow m a fuel (n/2))%m =
        (a^(n/2+n/2))%m := by
      rw [Int.pow_add]
      exact mod_mul hu' hu'
    rw [modPow]
    by_cases hz : n%2=0
    · rw [if_pos hz,hs,show n/2+n/2=n by omega]
    · rw [if_neg hz,hs]
      have hpoly := mod_mul (m:=m)
        (Int.emod_emod (a^(n/2+n/2)) m) (show a%m=a%m from rfl)
      rw [← Int.pow_succ,show (n/2+n/2).succ=n by omega] at hpoly
      exact hpoly

theorem pow_reduce {m a : Int} {d : Nat} (hd : (a^d)%m=1%m) (n : Nat) :
    (a^n)%m=(a^(n%d))%m := by
  have h := pow_congr hd (n/d)
  rw [← Int.pow_mul,Int.one_pow] at h
  have q := mod_mul (show (a^(n%d))%m=(a^(n%d))%m from rfl) h
  rw [← Int.pow_add,Nat.mod_add_div,Int.mul_one] at q
  exact q


end NativePhase3676
