module

public import A303656lean.Shape

/-! Coordinates of a reduced shape above and below the top prime. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

namespace Shape

def alpha (s : Shape) (q : ℕ) := ordCompl[q] s.a
def beta (s : Shape) (q : ℕ) := ordCompl[q] s.b
def ablow (s : Shape) (q : ℕ) := s.alpha q * s.beta q
def c (s : Shape) (q : ℕ) := (s.a*s.b) / s.ablow q

variable (s : Shape) (q : ℕ)

theorem alpha_pos : 0 < s.alpha q := Nat.ordCompl_pos q s.apos.ne'
theorem beta_pos : 0 < s.beta q := Nat.ordCompl_pos q s.bpos.ne'
theorem ablow_pos : 0 < s.ablow q := Nat.mul_pos (s.alpha_pos q) (s.beta_pos q)

theorem ablow_eq : s.ablow q = ordCompl[q] (s.a*s.b) := (Nat.ordCompl_mul ..).symm

theorem c_eq : s.c q = ordProj[q] (s.a*s.b) := by
  rw [c,ablow_eq]
  exact Nat.div_eq_of_eq_mul_left (Nat.ordCompl_pos q (Nat.mul_pos s.apos s.bpos).ne')
    (Nat.ordProj_mul_ordCompl_eq_self ..).symm

theorem c_pos : 0 < s.c q := by rw [c_eq]; exact Nat.ordProj_pos ..

end Shape

namespace Grid

def rest (A : Grid) (q : ℕ) := ordCompl[q] A.n
def exponent (A : Grid) (q : ℕ) := A.n.factorization q

variable (A : Grid) (q : ℕ)

theorem rest_pos : 0 < A.rest q := Nat.ordCompl_pos q A.npos.ne'

theorem n_decomp : q ^ A.exponent q * A.rest q = A.n :=
  Nat.ordProj_mul_ordCompl_eq_self ..

theorem shape_hlow : (A.low q).h = A.shape.beta q * A.rest q := by
  change ordCompl[q] A.h = ordCompl[q] A.shape.b * ordCompl[q] A.n
  rw [← Nat.ordCompl_mul,shape_mul_h]

theorem shape_glow : (A.low q).g = A.shape.alpha q * A.rest q := by
  change ordCompl[q] A.g = ordCompl[q] A.shape.a * ordCompl[q] A.n
  rw [← Nat.ordCompl_mul,shape_mul_g]

theorem shape_rem : A.remD q = A.shape.ablow q * A.rest q := by
  rw [remD_eq,shape_D,Nat.ordCompl_mul,Shape.ablow_eq]
  rfl

theorem shape_L {q : ℕ} (hq : q.Prime) :
    (A.primary q).H = A.shape.c q * q ^ A.exponent q := by
  rw [primary_H _ hq,shape_D,Nat.ordProj_mul q
    (Nat.mul_pos A.shape.apos A.shape.bpos).ne' A.npos.ne',Shape.c_eq]
  rfl

theorem shape_axes {q : ℕ} (hq : q.Prime) :
    A.H = A.shape.t * q ^ A.exponent q * A.rest q ∧
    (A.primary q).H = A.shape.c q * q ^ A.exponent q ∧
    (A.low q).h = A.shape.beta q * A.rest q ∧
    (A.low q).g = A.shape.alpha q * A.rest q ∧
    A.remD q = A.shape.alpha q * A.shape.beta q * A.rest q := by
  exact ⟨by rw [shape_H,mul_assoc,n_decomp],A.shape_L hq,A.shape_hlow q,A.shape_glow q,
    A.shape_rem q⟩

theorem H_div_h_shape : (A.H : ℝ) / A.h = (A.shape.t : ℝ) / A.shape.b := by
  have h : (A.h : ℝ) = (A.shape.b : ℝ) * A.n := by exact_mod_cast A.shape_mul_h.symm
  rw [h,shape_H,Nat.cast_mul,mul_div_mul_right _ _ (Nat.cast_ne_zero.mpr A.npos.ne')]

theorem H_div_g_shape : (A.H : ℝ) / A.g = (A.shape.t : ℝ) / A.shape.a := by
  have h : (A.g : ℝ) = (A.shape.a : ℝ) * A.n := by exact_mod_cast A.shape_mul_g.symm
  rw [h,shape_H,Nat.cast_mul,mul_div_mul_right _ _ (Nat.cast_ne_zero.mpr A.npos.ne')]

end Grid

namespace Ratio

def largest (n : ℕ) := n.primeFactors.sup id
def lows (M q : ℕ) := (odds M).filter fun x => ¬q ∣ x
def js (s : Shape) (M q x : ℕ) :=
  (range (M+1)).filter fun j =>
    1 < s.a*s.b*q^j*x ∧ s.a*s.b*q^j*x ≤ M ∧ largest (s.a*s.b*q^j*x) = q

theorem top_largest (A : Grid) : A.top = largest A.D := by
  rw [largest,primes_D,top]

theorem mem_lows {M q x : ℕ} : x ∈ lows M q ↔ Odd x ∧ x ≤ M ∧ ¬q ∣ x := by
  rw [lows,mem_filter,mem_odds,and_assoc]

theorem rest_mem {A : Grid} {M q : ℕ} (ha : A ∈ cells M) (hq : q.Prime) :
    A.rest q ∈ lows M q := by
  obtain ⟨hv,hl⟩ := mem_cells.mp ha
  exact mem_lows.mpr ⟨hv.1.of_dvd_nat ((Nat.ordCompl_dvd ..).trans A.n_dvd_h),
    (Nat.ordCompl_le A.n q).trans (A.n_le_D.trans hl), Nat.not_dvd_ordCompl hq A.npos.ne'⟩

theorem mem_js {s : Shape} {M q x j : ℕ} (hq : q.Prime) (hx : 0 < x) :
    j ∈ js s M q x ↔
      1 < s.a*s.b*q^j*x ∧ s.a*s.b*q^j*x ≤ M ∧ largest (s.a*s.b*q^j*x) = q := by
  rw [js,mem_filter,mem_range]
  refine ⟨And.right,fun h => ⟨Nat.lt_succ_of_le ?_,h⟩⟩
  exact ((Nat.lt_pow_self (n := j) hq.one_lt).le.trans
    (Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos s.apos s.bpos)
      (pow_pos hq.pos j)) hx) (dvd_mul_of_dvd_left (dvd_mul_left _ _) _))).trans h.2.1

theorem rest_data {q x : ℕ} (hq : q.Prime) (hx : 0 < x) (hd : ¬q ∣ x) (j : ℕ) :
    ordCompl[q] (q^j*x) = x ∧ (q^j*x).factorization q = j := by
  refine ⟨Nat.ordCompl_pow_mul_of_not_dvd j hq hd,?_⟩
  rw [Nat.factorization_mul (pow_ne_zero _ hq.ne_zero) hx.ne',add_apply,
    Nat.factorization_pow_self hq,Nat.factorization_eq_zero_of_not_dvd hd,add_zero]

end Ratio

end AC
