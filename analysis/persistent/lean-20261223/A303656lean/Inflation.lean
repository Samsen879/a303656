module

public import A303656lean.Lemma32
public import Mathlib.Data.Finset.Lattice.Lemmas

/-! D-CRIT §4. We pay only on the intersection of the revealed coordinates with
the coordinates used by the test. No independence under P is assumed. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

def infl {ι : Type*} (δ : ι → ℝ) (J : Finset ι) : ℝ :=
  ∏ i ∈ J, 1 / (1 - δ i)

theorem infl_pos {ι : Type*} {δ : ι → ℝ} (hd : Schedule δ) (J : Finset ι) :
    0 < infl δ J :=
  prod_pos fun i _ => one_div_pos.mpr (gap_pos (hd i).2)

def uniformMass {X : Type*} [Fintype X] (D : Set X) : ℝ :=
  avg (fun x => bit (x ∈ D))

theorem uniformMass_eq {X : Type*} [Fintype X] (D : Set X) [DecidablePred (· ∈ D)] :
    uniformMass D = ((univ.filter (· ∈ D)).card : ℝ) / Fintype.card X :=
  avg_bit _

variable {ι : Type*} [LinearOrder ι] [Fintype ι]
  {G : ι → Type*} [∀ i, Fintype (G i)] [∀ i, Nonempty (G i)]
  {B : ι → Point G → Prop} {δ : ι → ℝ}

omit [∀ i, Nonempty (G i)] in
theorem E_insert_le (B : ι → Point G → Prop) (hd : Schedule δ) {k : ι} {S : Finset ι}
    (hk : k ∉ S) {f : Point G → ℝ} (hf : ∀ x, 0 ≤ f x) :
    E B δ (insert k S) f ≤ 1 / (1 - δ k) * E B δ S f := by
  unfold E
  rw [← avg_mul]
  apply avg_mono
  intro x
  rw [show density B δ (insert k S) x = multiplier B δ k x * density B δ S x
    from prod_insert hk, mul_assoc]
  exact mul_le_mul_of_nonneg_right (r_le (hd k).1 (hd k).2 _)
    (mul_nonneg (density_nonneg B hd S x) (hf x))

theorem inflate_inter (hb : Adapted B) (hd : Schedule δ) (S : Finset ι)
    {J : Finset ι} {f : Point G → ℝ} (hj : DependsOn f (↑J : Set ι))
    (hf : ∀ x, 0 ≤ f x) :
    E B δ S f ≤ infl δ (S ∩ J) * avg f := by
  induction S using Finset.induction_on_max with
  | empty => simp [infl]
  | insert k S hl ih =>
    have hk : k ∉ S := fun h => lt_irrefl _ (hl _ h)
    by_cases he : k ∈ J
    · have hn : k ∉ S ∩ J := fun h => hk (mem_inter.mp h).1
      rw [insert_inter_of_mem he, show infl δ (insert k (S ∩ J)) =
          1 / (1 - δ k) * infl δ (S ∩ J) from prod_insert hn, mul_assoc]
      exact (E_insert_le B hd hk hf).trans (mul_le_mul_of_nonneg_left ih
        (one_div_pos.mpr (gap_pos (hd k).2)).le)
    · rw [insert_inter_of_notMem he, preserve hb hd hl f (unchanged hj he)]
      exact ih

/-- Function version of (4) on any subset of the revealed coordinates. -/
theorem inflate (hb : Adapted B) (hd : Schedule δ) {S J : Finset ι} (hs : J ⊆ S)
    {f : Point G → ℝ} (hj : DependsOn f (↑J : Set ι)) (hf : ∀ x, 0 ≤ f x) :
    E B δ S f ≤ infl δ J * avg f := by
  simpa only [inter_eq_right.mpr hs] using inflate_inter hb hd S hj hf

/-- The event and the uniform measure on the right are on the actual subproduct. -/
theorem density_inflation (hb : Adapted B) (hd : Schedule δ) {S J : Finset ι} (hs : J ⊆ S)
    (D : Set (∀ j : J, G j)) :
    mass B δ S (fun x => (fun j : J => x j) ∈ D) ≤ infl δ J * uniformMass D := by
  have hj : DependsOn (fun x : Point G => bit ((fun j : J => x j) ∈ D)) (↑J : Set ι) := by
    intro x y he
    have e : (fun j : J => x j) = (fun j : J => y j) := funext fun j => he j j.property
    exact congrArg (fun v => bit (v ∈ D)) e
  have h := inflate hb hd hs hj (fun _ => bit_nonneg _)
  rw [avg_projection J (fun v => bit (v ∈ D))] at h
  exact h

end AC
