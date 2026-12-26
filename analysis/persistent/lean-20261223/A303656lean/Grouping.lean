module

public import A303656lean.Lemma32
public import Mathlib.Analysis.Real.Sqrt

/-! Two ways to pay for a union. The charge is measured under one and the
same disturbed law, even when bounds for the subfamilies are used. -/

@[expose] public noncomputable section

namespace AC

open Finset
open scoped Classical

theorem norm_add_bound {I : Type*} [Fintype I] (f g : I → ℝ) {u v : ℝ}
    (hf : ∑ i, f i ^ 2 ≤ u) (hg : ∑ i, g i ^ 2 ≤ v) :
    ∑ i, (f i + g i) ^ 2 ≤ (√u + √v)^2 := by
  have hu := (sum_nonneg (s := univ) fun i _ => sq_nonneg (f i)).trans hf
  have hv := (sum_nonneg (s := univ) fun i _ => sq_nonneg (g i)).trans hg
  have hc := (sum_mul_sq_le_sq_mul_sq univ f g).trans
    (mul_le_mul hf hg (sum_nonneg fun _ _ => sq_nonneg _) hu)
  have hcross : ∑ i, f i * g i ≤ √u * √v := by
    calc
      _ ≤ √((∑ i, f i * g i)^2) := by rw [Real.sqrt_sq_eq_abs]; exact le_abs_self _
      _ ≤ √(u*v) := Real.sqrt_le_sqrt hc
      _ = _ := Real.sqrt_mul hu v
  simp_rw [show ∀ i, (f i + g i)^2 = f i^2 + g i^2 + 2 * (f i * g i) by intro i; ring]
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum]
  nlinarith only [hf,hg,hcross,Real.sq_sqrt hu,Real.sq_sqrt hv]

variable {ι : Type*} [LinearOrder ι] [Fintype ι]
  {G : ι → Type*} [∀ i, Fintype (G i)]
  {B : ι → Point G → Prop} {δ : ι → ℝ}

def secondBill (B : ι → Point G → Prop) (δ : ι → ℝ) (a : ι → Point G → ℝ) :=
  ∑ k, E B δ (past k) (fun x => a k x ^ 2) / (4 * δ k * (1 - δ k))

def rootMass (B : ι → Point G → Prop) (δ : ι → ℝ) (t : ι × Point G) :=
  √(density B δ (past t.1) t.2 / Fintype.card (Point G) / (4 * δ t.1 * (1 - δ t.1)))

theorem secondBill_eq (B : ι → Point G → Prop) (hd : Schedule δ)
    (a : ι → Point G → ℝ) :
    secondBill B δ a = ∑ t : ι × Point G, (rootMass B δ t * a t.1 t.2)^2 := by
  rw [secondBill, Fintype.sum_prod_type]
  apply sum_congr rfl
  intro k _
  rw [E, avg, sum_div_by, sum_div_by]
  apply sum_congr rfl
  intro x _
  rw [rootMass, mul_pow, Real.sq_sqrt (div_nonneg
    (div_nonneg (density_nonneg B hd (past k) x) (by positivity))
    (cost_pos (hd k).1 (hd k).2).le)]
  ring

theorem grouped_second (hd : Schedule δ) {a b : ι → Point G → ℝ} {u v : ℝ}
    (hab : ∀ k x, alpha B k x ≤ a k x + b k x)
    (ha : secondBill B δ a ≤ u) (hb : secondBill B δ b ≤ v) :
    secondBill B δ (alpha B) ≤ (√u + √v)^2 := by
  calc
    _ ≤ secondBill B δ (fun k x => a k x + b k x) := by
      apply sum_le_sum
      intro k _
      apply div_le_div_of_nonneg_right _ (cost_pos (hd k).1 (hd k).2).le
      apply E_mono _ hd
      intro x
      rw [sq,sq]
      exact mul_self_le_mul_self (alpha_nonneg B k x) (hab k x)
    _ ≤ _ := by
      rw [secondBill_eq _ hd] at ha hb ⊢
      simp_rw [mul_add]
      exact norm_add_bound _ _ ha hb

/-- The full denominator remains 1−d although the threshold changes. -/
def portion (l a d : ℝ) := max (a - l * d) 0 / (1 - d)

theorem pos_split {x a b d : ℝ} (h : x ≤ a + b) (l : ℝ) :
    max (x - d) 0 ≤ max (a - l*d) 0 + max (b - (1-l)*d) 0 := by
  apply max_le
  · calc
      _ ≤ a - l*d + (b - (1-l)*d) := by linarith
      _ ≤ _ := add_le_add (le_max_left ..) (le_max_left ..)
  · exact add_nonneg (le_max_right ..) (le_max_right ..)

theorem portion_le (a : ℝ) {d l : ℝ} (hd : 0 < d) (hu : d ≤ 1/2) (hl : 0 < l) :
    portion l a d ≤ (a^2 / (4*d*(1-d))) / l := by
  have hp := mul_pos hl hd
  have he : max (a-l*d) 0 ≤ a^2 / (4*(l*d)) := by
    have h4 := mul_pos (show (0 : ℝ) < 4 from zero_lt_four) hp
    apply max_le _ (div_nonneg (sq_nonneg _) h4.le)
    rw [le_div_iff₀ h4, mul_comm]
    simpa only [add_sub_cancel] using four_mul_le_sq_add (l*d) (a-l*d)
  refine (div_le_div_of_nonneg_right he (gap_pos hu).le).trans_eq ?_
  rw [div_div,div_div]
  ring

theorem charge_split {x a b d l : ℝ} (hx : x ≤ a+b) (hd : 0 < d) (hu : d ≤ 1/2)
    (hl : l < 1) : charge x d ≤ portion l a d + b^2 / (4*d*(1-d)) / (1-l) := by
  refine (div_le_div_of_nonneg_right (pos_split hx l) (gap_pos hu).le).trans ?_
  rw [add_div]
  exact add_le_add le_rfl (portion_le b hd hu (sub_pos.mpr hl))

def reserve (B : ι → Point G → Prop) (δ : ι → ℝ) (l : ℝ) (a : ι → Point G → ℝ) :=
  ∑ k, E B δ (past k) (fun x => max (a k x - l * δ k) 0) / (1 - δ k)

theorem reserve_le (B : ι → Point G → Prop) (hd : Schedule δ)
    {l : ℝ} (hl : 0 < l) (a : ι → Point G → ℝ) :
    reserve B δ l a ≤ secondBill B δ a / l := by
  rw [reserve,secondBill,sum_div_by]
  apply sum_le_sum
  intro k _
  rw [← E_div,← E_div,← E_div]
  exact E_mono _ hd _ fun x => portion_le (a k x) (hd k).1 (hd k).2 hl

variable [∀ i, Nonempty (G i)]

/-- D-CRIT (14). K bounds the old positive part under the actual combined history. -/
theorem grouped_mass (hb : Adapted B) (hd : Schedule δ) {a b : ι → Point G → ℝ}
    {K v l : ℝ} (hl : l < 1) (hab : ∀ k x, alpha B k x ≤ a k x + b k x)
    (ho : reserve B δ l a ≤ K) (hn : secondBill B δ b ≤ v) :
    ∑ k, mass B δ (through k) (B k) ≤ K + v / (1-l) := by
  refine le_trans ?_ (add_le_add ho (div_le_div_of_nonneg_right hn (sub_pos.mpr hl).le))
  rw [reserve,secondBill,sum_div_by,← sum_add_distrib]
  apply sum_le_sum
  intro k _
  rw [mass_eq hb hd,← E_div,← E_div,← E_div,← E_add]
  exact E_mono _ hd _ fun x => charge_split (hab k x) (hd k).1 (hd k).2 hl

end AC
