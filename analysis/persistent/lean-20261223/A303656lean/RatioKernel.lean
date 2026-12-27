module

public import A303656lean.ShapeWeight

/-! The ordered kernel before splitting off S-smooth factors in (Y3). -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def flat : Shape := ⟨1,1,by decide,by decide⟩

theorem flat_reduced : flat.reduced := by decide

theorem W_whole {M q x : ℕ} {s : Shape} {V : Panel}
    (hs : s.reduced) (hq : q ∈ heads M) (hx : x ∈ lows M q)
    (hv : ∀ p ∈ V, p.grid ∈ layer M q s x) :
    W M q (count (multiplicity V)) s x = ∑ p ∈ V, I (p.grid.remD q) / p.grid.H := by
  rw [Y2 hs hq hx,group_grid hv (fun A => I (A.remD q) / A.H)]
  exact sum_congr rfl fun _ _ => by rw [atom]; ring

def leftCoef (s t : Shape) :=
  min ((s.t : ℝ) / s.b) ((t.t : ℝ) / t.b)

def rightCoef (s t : Shape) :=
  min ((s.t : ℝ) / s.a) ((t.t : ℝ) / t.a)

def minGcd (s t : Shape) (q u v : ℕ) :=
  min (leftCoef s t * (Nat.gcd (s.beta q*u) (t.beta q*v) : ℝ))
      (rightCoef s t * (Nat.gcd (s.alpha q*u) (t.alpha q*v) : ℝ))

def Gamma (s t : Shape) (q u v : ℕ) :=
  minGcd s t q u v / I (Nat.gcd (s.ablow q*u) (t.ablow q*v))

theorem Gamma_pos (s t : Shape) (q : ℕ) {u v : ℕ} (hu : 0 < u) (hv : 0 < v) :
    0 < Gamma s t q u v := by
  have hl (s : Shape) := Nat.cast_pos (α := ℝ) |>.mpr s.tpos
  have hu' := Nat.mul_pos (s.beta_pos q) hu
  have hv' := Nat.mul_pos (t.alpha_pos q) hv
  exact div_pos (lt_min
    (mul_pos (lt_min (div_pos (hl s) (Nat.cast_pos.mpr s.bpos))
      (div_pos (hl t) (Nat.cast_pos.mpr t.bpos))) (Nat.cast_pos.mpr (Nat.gcd_pos_of_pos_left _ hu')))
    (mul_pos (lt_min (div_pos (hl s) (Nat.cast_pos.mpr s.apos))
      (div_pos (hl t) (Nat.cast_pos.mpr t.apos))) (Nat.cast_pos.mpr (Nat.gcd_pos_of_pos_right _ hv'))))
    (I_pos _)

theorem numerator_shape (A B : Grid) (q : ℕ) :
    A.numerator B q = minGcd A.shape B.shape q (A.rest q) (B.rest q) := by
  have e (A d : Grid) : A.relative d =
      min ((A.shape.t : ℝ) / A.shape.b * d.h) ((A.shape.t : ℝ) / A.shape.a * d.g) := by
    rw [relative,← H_div_h_shape,← H_div_g_shape,mul_comm (d.h : ℝ),mul_comm (d.g : ℝ),
      mul_div_right_comm,mul_div_right_comm (A.H : ℝ) ↑d.g]
  rw [numerator,e,e,min_min_min_comm,minGcd,leftCoef,rightCoef,
    min_mul_of_nonneg _ _ (by positivity),min_mul_of_nonneg _ _ (by positivity)]
  simp only [shared,common,shape_hlow,shape_glow]

theorem core_shape (A B : Grid) (q : ℕ) (c : Grid → ℝ) :
    c A * c B * A.core B q =
      Gamma A.shape B.shape q (A.rest q) (B.rest q) * atom q c A * atom q c B := by
  rw [core,Grid.star,numerator_shape,
    I_lcm (A.remD_pos q).ne' (B.remD_pos q).ne',Gamma,atom,atom,shape_rem,shape_rem B]
  ring

theorem sum_groups₂ {α β ι κ : Type*} [DecidableEq ι] [DecidableEq κ]
    {S : Finset α} {T : Finset β} {U : Finset ι} {V : Finset κ}
    {f : α → ι} {g : β → κ} (hf : ∀ a ∈ S, f a ∈ U) (hg : ∀ b ∈ T, g b ∈ V)
    (w : α → β → ℝ) :
    (∑ i ∈ U, ∑ j ∈ V, ∑ a ∈ S with f a = i, ∑ b ∈ T with g b = j, w a b) =
      ∑ a ∈ S, ∑ b ∈ T, w a b := by
  rw [← sum_fiberwise_of_maps_to hf (fun a => ∑ b ∈ T, w a b)]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun a _ => sum_fiberwise_of_maps_to hg (w a)

def pairCost (M q : ℕ) (C : Shape → ℕ → ℝ) (s t : Shape) :=
  ∑ x ∈ lows M q, ∑ y ∈ lows M q,
    Gamma s t q x y * W M q C s x * W M q C t y

theorem layer_pair {M q x y : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (hx : x ∈ lows M q) (hy : y ∈ lows M q) (c : Grid → ℝ) :
    Gamma s t q x y * W M q (count c) s x * W M q (count c) t y =
      ∑ A ∈ layer M q s x, ∑ B ∈ layer M q t y, c A * c B * A.core B q := by
  rw [Y2 hs hq hx,Y2 ht hq hy,mul_sum _ _ (Gamma ..),sum_mul]
  apply sum_congr rfl
  intro A ha
  rw [mul_sum]
  apply sum_congr rfl
  intro B hb
  obtain ⟨_,_,h₁,h₂⟩ := mem_layer.mp ha
  obtain ⟨_,_,h₃,h₄⟩ := mem_layer.mp hb
  rw [core_shape,h₁,h₂,h₃,h₄]

theorem pairCost_eq {M q : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (c : Grid → ℝ) :
    pairCost M q (count c) s t =
      ∑ A ∈ band M q s, ∑ B ∈ band M q t, c A * c B * A.core B q := by
  have hr (s : Shape) : ∀ A ∈ band M q s, A.rest q ∈ lows M q :=
    fun _ ha => rest_mem (mem_band.mp ha).1 (mem_heads.mp hq).1
  rw [pairCost,← sum_groups₂ (hr s) (hr t) (fun A B => c A * c B * A.core B q)]
  exact sum_congr rfl fun x hx => sum_congr rfl fun y hy => layer_pair hs ht hq hx hy c

theorem cellBill_shapes (M : ℕ) (c : Grid → ℝ) :
    cellBill (cells M) c = ∑ q ∈ heads M, κ (schedC q) *
      ∑ s ∈ shapes M, ∑ t ∈ shapes M, pairCost M q (count c) s t := by
  rw [cellBill_rows (Subset.refl _)]
  apply sum_congr rfl
  intro q hq
  have h : ∀ A ∈ row (cells M) q, A.shape ∈ shapes M :=
    fun _ ha => shape_mem (mem_row.mp ha).1
  rw [← sum_groups₂ h h (fun A B => c A * c B * A.core B q)]
  exact congrArg (_ * ·) (sum_congr rfl fun s hs => sum_congr rfl fun t ht =>
    (pairCost_eq (mem_shapes.mp hs).1 (mem_shapes.mp ht).1 hq c).symm)

end AC.Ratio
