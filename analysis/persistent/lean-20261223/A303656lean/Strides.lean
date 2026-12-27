module

public import A303656lean.InertMod

/-! The two shifts needed for fixed-output truncation. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid

theorem shift5_at {p k u N e : ℕ} [NeZero p] (hp : p.Prime)
    (hu : Nat.Coprime 5 p) (ho : OrbitPeriod p 25 u) (hn : N ≠ 0)
    (he : e = u + N.factorization p) (B : ZMod (p^k)) (y : ℕ) :
    avg (fun t : ZMod (p^(k-e)) => beta (B - 5^(y + 2*N*t.val))) =
      beta (red (Nat.pow_dvd_pow p (min_le_left k e)) B - 5^y) := by
  subst e
  exact shift5_avg hp hu ho hn B y

theorem factor2_avg {N : ℕ} (ho : Odd N) (l : ℕ) (A : ℤ) (x y : ℕ) :
    avg (fun t : ZMod (2^(l-3)) => factor 2 l A x (y + 2*N*t.val)) =
      factor 2 (min l 3) A x y := by
  have hn : N ≠ 0 := by obtain ⟨i,hi⟩ := ho; omega
  have hv := Nat.factorization_eq_zero_of_not_dvd
    (Nat.prime_two.coprime_iff_not_dvd.mp (Nat.coprime_two_left.mpr ho))
  have h := shift5_at Nat.prime_two (by decide) period25_two hn (e := 3) (by rw [hv,add_zero])
    ((A:ZMod (2^l)) - 3^x) y
  simp only [map_sub,red_int,red_pow] at h
  simp only [factor_two]
  refine h.trans ?_
  rw [show (3:ZMod (2^l)) = ((3:ℕ):ZMod (2^l)) from rfl,red_nat]
  rfl

theorem factor3_avg {N : ℕ} (hn : N ≠ 0) (k : ℕ) (A : ℤ) (x y : ℕ) :
    avg (fun t : ZMod (3^(k-(N.factorization 3+1))) =>
      factor 3 k A x (y + 2*N*t.val)) =
      factor 3 (min k (N.factorization 3+1)) A x y := by
  have h := shift5_at (by decide : Nat.Prime 3) (by decide) period25_three hn
    (e := N.factorization 3 + 1) (add_comm ..)
    (A:ZMod (3^k)) y
  simp only [red_int] at h
  simp only [factor_three]
  exact h

theorem factor2_stable {l : ℕ} (hl : l ≤ 3) (N t : ℕ) (A : ℤ) (x y : ℕ) :
    factor 2 l A x (y + 2*N*t) = factor 2 l A x y := by
  have h : (25:ZMod (2^l)) = 1 := period25_two.shallow hl
  rw [factor_two,factor_two,shift5_eq (by rw [h,one_pow] : (25:ZMod (2^l))^N = 1) y t]

theorem factor3_stable {N k : ℕ} (hd : 3^(k-1) ∣ N) (t : ℕ) (A : ℤ) (x y : ℕ) :
    factor 3 k A x (y + 2*N*t) = factor 3 k A x y := by
  have h : (25:ZMod (3^k))^N = 1 := (period25_three k N).mpr hd
  rw [factor_three,factor_three,shift5_eq h y t]

theorem split_summand {m : ℕ} (hm : InertMod m) (l k : ℕ) (A : ℤ) (x y : ℕ) :
    summand (2^l * 3^k * m) A x y =
      factor 2 l A x y * factor 3 k A x y * summand m A x y := by
  have hc : Nat.Coprime (2^l * 3^k) m :=
    ((hm.coprime Nat.prime_two (by decide)).pow_left _).mul_left
      ((hm.coprime (by decide : Nat.Prime 3) (by decide)).pow_left _)
  rw [summand_mul (by positivity) hm.1 hc,
    summand_mul (by positivity) (by positivity) ((by decide : Nat.Coprime 2 3).pow _ _),
    summand_pow Nat.prime_two,summand_pow (by decide)]

end AC.Local
