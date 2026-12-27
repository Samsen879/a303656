module

public import A303656lean.Bucket

/-! SHAPES (Y5) for a fixed first endpoint and an entire second shape. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def Y5 (M q : ℕ) (C : Shape → ℕ → ℝ) (A : Grid) (s : Shape) :=
  κ (schedC q) * I (A.remD q) / A.H *
    ∑ l ∈ (A.remD q).divisors,
      Y (lows M q) (W M q C s) (A.remD q) l / I (den A s q l) * four A s q l

theorem Y5_expand (M q : ℕ) (C : Shape → ℕ → ℝ) (A : Grid) (s : Shape) :
    Y5 M q C A s = κ (schedC q) * I (A.remD q) / A.H *
      ∑ y ∈ lows M q, W M q C s y * (four A s q y / I (den A s q y)) := by
  have e := sum_Y (lows M q) (W M q C s) (fun l => four A s q l / I (den A s q l))
    (A.remD_pos q) (fun y _ => four_bucket A s q y)
  rw [Y5,← e]
  exact congrArg (_ * ·) (sum_congr rfl fun _ _ => by ring)

theorem Y5_one (A B : Grid) (q : ℕ) (c : Grid → ℝ) :
    κ (schedC q) * I (A.remD q) / A.H *
      (atom q c B * (four A B.shape q (B.rest q) / I (den A B.shape q (B.rest q)))) =
    κ (schedC q) * (c B * A.core B q) := by
  rw [four_eq,den_eq,core,Grid.star,atom,I_lcm (A.remD_pos q).ne' (B.remD_pos q).ne']
  ring

theorem Y5_finite {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (A : Grid) (c : Grid → ℝ) :
    Y5 M q (count c) A s = κ (schedC q) * ∑ B ∈ band M q s, c B * A.core B q := by
  have hr : ∀ B ∈ band M q s, B.rest q ∈ lows M q :=
    fun B hb => rest_mem (mem_band.mp hb).1 (mem_heads.mp hq).1
  rw [Y5_expand,← sum_fiberwise_of_maps_to hr (fun B => c B * A.core B q),mul_sum,mul_sum]
  apply sum_congr rfl
  intro y hy
  rw [Y2 hs hq hy,sum_mul,mul_sum,mul_sum]
  apply sum_congr rfl
  intro B hb
  obtain ⟨_,_,rfl,rfl⟩ := mem_layer.mp hb
  exact Y5_one A B q c

theorem Y5_panel {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (p : IP) (hp : p.grid.top = q) {V : Panel} (hv : ∀ t ∈ V, t.grid.D ≤ M) :
    Y5 M q (count (multiplicity V)) p.grid s =
      ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid := by
  let U := V.filter fun t => t.grid.top = q ∧ t.grid.shape = s
  have hu : ∀ t ∈ U, t.grid ∈ band M q s := by
    intro t ht
    obtain ⟨h₁,h₂⟩ := mem_filter.mp ht
    exact mem_band.mpr ⟨mem_cells.mpr ⟨t.valid,hv t h₁⟩,h₂⟩
  have he (B : Grid) (hb : B ∈ band M q s) : multiplicity U B = multiplicity V B := by
    have e : agreeCell U B = agreeCell V B := by
      ext t
      simp only [agreeCell,U,mem_filter]
      refine ⟨fun h => ⟨h.1.1,h.2⟩,?_⟩
      rintro ⟨ht,rfl⟩
      exact ⟨⟨ht,(mem_band.mp hb).2⟩,rfl⟩
    rw [multiplicity,e,multiplicity]
  rw [Y5_finite hs hq,group_grid hu (fun B => p.grid.edge B),mul_sum]
  refine sum_congr rfl fun B hb => ?_
  rw [edge,hp,ite_eq_left (mem_band.mp hb).2.1,he _ hb]
  ring

theorem Y5_native {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (A : Grid) (L : ℕ) :
    Y5 M q (native L) A s = κ (schedC q) * ∑ B ∈ band M q s, E1 L B * A.core B q := by
  rw [native_count,Y5_finite hs hq]

end AC.Ratio
