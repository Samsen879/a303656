module

public import A303656lean.Adaptive

/-! D-CRIT §3, equations (2) and (3). All bad events are evaluated under
the same final law, even though the distortion parameters vary by coordinate. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {ι : Type*} [LinearOrder ι] [Fintype ι]
  {G : ι → Type*} [∀ i, Fintype (G i)] [∀ i, Nonempty (G i)]
  {B : ι → Point G → Prop} {δ : ι → ℝ}

/-- The product expression P is the actual mass of a prefix atom. -/
theorem prefix_atom (hb : Adapted B) (δ : ι → ℝ) (k : ι) (u : Point G) :
    mass B δ (through k) (fun x => ∀ i ∈ through k, x i = u i) =
      P B δ (through k) u := by
  let J := through k
  let D : (∀ j : J, G j) → Prop := fun v => v = (fun j : J => u j)
  have hp (x : Point G) : (∀ i ∈ J, x i = u i) ↔ D (fun j => x j) := by
    constructor
    · exact fun h => funext fun j => h j j.property
    · exact fun h i hi => congrFun h ⟨i, hi⟩
  have hc : (Fintype.card (∀ j : J, G j) : ℝ) = ∏ i ∈ J, (Fintype.card (G i) : ℝ) := by
    rw [Fintype.card_pi, Nat.cast_prod]
    exact (prod_subtype J (fun _ => Iff.rfl) (fun i => (Fintype.card (G i) : ℝ))).symm
  have ha : avg (fun v => bit (D v)) = 1 / (Fintype.card (∀ j : J, G j) : ℝ) := by
    rw [avg]
    congr 1
    rw [sum_eq_single (fun j : J => u j)]
    · exact bit_of rfl
    · intro b _ hn
      exact bit_not_of hn
    · exact fun hn => False.elim (hn (mem_univ _))
  unfold mass E P
  change avg _ = density B δ J u / _
  calc
    _ = avg (fun x : Point G => density B δ J u * bit (D (fun j => x j))) := by
      apply avg_congr
      intro x
      change density B δ J x * bit (∀ i ∈ J, x i = u i) = _
      by_cases he : ∀ i ∈ J, x i = u i
      · rw [bit_of he, bit_of ((hp x).mp he)]
        congr 1
        apply prod_congr rfl
        intro i hi
        exact multiplier_dep hb δ i (fun j hj =>
          he j (mem_through.mpr (le_trans hj (mem_through.mp hi))))
      · rw [bit_not_of he, bit_not_of (mt (hp x).mpr he), mul_zero, mul_zero]
    _ = _ := by
      rw [avg_mul, avg_projection J (fun v => bit (D v)), ha, hc, ← mul_div_assoc, mul_one]

def uncovered (B : ι → Point G → Prop) (x : Point G) : Prop := ∀ k, ¬ B k x

theorem union_bound (hb : Adapted B) (hd : Schedule δ) :
    1 - ∑ k, mass B δ (through k) (B k) ≤ mass B δ univ (uncovered B) := by
  have pt (x : Point G) : 1 - ∑ k, bit (B k x) ≤ bit (uncovered B x) := by
    by_cases hx : uncovered B x
    · rw [bit_of hx]
      exact sub_le_self _ (sum_nonneg fun _ _ => bit_nonneg _)
    · rw [bit_not_of hx, sub_nonpos]
      unfold uncovered at hx
      push Not at hx
      obtain ⟨k, hk⟩ := hx
      exact (bit_of hk).ge.trans (single_le_sum (f := fun i => bit (B i x))
        (fun _ _ => bit_nonneg _) (mem_univ k))
  have h := E_mono B hd univ pt
  rw [E_sub, E_const hb hd, E_sum B δ univ univ (fun i x => bit (B i x))] at h
  simp_rw [← final_mass hb hd]
  exact h

/-- Variable-parameter Lemma 3.2, with the exact positive-part identity retained. -/
theorem lemma32 (hb : Adapted B) (hd : Schedule δ) :
    (∀ k, mass B δ (through k) (B k) =
        E B δ (past k) (fun x => max (alpha B k x - δ k) 0 / (1 - δ k)) ∧
      mass B δ (through k) (B k) ≤
        E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k))) ∧
    1 - ∑ k, mass B δ (through k) (B k) ≤ mass B δ univ (uncovered B) ∧
    1 - ∑ k, E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) ≤
      1 - ∑ k, mass B δ (through k) (B k) := by
  exact ⟨fun k => ⟨mass_eq hb hd k, mass_le hb hd k⟩, union_bound hb hd,
    sub_le_sub_left (sum_le_sum fun k _ => mass_le hb hd k) _⟩

theorem exists_of_mass (hb : Adapted B) (hd : Schedule δ)
    (h : ∑ k, mass B δ (through k) (B k) < 1) :
    ∃ x : Point G, ∀ k, ¬ B k x := by
  have hp := lt_of_lt_of_le (sub_pos.mpr h) (union_bound hb hd)
  by_contra hn
  have hm : ∀ x, ¬uncovered B x := not_exists.mp hn
  unfold mass at hp
  simp_rw [fun x => bit_not_of (hm x), E_const hb hd] at hp
  exact lt_irrefl _ hp

/-- A positive lower bound on uncovered mass implies a common avoider. -/
theorem exists_uncovered (hb : Adapted B) (hd : Schedule δ)
    (h : ∑ k, E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) < 1) :
    ∃ x : Point G, ∀ k, ¬ B k x := by
  exact exists_of_mass hb hd (lt_of_le_of_lt (sum_le_sum fun k _ => mass_le hb hd k) h)

end AC
