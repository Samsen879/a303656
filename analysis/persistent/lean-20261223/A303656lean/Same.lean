module

public import A303656lean.Ratio

/-! SHAPES (Y4). The equal-shape square includes pairs with different
top exponents in the same W. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

theorem div_projection {n : ℕ} (hn : 0 < n) (q : ℕ) (T : ℝ) :
    T / n * ((ordCompl[q] n : ℕ) : ℝ) = T / ((ordProj[q] n : ℕ) : ℝ) := by
  have h : (n:ℝ) = ((ordProj[q] n : ℕ) : ℝ) * ((ordCompl[q] n : ℕ) : ℝ) := by
    exact_mod_cast (Nat.ordProj_mul_ordCompl_eq_self n q).symm
  rw [eq_div_iff (Nat.cast_ne_zero.mpr (Nat.ordProj_pos n q).ne'),mul_assoc,
    mul_comm ((ordCompl[q] n : ℕ) : ℝ),← h,div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr hn.ne')]

theorem min_projection {s : Shape} {q : ℕ} (hs : s.a.Coprime s.b) (hq : q.Prime) :
    min ((s.t : ℝ) / ((ordProj[q] s.b : ℕ) : ℝ)) ((s.t : ℝ) / ((ordProj[q] s.a : ℕ) : ℝ)) =
      (s.t : ℝ) / (s.c q : ℝ) := by
  have h (n : ℕ) : (s.t : ℝ) / ((ordProj[q] n : ℕ) : ℝ) ≤ s.t :=
    div_le_self (by positivity) (by exact_mod_cast Nat.ordProj_pos n q)
  rw [s.c_eq,Nat.ordProj_mul q s.apos.ne' s.bpos.ne']
  by_cases ha : q ∣ s.a
  · have hb : ¬q ∣ s.b := fun h => hq.not_dvd_one (hs.gcd_eq_one ▸ Nat.dvd_gcd ha h)
    rw [Nat.factorization_eq_zero_of_not_dvd hb,pow_zero,mul_one,Nat.cast_one,
      div_one,min_eq_right (h s.a)]
  · rw [Nat.factorization_eq_zero_of_not_dvd ha,pow_zero,one_mul,Nat.cast_one,
      div_one,min_eq_left (h s.b)]

theorem same_numerator {s : Shape} {q : ℕ} (hs : s.a.Coprime s.b) (hq : q.Prime) (x y : ℕ) :
    minGcd s s q x y = (s.t : ℝ) / s.c q * x.gcd y := by
  rw [minGcd,leftCoef,rightCoef,min_self,min_self,Nat.gcd_mul_left,Nat.gcd_mul_left,
    Nat.cast_mul,Nat.cast_mul,← mul_assoc,← mul_assoc ((s.t : ℝ) / s.a),
    ← min_mul_of_nonneg _ _ (Nat.cast_nonneg _),Shape.beta,Shape.alpha,
    div_projection s.bpos,div_projection s.apos,min_projection hs hq]

theorem same_Gamma {s : Shape} {q : ℕ} (hs : s.a.Coprime s.b) (hq : q.Prime)
    {x : ℕ} (hx : 0 < x) (y : ℕ) :
    Gamma s s q x y =
      (s.t:ℝ) / (s.c q * I (s.ablow q)) * baseS (s.ablow q) (x.gcd y) := by
  rw [Gamma,same_numerator hs hq,Nat.gcd_mul_left,
    I_factor (s.ablow_pos q) (Nat.gcd_pos_of_pos_left _ hx),baseS]
  ring

def Y4 (M q : ℕ) (C : Shape → ℕ → ℝ) (s : Shape) :=
  (s.t : ℝ) / (s.c q * I (s.ablow q)) *
    ∑ d ∈ lows M q, JS (s.ablow q) d * Z (lows M q) (W M q C s) d ^ 2

theorem Y4_eq (M : ℕ) {q : ℕ} {s : Shape} (hs : s.a.Coprime s.b) (hq : q.Prime)
    (C : Shape → ℕ → ℝ) : Y4 M q C s = pairCost M q C s s := by
  have e := divisor_pair_sum (lows_closed M q) (baseS (s.ablow q)) (W M q C s) (W M q C s)
  simp only [Y4,JS,sq,← mul_assoc]
  rw [e,mul_sum,pairCost]
  refine sum_congr rfl fun x hx => ?_
  rw [mul_sum]
  refine sum_congr rfl fun y _ => ?_
  rw [same_Gamma hs hq (odd_pos (mem_lows.mp hx).1)]
  ring

theorem Y4_finite {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (c : Grid → ℝ) :
    Y4 M q (count c) s =
      ∑ A ∈ band M q s, ∑ B ∈ band M q s, c A * c B * A.core B q := by
  rw [Y4_eq _ hs.2.2 (mem_heads.mp hq).1,pairCost_eq hs hs hq]

theorem Y4_native {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (L : ℕ) :
    Y4 M q (native L) s =
      ∑ A ∈ band M q s, ∑ B ∈ band M q s, E1 L A * E1 L B * A.core B q := by
  rw [native_count,Y4_finite hs hq]

end AC.Ratio
