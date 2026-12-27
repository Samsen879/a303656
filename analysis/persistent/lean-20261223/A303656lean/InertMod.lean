module

public import A303656lean.StepPeriod

/-! The odd modulus in R4 L2 can have arbitrary positive powers
of the inert primes. Its period for a shift of the half-exponent
is still odd. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset Grid

def InertMod (m : ℕ) := m ≠ 0 ∧ ∀ p ∈ m.primeFactors, Inert p

def periodM (m : ℕ) := orderOf (25 : ZMod m)
def depthM (m : ℕ) := (periodM m).factorization 3

def powerBound (p k : ℕ) := p^(k-1) * ((p-1)/2)

theorem powerBound_odd (p : IP) (k : ℕ) : Odd (powerBound p.val k) := by
  have h := p.ge_seven
  exact (p.prime.odd_of_ne_two (by omega)).pow.mul p.half_odd

theorem powerBound_period (p : IP) {k : ℕ} (hk : 0 < k) :
    (25 : ZMod (p.val^k))^(powerBound p.val k) = 1 := by
  have h := p.ge_seven
  have hc : Nat.Coprime 5 p.val := (p.prime.coprime_iff_not_dvd.mpr
    (Nat.not_dvd_of_pos_of_lt (by decide) (by omega))).symm
  have he := (ZMod.natCast_eq_natCast_iff ..).mpr
    (Nat.ModEq.pow_totient (hc.pow_right k))
  rw [Nat.cast_pow,Nat.cast_one,Nat.cast_ofNat,Nat.totient_prime_pow p.prime hk] at he
  rw [show (25 : ZMod (p.val^k)) = 5^2 by norm_num,← pow_mul,powerBound,← mul_assoc,
    mul_comm 2,mul_assoc,p.two_half]
  exact he

theorem primary_ext {m : ℕ} (hm : m ≠ 0) {x y : ZMod m}
    (h : ∀ p ∈ m.primeFactors, red (Nat.ordProj_dvd m p) x = red (Nat.ordProj_dvd m p) y) :
    x = y := by
  let M : Grid := ⟨m,m,by omega,by omega⟩
  have e : M.primes = m.primeFactors := by rw [M.primes_eq]; exact union_self _
  have g : (x,x) = (y,y) := by
    apply M.crt.injective
    funext j
    have hj := h j.val (e ▸ j.property)
    exact Prod.ext hj hj
  exact congrArg Prod.fst g

variable {m : ℕ}

theorem InertMod.coprime (hm : InertMod m) {p : ℕ} (hp : p.Prime) (h : p ≤ 5) :
    Nat.Coprime p m := by
  rw [hp.coprime_iff_not_dvd]
  intro he
  have h₇ := IP.ge_seven ⟨p,hm.2 p (Nat.mem_primeFactors.mpr ⟨hp,he,hm.1⟩)⟩
  exact absurd h (Nat.not_le_of_gt (show p > 5 from lt_of_lt_of_le (by decide) h₇))

theorem InertMod.period_odd (hm : InertMod m) : Odd (periodM m) := by
  let w := fun p => powerBound p (m.factorization p)
  let N := ∏ p ∈ m.primeFactors, w p
  have hN : Odd N := Nat.coprime_two_left.mp <|
    Nat.Coprime.prod_right (fun p hp => Nat.coprime_two_left.mpr
      (powerBound_odd ⟨p,hm.2 p hp⟩ _))
  apply hN.of_dvd_nat
  rw [periodM,orderOf_dvd_iff_pow_eq_one]
  apply primary_ext hm.1
  intro p hp
  have hk := (Nat.prime_of_mem_primeFactors hp).factorization_pos_of_dvd hm.1
    (Nat.dvd_of_mem_primeFactors hp)
  have hd : w p ∣ N := dvd_prod_of_mem _ hp
  change ZMod.castHom (Nat.ordProj_dvd m p) _ _ = ZMod.castHom (Nat.ordProj_dvd m p) _ _
  rw [map_pow,map_ofNat,map_one,← orderOf_dvd_iff_pow_eq_one]
  exact dvd_trans (orderOf_dvd_iff_pow_eq_one.mpr (powerBound_period ⟨p,hm.2 p hp⟩ hk)) hd

theorem InertMod.period_ne (hm : InertMod m) : periodM m ≠ 0 := by
  obtain ⟨n,hn⟩ := hm.period_odd
  omega

theorem InertMod.shift (hm : InertMod m) {N : ℕ} (hd : periodM m ∣ N)
    (A : ℤ) (x y t : ℕ) :
    summand m A x (y + 2*N*t) = summand m A x y := by
  refine prod_congr rfl (fun p hp => ?_)
  have e := shift5_red (Nat.ordProj_dvd m p)
    (orderOf_dvd_iff_pow_eq_one.mp hd) y t
  let P : IP := ⟨p,hm.2 p hp⟩
  rw [factor_inert P,factor_inert P,e]

end AC.Local
