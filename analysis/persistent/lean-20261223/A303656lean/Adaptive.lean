module

public import A303656lean.Average
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-! Adaptive product probability, D-CRIT §§3–4. We extend every P_k to the full
product by uniform independent sampling of the unused coordinates. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {ι : Type*} [LinearOrder ι] [Fintype ι]
  {G : ι → Type*} [∀ i, Fintype (G i)]

def past (k : ι) : Finset ι := univ.filter (· < k)

def through (k : ι) : Finset ι := univ.filter (· ≤ k)

@[simp] theorem mem_past {i k : ι} : i ∈ past k ↔ i < k := by simp [past]
@[simp] theorem mem_through {i k : ι} : i ∈ through k ↔ i ≤ k := by simp [through]

theorem through_eq (k : ι) : through k = insert k (past k) := by
  ext i
  simp only [mem_through, mem_insert, mem_past]
  exact le_iff_eq_or_lt

variable (B : ι → Point G → Prop) (δ : ι → ℝ)

/-- Fraction of the k-th block in the event; the old k-th value is overwritten. -/
def alpha (k : ι) (x : Point G) : ℝ :=
  avg (fun y : G k => bit (B k (update x k y)))

def multiplier (k : ι) (x : Point G) : ℝ :=
  r (alpha B k x) (δ k) (B k x)

def density (S : Finset ι) (x : Point G) : ℝ :=
  ∏ i ∈ S, multiplier B δ i x

/-- Expectation with density relative to the full uniform product. -/
def E (S : Finset ι) (f : Point G → ℝ) : ℝ :=
  avg (fun x => density B δ S x * f x)

def mass (S : Finset ι) (D : Point G → Prop) : ℝ :=
  E B δ S (fun x => bit (D x))

/-- Mass per prefix atom, including exactly the coordinates in S. -/
def P (S : Finset ι) (x : Point G) : ℝ :=
  density B δ S x / ∏ i ∈ S, (Fintype.card (G i) : ℝ)

omit [Fintype ι] in
theorem alpha_card (k : ι) (x : Point G) :
    alpha B k x = ((univ.filter (fun y : G k => B k (update x k y))).card : ℝ) /
      Fintype.card (G k) :=
  avg_bit _

omit [Fintype ι] in
theorem alpha_nonneg (k : ι) (x : Point G) : 0 ≤ alpha B k x :=
  avg_nonneg fun _ => bit_nonneg _

omit [Fintype ι] in
theorem alpha_le_one [∀ i, Nonempty (G i)] (k : ι) (x : Point G) : alpha B k x ≤ 1 :=
  avg_bit_le (fun y : G k => B k (update x k y))

@[simp] theorem E_empty (f : Point G → ℝ) : E B δ ∅ f = avg f := by
  simp [E, density]

omit [Fintype ι] in
@[simp] theorem P_empty (x : Point G) : P B δ ∅ x = 1 := by simp [P, density]

theorem E_add (S : Finset ι) (f g : Point G → ℝ) :
    E B δ S (fun x => f x + g x) = E B δ S f + E B δ S g := by
  simp only [E, mul_add, avg_add]

theorem E_sub (S : Finset ι) (f g : Point G → ℝ) :
    E B δ S (fun x => f x - g x) = E B δ S f - E B δ S g := by
  simp only [E, mul_sub, avg_sub]

theorem E_mul (S : Finset ι) (a : ℝ) (f : Point G → ℝ) :
    E B δ S (fun x => a * f x) = a * E B δ S f := by
  unfold E
  rw [← avg_mul]
  exact avg_congr fun _ => mul_left_comm ..

theorem E_div (S : Finset ι) (f : Point G → ℝ) (a : ℝ) :
    E B δ S (fun x => f x / a) = E B δ S f / a := by
  simp only [E, ← mul_div_assoc, avg_div]

theorem E_sum {I : Type*} (S : Finset ι) (s : Finset I) (f : I → Point G → ℝ) :
    E B δ S (fun x => ∑ i ∈ s, f i x) = ∑ i ∈ s, E B δ S (f i) := by
  unfold E
  simp only [mul_sum]
  exact avg_sum s (fun i x => density B δ S x * f i x)

variable {B δ}

section Dependency
omit [Fintype ι]

theorem alpha_dep (hb : Adapted B) (k : ι) :
    DependsOn (alpha B k) {i | i < k} := by
  intro x x' h
  apply avg_congr
  intro y
  exact congrArg bit (adapted_slice hb k y h)

theorem multiplier_dep (hb : Adapted B) (δ : ι → ℝ) (k : ι) :
    DependsOn (multiplier B δ k) {i | i ≤ k} := by
  intro x x' h
  have e := alpha_dep hb k (x := x) (y := x') (fun i hi => h i (le_of_lt hi))
  unfold multiplier
  rw [e, hb k h]

theorem density_fixed (hb : Adapted B) (δ : ι → ℝ) {k : ι} {S : Finset ι}
    (hl : ∀ i ∈ S, i < k) (x : Point G) (y : G k) :
    density B δ S (update x k y) = density B δ S x := by
  apply prod_congr rfl
  exact fun i hi => unchanged (multiplier_dep hb δ i) (not_le.mpr (hl i hi)) x y

theorem density_nonneg (B : ι → Point G → Prop) (hd : Schedule δ) (S : Finset ι)
    (x : Point G) : 0 ≤ density B δ S x :=
  prod_nonneg fun i _ => r_nonneg (hd i).1 (hd i).2 _

end Dependency

theorem E_nonneg (B : ι → Point G → Prop) (hd : Schedule δ) (S : Finset ι)
    {f : Point G → ℝ} (hf : ∀ x, 0 ≤ f x) : 0 ≤ E B δ S f :=
  avg_nonneg fun x => mul_nonneg (density_nonneg B hd S x) (hf x)

theorem E_mono (B : ι → Point G → Prop) (hd : Schedule δ) (S : Finset ι)
    {f g : Point G → ℝ} (h : ∀ x, f x ≤ g x) : E B δ S f ≤ E B δ S g :=
  avg_mono fun x => mul_le_mul_of_nonneg_left (h x) (density_nonneg B hd S x)

/-- One step of the adaptive expectation, with arbitrary test function. -/
theorem step [∀ i, Nonempty (G i)] (hb : Adapted B) (δ : ι → ℝ) {S : Finset ι} {k : ι}
    (hl : ∀ i ∈ S, i < k) (f : Point G → ℝ) :
    E B δ (insert k S) f = E B δ S (fun x =>
      avg (fun y : G k => r (alpha B k x) (δ k) (B k (update x k y)) * f (update x k y))) := by
  have hk : k ∉ S := fun h => lt_irrefl k (hl k h)
  unfold E
  rw [← avg_resample k (fun x => density B δ (insert k S) x * f x)]
  apply avg_congr
  intro x
  rw [← avg_mul]
  apply avg_congr
  intro y
  rw [show density B δ (insert k S) (update x k y) =
      multiplier B δ k (update x k y) * density B δ S (update x k y) from prod_insert hk]
  rw [density_fixed hb δ hl, multiplier, unchanged (alpha_dep hb k) (lt_irrefl k)]
  exact mul_assoc _ _ _ |>.trans (mul_left_comm _ _ _)

theorem P_step (hb : Adapted B) (δ : ι → ℝ) (k : ι) (x : Point G) (y : G k) :
    P B δ (through k) (update x k y) =
      P B δ (past k) x * r (alpha B k x) (δ k) (B k (update x k y)) / Fintype.card (G k) := by
  have hk : k ∉ past k := by simp
  have hl : ∀ i ∈ past k, i < k := fun _ hi => mem_past.mp hi
  rw [P, P, through_eq, prod_insert hk,
    show density B δ (insert k (past k)) (update x k y) =
      multiplier B δ k (update x k y) * density B δ (past k) (update x k y) from prod_insert hk,
    density_fixed hb δ hl, multiplier, unchanged (alpha_dep hb k) (lt_irrefl k)]
  rw [div_mul_eq_div_div_swap, div_mul_eq_mul_div, mul_comm (density B δ (past k) x)]

variable [∀ i, Nonempty (G i)]

theorem P_marginal (hb : Adapted B) (hd : Schedule δ) (k : ι) (x : Point G) :
    ∑ y : G k, P B δ (through k) (update x k y) = P B δ (past k) x := by
  simp_rw [P_step hb δ k x]
  rw [← sum_div_by, ← mul_sum, mul_div_assoc]
  have h := avg_r (fun y : G k => B k (update x k y)) (hd k).1 (hd k).2
  unfold alpha
  rw [show (∑ y : G k, r (avg fun z : G k => bit (B k (update x k z))) (δ k)
      (B k (update x k y))) / Fintype.card (G k) = 1 from h, mul_one]

theorem preserve (hb : Adapted B) (hd : Schedule δ) {S : Finset ι} {k : ι}
    (hl : ∀ i ∈ S, i < k) (f : Point G → ℝ)
    (hf : ∀ x y, f (update x k y) = f x) :
    E B δ (insert k S) f = E B δ S f := by
  rw [step hb δ hl f]
  apply congrArg (E B δ S)
  funext x
  simp_rw [hf]
  rw [avg_mul_right]
  exact (congrArg (· * f x) (avg_r (fun y : G k => B k (update x k y))
    (hd k).1 (hd k).2)).trans (one_mul _)

theorem E_const (hb : Adapted B) (hd : Schedule δ) (S : Finset ι) (a : ℝ) :
    E B δ S (fun _ => a) = a := by
  induction S using Finset.induction_on_max with
  | empty => rw [E_empty, avg_const]
  | insert k S hl ih => rw [preserve hb hd hl _ (fun _ _ => rfl), ih]

theorem E_restrict (hb : Adapted B) (hd : Schedule δ) (S : Finset ι) {k : ι}
    {f : Point G → ℝ} (hf : DependsOn f {i | i ≤ k}) :
    E B δ S f = E B δ (S.filter (· ≤ k)) f := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert i S hl ih =>
    by_cases he : i ≤ k
    · rw [filter_true_of_mem]
      intro j hj
      rcases mem_insert.mp hj with rfl|hj'
      · exact he
      · exact (hl _ hj').le.trans he
    · rw [filter_insert, ite_eq_right he, preserve hb hd hl f (unchanged hf he), ih]

theorem final_mass (hb : Adapted B) (hd : Schedule δ) (k : ι) :
    mass B δ univ (B k) = mass B δ (through k) (B k) := by
  apply E_restrict hb hd univ (k := k)
  intro x y he
  exact congrArg bit (hb k he)

theorem mass_eq (hb : Adapted B) (hd : Schedule δ) (k : ι) :
    mass B δ (through k) (B k) =
      E B δ (past k) (fun x => charge (alpha B k x) (δ k)) := by
  have hl : ∀ i ∈ past k, i < k := fun _ hi => mem_past.mp hi
  rw [mass, through_eq, step hb δ hl]
  apply congrArg (E B δ (past k))
  funext x
  exact avg_hit (fun y : G k => B k (update x k y)) (hd k).1

theorem mass_le (hb : Adapted B) (hd : Schedule δ) (k : ι) :
    mass B δ (through k) (B k) ≤
      E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) := by
  rw [mass_eq hb hd, ← E_div]
  exact E_mono B hd _ fun x => charge_le _ (hd k).1 (hd k).2

end AC
