module

public import A303656lean.Orbits
public import A303656lean.Coset

/-! Uniform phase from a power orbit of exactly the size of one coset. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid Function Finset

theorem red_pow {d n : ℕ} (hd : d ∣ n) (u : ZMod n) (k : ℕ) :
    red hd (u^k) = red hd u ^ k := map_pow (ZMod.castHom hd (ZMod d)) u k

theorem red_mul {d n : ℕ} (hd : d ∣ n) (u v : ZMod n) :
    red hd (u*v) = red hd u * red hd v := map_mul (ZMod.castHom hd (ZMod d)) u v

theorem cast_unit {p b : ℕ} (h : b.Coprime p) (k : ℕ) :
    IsUnit (b : ZMod (p^k)) := (ZMod.isUnit_iff_coprime ..).mpr (h.pow_right k)

theorem sizes (p k e : ℕ) : p ^ min k e * p ^ (k-e) = p^k := by
  rw [← pow_add,add_comm,Nat.sub_add_min_cancel]

theorem OrbitPeriod.shallow {p b e : ℕ} (h : OrbitPeriod p b e) {k : ℕ} (hk : k ≤ e) :
    (b : ZMod (p^k)) = 1 := by
  simpa only [pow_one] using (h k 1).mpr (by rw [Nat.sub_eq_zero_of_le hk]; simp)

variable {n d m : ℕ} [NeZero n] [NeZero d] [NeZero m]

omit [NeZero n] in
theorem orbit_inj {u b : ZMod n} (hu : IsUnit u) (ho : orderOf b = m) :
    Injective (fun t : ZMod m => u * b ^ t.val) := by
  intro s t he
  apply ZMod.val_injective m
  exact pow_injOn_Iio_orderOf (x := b)
    (show s.val < orderOf b by rw [ho]; exact s.val_lt)
    (show t.val < orderOf b by rw [ho]; exact t.val_lt) (hu.mul_left_cancel he)

theorem orbit_cover (h : d ∣ n) (hm : d * m = n)
    {u b : ZMod n} (hu : IsUnit u) (ho : orderOf b = m) (hb : red h b = 1)
    (z : ZMod n) (hz : red h z = red h u) :
    ∃ t : ZMod m, u * b ^ t.val = z := by
  refine coset_surj h (orbit_inj hu ho) ?_ (by rw [ZMod.card]; exact hm) z hz
  exact fun t => by rw [red_mul,red_pow,hb,one_pow,mul_one]

theorem orbit_beta (h : d ∣ n) (hm : d*m = n)
    {u b : ZMod n} (hu : IsUnit u) (ho : orderOf b = m) (hb : red h b = 1) (A : ZMod n) :
    avg (fun t : ZMod m => beta (A - u * b ^ t.val)) = beta (red h A - red h u) := by
  refine coset_beta h (fun _ _ he => orbit_inj hu ho (sub_right_inj.mp he))
    ?_ (by rw [ZMod.card]; exact hm)
  intro t
  rw [map_sub,red_mul,red_pow,hb,one_pow,mul_one]

theorem residual_mass (p b e : ℕ) [NeZero p] (hp : OrbitPeriod p b e)
    {k : ℕ} {u : ZMod (p^k)} (hu : IsUnit u) (A : ZMod (p^k)) :
    let h := Nat.pow_dvd_pow p (min_le_left k e)
    avg (fun t : ZMod (p^(k-e)) => beta (A - u * (b:ZMod (p^k)) ^ t.val)) =
      beta (red h A - red h u) := by
  exact orbit_beta _ (sizes p k e) hu (hp.order k)
    (by rw [red_nat]; exact hp.shallow (min_le_right ..)) A

end AC.Local
