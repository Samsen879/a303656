module

public import A303656lean.SplitKernel

/-! SHAPES (Y3) and (Y4). Both coefficients are computed by the same
one-variable Möbius transform, with a different prime exclusion set. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset

def outsideI (S n : ℕ) := infl schedC (n.primeFactors \ S.primeFactors)
def slope (S p : ℕ) : ℝ := if p ∈ S.primeFactors then 1 else 1 - schedC p

def baseS (S n : ℕ) := (n : ℝ) / outsideI S n
def JS (S : ℕ) := invDiv (baseS S)
def J := invDiv (fun l : ℕ => (l : ℝ) / I l)

theorem outsideI_pos (S n : ℕ) : 0 < outsideI S n := infl_pos validC _

theorem I_factor {S n : ℕ} (hs : 0 < S) (hn : 0 < n) :
    I (S*n) = I S * outsideI S n := by
  simp only [I,outsideI,infl,Nat.primeFactors_mul hs.ne' hn.ne']
  rw [mul_comm]
  exact prod_sdiff (subset_union_left (s₂ := n.primeFactors)) |>.symm.trans (by
    rw [union_sdiff_left])

theorem baseS_mult (S : ℕ) : MultPos (baseS S) := by
  intro m n hm hn hc
  have d := hc.disjoint_primeFactors.mono
    (sdiff_subset (t := S.primeFactors)) (sdiff_subset (t := S.primeFactors))
  simp only [baseS,outsideI,infl,Nat.cast_mul,Nat.primeFactors_mul hm.ne' hn.ne',
    union_sdiff_distrib,prod_union d]
  ring

theorem JS_mult (S : ℕ) : MultPos (JS S) := by
  exact invDiv_mult (baseS_mult S)

@[simp] theorem baseS_one (S : ℕ) : baseS S 1 = 1 := by simp [baseS,outsideI,infl]
@[simp] theorem JS_one (S : ℕ) : JS S 1 = 1 := by simp [JS]

theorem slope_pos (S p : ℕ) : 0 < slope S p := by
  rw [slope]
  split
  · exact zero_lt_one
  · exact gap_pos (validC p).2

theorem slope_gt (S : ℕ) {p : ℕ} (hp : p.Prime) :
    1 < slope S p * p := by
  have h : (2 : ℝ) ≤ p := by exact_mod_cast hp.two_le
  rw [slope]
  split
  · linarith
  · rw [schedC]
    split
    · linarith
    · have h' : (32 : ℝ) ≤ p := by exact_mod_cast (show 32 ≤ p by omega)
      linarith

theorem baseS_pp (S : ℕ) {p j : ℕ} (hp : p.Prime) (hj : 0 < j) :
    baseS S (p^j) = slope S p * (p:ℝ)^j := by
  rw [baseS,outsideI,Nat.primeFactors_prime_pow hj.ne' hp,Nat.cast_pow,slope]
  split
  next h =>
    have he : ({p} : Finset ℕ) \ S.primeFactors = ∅ :=
      sdiff_eq_empty_iff_subset.mpr (singleton_subset_iff.mpr h)
    simp [he,infl]
  next h =>
    have he : ({p} : Finset ℕ) \ S.primeFactors = {p} := by
      ext i
      simp only [mem_sdiff,mem_singleton]
      exact ⟨And.left,fun e => ⟨e,e.symm ▸ h⟩⟩
    simp only [he,infl,prod_singleton,div_div_eq_mul_div,div_one,mul_comm]

theorem JS_prime (S : ℕ) {p : ℕ} (hp : p.Prime) :
    JS S p = slope S p * p - 1 := by
  have h := invDiv_pp (baseS S) hp 0
  rw [baseS_pp S hp (by decide : 0 < 0+1),pow_zero,baseS_one,pow_one,pow_one] at h
  exact h

theorem JS_pow (S : ℕ) {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 0 < i) :
    JS S (p^(i+1)) = slope S p * ((p:ℝ)^(i+1) - (p:ℝ)^i) := by
  rw [JS,invDiv_pp _ hp,baseS_pp _ hp (Nat.succ_pos _),baseS_pp _ hp hi,mul_sub]

theorem JS_euler {p S : ℕ} (hp : p ∈ S.primeFactors) (i : ℕ) :
    JS S (p^(i+1)) = ((p^(i+1)).totient : ℝ) := by
  have h := Nat.prime_of_mem_primeFactors hp
  rw [Nat.totient_prime_pow h (Nat.succ_pos i),Nat.succ_sub_one,Nat.cast_mul,
    Nat.cast_sub (Nat.one_le_of_lt h.one_lt),Nat.cast_pow,Nat.cast_one]
  cases i with
  | zero => rw [pow_one,JS_prime _ h,slope,ite_eq_left hp]; ring
  | succ i =>
    rw [JS_pow _ h (Nat.succ_pos i),slope,ite_eq_left hp]
    simp only [pow_succ]
    ring

theorem JS_pos (S : ℕ) {d : ℕ} (hd : 0 < d) : 0 < JS S d := by
  induction d using Nat.recOnPosPrimePosCoprime with
  | zero => omega
  | one => simp
  | coprime a b ha hb hc ih₁ ih₂ =>
    have ha' := zero_lt_one.trans ha
    have hb' := zero_lt_one.trans hb
    rw [JS_mult S ha' hb' hc]
    exact mul_pos (ih₁ ha') (ih₂ hb')
  | prime_pow p i hp hi =>
    cases i with
    | zero => omega
    | succ i =>
      cases i with
      | zero => rw [pow_one,JS_prime _ hp]; exact sub_pos.mpr (slope_gt _ hp)
      | succ i =>
        rw [JS_pow _ hp (Nat.succ_pos _),pow_succ _ (i+1)]
        have hp' : (1 : ℝ) < p := by exact_mod_cast hp.one_lt
        exact mul_pos (slope_pos ..) (sub_pos.mpr (lt_mul_of_one_lt_right (by positivity) hp'))

theorem J_eq_JS_one : J = JS 1 := by
  apply congrArg invDiv
  funext n
  simp [baseS,outsideI,I]

theorem J_mult : MultPos J := by rw [J_eq_JS_one]; exact JS_mult 1

theorem J_local {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 0 < i) :
    J 1 = 1 ∧ J p = (1-schedC p) * p - 1 ∧
      J (p^(i+1)) = (1-schedC p) * ((p:ℝ)^(i+1) - (p:ℝ)^i) := by
  simp [J_eq_JS_one,JS_prime _ hp,JS_pow _ hp hi,slope]

theorem J_pos {d : ℕ} (hd : 0 < d) :
    0 < ∑ l ∈ d.divisors, mu (d/l) * ((l:ℝ) / I l) := by
  change 0 < J d
  rw [J_eq_JS_one]
  exact JS_pos _ hd

end AC.Ratio
