module

public import A303656lean.Strides

/-! R4 L2, first truncation: equality of the full profile at a fixed output. -/

@[expose] public noncomputable section

namespace AC.Local

variable {m : ℕ}

theorem reduce2 (hm : InertMod m) (l k : ℕ) (A : ℤ) :
    f (2^l * 3^k * m) A = f (2^min l 3 * 3^k * m) A := by
  let N := 3^(k-1) * periodM m
  have ho : Odd N := (by decide : Odd 3).pow.mul hm.period_odd
  have hd : 3^(k-1) ∣ N := dvd_mul_right ..
  have hd' : periodM m ∣ N := dvd_mul_left ..
  apply f_resample (fun t : ZMod (2^(l-3)) => 2*N*t.val)
  intro x y
  simp_rw [split_summand hm,factor3_stable hd,hm.shift hd',avg_mul_right,factor2_avg ho]

theorem reduce3 (hm : InertMod m) {l : ℕ} (hl : l ≤ 3) (k : ℕ) (A : ℤ) :
    f (2^l * 3^k * m) A = f (2^l * 3^min k (depthM m+1) * m) A := by
  apply f_resample (fun t : ZMod (3^(k-(depthM m+1))) => 2*periodM m*t.val)
  intro x y
  simp_rw [split_summand hm,factor2_stable hl,hm.shift (dvd_refl _),avg_mul_right,avg_mul]
  rw [depthM,factor3_avg hm.period_ne]

theorem L2_truncate (hm : InertMod m) (l k : ℕ) (A : ℤ) :
    f (2^l * 3^k * m) A =
      f (2^min l 3 * 3^min k (depthM m+1) * m) A := by
  exact (reduce2 hm l k A).trans (reduce3 hm (min_le_right l 3) k A)

end AC.Local
