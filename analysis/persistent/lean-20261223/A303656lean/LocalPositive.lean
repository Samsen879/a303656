module

public import A303656lean.DivisorProducts
public import A303656lean.Support
public import Mathlib.Analysis.Real.Sqrt

/-! Positivity of the two-axis Möbius coefficients in (E3). -/

@[expose] public noncomputable section

namespace AC

open Finset

theorem odd_pos {a : ℕ} (ha : Odd a) : 0 < a := by
  rw [Nat.odd_iff] at ha
  omega

theorem mixed_pos_of_prime {f : ℕ → ℝ} (hf : MultPos f) (ho : 0 < f 1)
    (hl : ∀ p : ℕ, p.Prime → ∀ i j : ℕ, 0 < mixed f (p^i) (p^j))
    {a b : ℕ} (ha : 0 < a) (hb : 0 < b) : 0 < mixed f a b := by
  induction h : a*b using Nat.strong_induction_on generalizing a b with
  | ind n ih =>
    subst n
    by_cases he : a*b = 1
    · have ha1 : a = 1 := Nat.dvd_one.mp (he ▸ dvd_mul_right a b)
      subst a
      rw [one_mul] at he
      subst b
      rwa [mixed_one,invDiv_one]
    obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd he
    have hn := Nat.mul_pos ha hb
    have h1 := Nat.ordCompl_pos p ha.ne'
    have h2 := Nat.ordCompl_pos p hb.ne'
    have hlt : ordCompl[p] a * ordCompl[p] b < a*b := by
      rw [← Nat.ordCompl_mul]
      have hg := Nat.one_lt_pow (hp.factorization_pos_of_dvd hn.ne' hd).ne' hp.one_lt
      exact (lt_mul_of_one_lt_left (Nat.ordCompl_pos p hn.ne') hg).trans_eq
        (Nat.ordProj_mul_ordCompl_eq_self ..)
    have hc : (ordProj[p] a * ordProj[p] b).Coprime (ordCompl[p] a * ordCompl[p] b) := by
      rw [← Nat.ordProj_mul p ha.ne' hb.ne',← Nat.ordCompl_mul]
      exact (Nat.coprime_ordCompl hp hn.ne').pow_left _
    have e := mixed_mult hf (Nat.ordProj_pos a p) (Nat.ordProj_pos b p) h1 h2 hc
    rw [Nat.ordProj_mul_ordCompl_eq_self,Nat.ordProj_mul_ordCompl_eq_self] at e
    rw [e]
    exact mul_pos (hl p hp _ _) (ih _ hlt h1 h2 rfl)

theorem sqrt_nat_pow (p j : ℕ) : √((p ^ j : ℕ) : ℝ) = (√(p : ℝ))^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ,Nat.cast_mul,Real.sqrt_mul (by positivity),ih,pow_succ]

theorem I_pp {p : ℕ} (hp : p.Prime) {k : ℕ} (hk : 0 < k) :
    I (p^k) = 1 / (1 - schedC p) := by
  rw [I,infl,Nat.primeFactors_prime_pow hk.ne' hp,prod_singleton]

theorem sqrt_margin {p : ℕ} (hp : p.Prime) :
    1 < (1 - schedC p) * √(p : ℝ) := by
  rw [← div_lt_iff₀' (gap_pos (validC p).2),Real.lt_sqrt
    (one_div_pos.mpr (gap_pos (validC p).2)).le]
  have h := hp.two_le
  unfold schedC
  split
  · have hl : (2 : ℝ) ≤ p := by exact_mod_cast h
    linarith
  · have hl : (32 : ℝ) ≤ p := by exact_mod_cast (show 32 ≤ p by omega)
    linarith

namespace Positive

def base (n : ℕ) := √(n : ℝ) / I n
def b (d e : ℕ) := mixed base d e

@[simp] theorem base_one : base 1 = 1 := by simp [base]

theorem base_mult : MultPos base := by
  intro m n hm hn hc
  rw [base,base,base,Nat.cast_mul,Real.sqrt_mul (by positivity),I_mul hm.ne' hn.ne' hc]
  ring

theorem base_pp {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 0 < i) :
    base (p^i) = (1 - schedC p) * (√(p : ℝ))^i := by
  rw [base,I_pp hp hi,sqrt_nat_pow,div_div_eq_mul_div,div_one,mul_comm]

theorem b_axis {p : ℕ} (hp : p.Prime) (i : ℕ) :
    0 < b (p^i) 1 := by
  rw [b,mixed_one]
  have h : 1 < √(p : ℝ) := (Real.lt_sqrt zero_le_one).mpr
    (by simpa using (show (1 : ℝ) < p by exact_mod_cast hp.one_lt))
  cases i with
  | zero => simp
  | succ i =>
    rw [invDiv_pp _ hp,base_pp hp (Nat.succ_pos i)]
    by_cases hi : i = 0
    · subst i
      simp only [pow_zero,base_one,pow_one,sub_pos]
      exact sqrt_margin hp
    rw [base_pp hp (Nat.pos_of_ne_zero hi),sub_pos,pow_succ]
    exact mul_lt_mul_of_pos_left (lt_mul_of_one_lt_right (by positivity) h)
      (gap_pos (validC p).2)

theorem b_corner {p : ℕ} (hp : p.Prime) (i j : ℕ) :
    b (p^(i+1)) (p^(j+1)) =
      (1-schedC p) * (√(p : ℝ))^(i+j) * (√(p : ℝ)-1)^2 +
      (if i+j = 0 then schedC p else 0) := by
  rw [b,mixed_pp _ hp,base_pp hp (by omega : 0 < i+j+2),base_pp hp (by omega : 0 < i+j+1)]
  by_cases h : i+j = 0
  · rw [h,ite_eq_left rfl,pow_zero,pow_zero,base_one]
    ring
  rw [ite_eq_right h,base_pp hp (Nat.pos_of_ne_zero h),pow_add _ (i+j),pow_add _ (i+j)]
  ring

theorem b_local {p : ℕ} (hp : p.Prime) (i j : ℕ) :
    0 < b (p^i) (p^j) := by
  cases j with
  | zero => rw [pow_zero]; exact b_axis hp i
  | succ j =>
    cases i with
    | zero =>
      rw [pow_zero,b,mixed_comm]
      exact b_axis hp _
    | succ i =>
      have h : 1 < √(p : ℝ) := (Real.lt_sqrt zero_le_one).mpr
        (by simpa using (show (1 : ℝ) < p by exact_mod_cast hp.one_lt))
      rw [b_corner hp]
      apply add_pos_of_pos_of_nonneg
      · exact mul_pos (mul_pos (gap_pos (validC p).2) (by positivity))
          (pow_pos (sub_pos.mpr h) _)
      · split
        · exact (validC p).1.le
        · exact le_rfl

theorem b_pos {d e : ℕ} (hd : 0 < d) (he : 0 < e) :
    0 < ∑ a ∈ d.divisors, ∑ t ∈ e.divisors, mu (d/a) * mu (e/t) * (√((a*t : ℕ) : ℝ) / I (a*t)) := by
  exact mixed_pos_of_prime base_mult (by simp) (fun _ hp => b_local hp) hd he

end Positive

end AC
