module

public import A303656lean.Ratio

/-! Exact gcd buckets and the three gcd substitutions in SHAPES §2. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def Y (D : Finset ℕ) (W : ℕ → ℝ) (r l : ℕ) :=
  ∑ y ∈ D with y.gcd r = l, W y

theorem Y_nonneg {D : Finset ℕ} {W : ℕ → ℝ} (h : ∀ y ∈ D, 0 ≤ W y) (r l : ℕ) :
    0 ≤ Y D W r l := by
  exact sum_nonneg fun _ hy => h _ (mem_filter.mp hy).1

theorem sum_Y (D : Finset ℕ) (W f : ℕ → ℝ) {r : ℕ} (hr : 0 < r)
    (h : ∀ y ∈ D, f (y.gcd r) = f y) :
    ∑ l ∈ r.divisors, Y D W r l * f l = ∑ y ∈ D, W y * f y := by
  have hg : ∀ y ∈ D, y.gcd r ∈ r.divisors :=
    fun _ _ => Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_right ..,hr.ne'⟩
  rw [← sum_fiberwise_of_maps_to hg (fun y => W y * f y)]
  refine sum_congr rfl fun l _ => ?_
  rw [Y,sum_mul]
  exact sum_congr rfl fun y hy => by
    obtain ⟨hm,rfl⟩ := mem_filter.mp hy
    rw [h y hm]

theorem gcd_bucket {a r : ℕ} (ha : a ∣ r) (b y : ℕ) :
    a.gcd (b*(y.gcd r)) = a.gcd (b*y) := by
  rw [← Nat.gcd_mul_left,← Nat.gcd_assoc]
  exact Nat.gcd_eq_left ((Nat.gcd_dvd_left ..).trans (ha.trans (dvd_mul_left ..)))

def u (A : Grid) (s : Shape) (q l : ℕ) := (A.low q).h.gcd (s.beta q*l)
def v (A : Grid) (s : Shape) (q l : ℕ) := (A.low q).g.gcd (s.alpha q*l)
def den (A : Grid) (s : Shape) (q l : ℕ) := (A.remD q).gcd (s.alpha q*s.beta q*l)

theorem bucket_gcd (A : Grid) (s : Shape) (q y : ℕ) :
    u A s q (y.gcd (A.remD q)) = u A s q y ∧
    v A s q (y.gcd (A.remD q)) = v A s q y ∧
    den A s q (y.gcd (A.remD q)) = den A s q y := by
  exact ⟨gcd_bucket (A.low q).h_dvd_D _ y,gcd_bucket (A.low q).g_dvd_D _ y,
    gcd_bucket (dvd_refl _) _ y⟩

def four (A : Grid) (s : Shape) (q l : ℕ) :=
  min (min ((u A s q l:ℝ) * A.H / A.h) ((u A s q l:ℝ) * s.t / s.b))
    (min ((v A s q l:ℝ) * A.H / A.g) ((v A s q l:ℝ) * s.t / s.a))

theorem four_eq (A B : Grid) (q : ℕ) :
    four A B.shape q (B.rest q) = A.numerator B q := by
  have h₁ : u A B.shape q (B.rest q) = (A.shared B q).h := by
    simp only [u,shared,common,shape_hlow]
  have h₂ : v A B.shape q (B.rest q) = (A.shared B q).g := by
    simp only [v,shared,common,shape_glow]
  rw [four,h₁,h₂,numerator,relative,relative,min_min_min_comm,
    mul_div_assoc _ _ (B.shape.b : ℝ),mul_div_assoc _ _ (B.shape.a : ℝ),
    ← H_div_h_shape,← H_div_g_shape,← mul_div_assoc,← mul_div_assoc]

theorem den_eq (A B : Grid) (q : ℕ) :
    den A B.shape q (B.rest q) = (A.remD q).gcd (B.remD q) := by
  rw [den,shape_rem B]
  rfl

theorem four_bucket (A : Grid) (s : Shape) (q y : ℕ) :
    four A s q (y.gcd (A.remD q)) / I (den A s q (y.gcd (A.remD q))) =
      four A s q y / I (den A s q y) := by
  obtain ⟨h₁,h₂,h₃⟩ := bucket_gcd A s q y
  rw [four,h₁,h₂,h₃]
  rfl

end AC.Ratio
