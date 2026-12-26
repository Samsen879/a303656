module

public import A303656lean.Truncate

/-! R4 L2, second truncation. Dropping an odd depth at 3 loses
no failures because the extra valuation would have to be even. -/

@[expose] public noncomputable section

namespace AC.Local

theorem factor3_trim {k : ℕ} (hk : Even k) (A : ℤ) (x y : ℕ) :
    factor 3 (k+1) A x y = 0 ↔ factor 3 k A x y = 0 := by
  have he (r : ℕ) : factor 3 r A x y = 0 ↔ OddBelow 3 r (A - 5^y) := by
    rw [← beta_inert (by decide : 3 % 4 = 3),Int.cast_sub,Int.cast_pow,Int.cast_ofNat,
      factor_three]
  exact (he _).trans ((OddBelow.trim hk).trans (he _).symm)

variable {m : ℕ}

theorem trim_once (hm : InertMod m) (l : ℕ) {k : ℕ} (hk : Even k) (A : ℤ) :
    0 < f (2^l * 3^(k+1) * m) A ↔ 0 < f (2^l * 3^k * m) A := by
  rw [f_pos_summand,f_pos_summand]
  refine exists_congr (fun x => exists_congr (fun y => ?_))
  rw [lt_iff_le_and_ne,lt_iff_le_and_ne, and_iff_right (summand_nonneg ..),
    and_iff_right (summand_nonneg ..), Ne,Ne,eq_comm (a := 0),eq_comm (a := 0)]
  simp only [split_summand hm,mul_eq_zero,factor3_trim hk]

theorem L2_truncate_pos (hm : InertMod m) (l k : ℕ) (A : ℤ) :
    0 < f (2^l * 3^k * m) A ↔
      0 < f (2^min l 3 * 3^min k (2*((depthM m+1)/2)) * m) A := by
  rw [L2_truncate hm]
  let d := min k (2*((depthM m+1)/2))
  by_cases he : min k (depthM m+1) = d
  · rw [he]
  have hd : min k (depthM m+1) = d+1 := by dsimp only [d] at *; omega
  have hv : Even d := ⟨(depthM m+1)/2,by dsimp only [d] at *; omega⟩
  rw [hd]
  exact trim_once hm _ hv _

end AC.Local
