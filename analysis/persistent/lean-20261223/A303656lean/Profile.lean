module

public import A303656lean.ThreeProportion
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! A finite version of src/model.py. Each base has its own lcm period.
Both exponents are shared across all prime-power components. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset Grid

def term (p k b x : ℕ) : ZMod (p^k) :=
  if p ∣ b then 0 else (b : ZMod (p^k)) ^ x

def termPeriod (p k b : ℕ) : ℕ :=
  if p ∣ b then 1 else orderOf (b : ZMod (p^k))

def axis (q b : ℕ) : ℕ :=
  q.primeFactors.lcm fun p => termPeriod p (q.factorization p) b

theorem termPeriod_pos {p : ℕ} (hp : p.Prime) (k b : ℕ) : 0 < termPeriod p k b := by
  have : NeZero p := ⟨hp.ne_zero⟩
  unfold termPeriod
  split
  · exact Nat.one_pos
  next h => exact (cast_unit (hp.coprime_iff_not_dvd.mpr h).symm k).isOfFinOrder.orderOf_pos

instance (q b : ℕ) : NeZero (axis q b) :=
  ⟨lcm_ne_zero_iff.mpr fun _ hp =>
    (termPeriod_pos (Nat.mem_primeFactors.mp hp).1 _ _).ne'⟩

theorem term_congr {p q b x y : ℕ} (hp : p ∈ q.primeFactors)
    (he : x ≡ y [MOD axis q b]) :
    term p (q.factorization p) b x = term p (q.factorization p) b y := by
  have hd : termPeriod p (q.factorization p) b ∣ axis q b := dvd_lcm hp
  unfold term
  by_cases h : p ∣ b
  · simp only [ite_eq_left h]
  simp only [termPeriod,ite_eq_right h] at hd ⊢
  exact pow_eq_pow_of_modEq (he.of_dvd hd) (pow_orderOf_eq_one _)

def factor (p k : ℕ) (A : ℤ) (x y : ℕ) : ℝ :=
  beta ((A : ZMod (p^k)) - term p k 3 x - term p k 5 y)

def summand (q : ℕ) (A : ℤ) (x y : ℕ) : ℝ :=
  ∏ p ∈ q.primeFactors, factor p (q.factorization p) A x y

def F (q : ℕ) (A : ℤ) : ℝ :=
  avg (fun x : ZMod (axis q 3) =>
    avg (fun y : ZMod (axis q 5) => summand q A x.val y.val))

def f (q : ℕ) (A : ℤ) : ℝ := Real.pi * F q A

def LP : Prop := ∀ q : ℕ, 0 < q → ∀ A : ZMod q, 0 < f q A.val

theorem summand_nonneg (q : ℕ) (A : ℤ) (x y : ℕ) : 0 ≤ summand q A x y :=
  prod_nonneg (fun _ _ => beta_nonneg _)

theorem f_nonneg (q : ℕ) (A : ℤ) : 0 ≤ f q A :=
  mul_nonneg Real.pi_pos.le (avg_nonneg fun _ => avg_nonneg fun _ => summand_nonneg ..)

theorem summand_periodic {q x x' y y' : ℕ} (A : ℤ)
    (hx : x ≡ x' [MOD axis q 3]) (hy : y ≡ y' [MOD axis q 5]) :
    summand q A x y = summand q A x' y' := by
  refine prod_congr rfl (fun p hp => ?_)
  rw [factor,factor,term_congr hp hx,term_congr hp hy]

theorem f_congr {q : ℕ} {A B : ℤ} (h : (A : ZMod q) = B) :
    f q A = f q B := by
  unfold f F
  congr 1
  apply avg_congr
  intro x
  apply avg_congr
  intro y
  refine prod_congr rfl (fun p _ => ?_)
  have he := congrArg (red (Nat.ordProj_dvd q p)) h
  rw [red_int,red_int] at he
  rw [factor,factor,he]

theorem LP_iff : LP ↔ ∀ q : ℕ, 0 < q → ∀ A : ℤ, 0 < f q A := by
  refine ⟨fun h q hq A => ?_,fun h q hq A => h q hq A.val⟩
  have : NeZero q := ⟨hq.ne'⟩
  have he : (((A:ZMod q).val:ℤ) : ZMod q) = (A:ZMod q) := by
    rw [Int.cast_natCast,ZMod.natCast_zmod_val]
  rw [← f_congr he]
  exact h q hq _

theorem summand_pos_iff (q : ℕ) (A : ℤ) (x y : ℕ) :
    0 < summand q A x y ↔ ∀ p ∈ q.primeFactors, 0 < factor p (q.factorization p) A x y := by
  refine ⟨fun h p hp => ?_,fun h => prod_pos h⟩
  have hn := prod_ne_zero_iff.mp (show summand q A x y ≠ 0 from h.ne') p hp
  exact lt_of_le_of_ne (beta_nonneg _) (Ne.symm hn)

theorem f_pos_summand (q : ℕ) (A : ℤ) :
    0 < f q A ↔ ∃ x y : ℕ, 0 < summand q A x y := by
  rw [f,mul_pos_iff_of_pos_left Real.pi_pos,F,
    avg_pos_iff (fun _ => avg_nonneg fun _ => summand_nonneg ..)]
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨y,hy⟩ := (avg_pos_iff (fun _ => summand_nonneg ..)).mp hx
    exact ⟨x.val,y.val,hy⟩
  · rintro ⟨x,y,h⟩
    refine ⟨x,(avg_pos_iff (fun _ => summand_nonneg ..)).mpr ⟨y,?_⟩⟩
    rw [ZMod.val_natCast,ZMod.val_natCast,
      summand_periodic A (Nat.mod_modEq x _) (Nat.mod_modEq y _)]
    exact h

theorem f_pos_iff (q : ℕ) (A : ℤ) :
    0 < f q A ↔ ∃ x y : ℕ, ∀ p ∈ q.primeFactors, 0 < factor p (q.factorization p) A x y := by
  simp only [f_pos_summand,summand_pos_iff]

end AC.Local
