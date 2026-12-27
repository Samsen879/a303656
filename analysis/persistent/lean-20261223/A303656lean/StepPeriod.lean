module

public import A303656lean.ProfileAverage
public import A303656lean.ProfileProduct

/-! Uniform resampling along a progression with a prescribed stride. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid

theorem OrbitPeriod.step {p b e N : ℕ} (o : OrbitPeriod p b e) (hp : p.Prime)
    (hn : N ≠ 0) : OrbitPeriod p (b^N) (e + N.factorization p) := by
  intro k a
  rw [Nat.cast_pow,← pow_mul,o]
  by_cases ha : a = 0
  · simp [ha]
  rw [hp.pow_dvd_iff_le_factorization (mul_ne_zero hn ha),
    hp.pow_dvd_iff_le_factorization ha,Nat.factorization_mul hn ha,add_apply]
  omega

theorem shift5_avg {p k u N : ℕ} [NeZero p] (hp : p.Prime)
    (hu : Nat.Coprime 5 p) (ho : OrbitPeriod p 25 u) (hn : N ≠ 0)
    (B : ZMod (p^k)) (y : ℕ) :
    let e := u + N.factorization p
    let h := Nat.pow_dvd_pow p (min_le_left k e)
    avg (fun t : ZMod (p^(k-e)) => beta (B - 5^(y + 2*N*t.val))) =
      beta (red h B - 5^y) := by
  dsimp only
  have h5 : IsUnit ((5:ZMod (p^k))^y) := (cast_unit hu k).pow _
  have he := residual_mass p (25^N) _ (ho.step hp hn) h5 B
  dsimp only at he
  have e (a : ℕ) : (5:ZMod (p^k))^(y+2*N*a) =
      5^y * (((25^N:ℕ) : ZMod (p^k)))^a := by
    rw [pow_add,pow_mul,pow_mul,Nat.cast_pow]
    norm_num
  simp_rw [e]
  rw [he,red_pow,show (5:ZMod (p^k)) = ((5:ℕ):ZMod (p^k)) from rfl,red_nat]
  rfl

theorem shift5_eq {n N : ℕ} (ho : (25:ZMod n)^N = 1) (y t : ℕ) :
    (5:ZMod n)^(y+2*N*t) = 5^y := by
  rw [pow_add,pow_mul,pow_mul,show (5:ZMod n)^2 = 25 by norm_num,ho,one_pow,mul_one]

theorem shift5_red {n N d : ℕ} (hd : d ∣ n) (ho : (25:ZMod n)^N = 1) (y t : ℕ) :
    (5:ZMod d)^(y+2*N*t) = 5^y := by
  have he := congrArg (ZMod.castHom hd (ZMod d)) (shift5_eq ho y t)
  simp only [map_pow,map_ofNat] at he
  exact he

end AC.Local
