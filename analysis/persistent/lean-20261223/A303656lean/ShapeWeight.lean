module

public import A303656lean.ShapeAxes

/-! SHAPES (Y2). Use a finite support for j, proved exact by mem_js.
The input can be the original cyclotomic count or an arbitrary panel. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Grid Finset

def band (M q : ℕ) (s : Shape) := (row (cells M) q).filter (fun A => A.shape = s)

def layer (M q : ℕ) (s : Shape) (x : ℕ) :=
  (band M q s).filter (fun A => A.rest q = x)

theorem mem_band {M q : ℕ} {s : Shape} {A : Grid} :
    A ∈ band M q s ↔ A ∈ cells M ∧ A.top = q ∧ A.shape = s := by
  rw [band,mem_filter,mem_row,and_assoc]

theorem mem_layer {M q x : ℕ} {s : Shape} {A : Grid} :
    A ∈ layer M q s x ↔ A ∈ cells M ∧ A.top = q ∧ A.shape = s ∧ A.rest q = x := by
  rw [layer,mem_filter,mem_band,and_assoc,and_assoc]

def W (M q : ℕ) (C : Shape → ℕ → ℝ) (s : Shape) (x : ℕ) :=
  I (s.alpha q * s.beta q * x) *
    ∑ j ∈ js s M q x, C s (q^j*x) / ((s.t:ℝ) * q^j * x)

def native (L : ℕ) (s : Shape) := s.C L
def count (c : Grid → ℝ) (s : Shape) := s.entries c

def atom (q : ℕ) (c : Grid → ℝ) (A : Grid) :=
  I (A.remD q) * c A / A.H

theorem W_native (M L : ℕ) {q x : ℕ} (hq : q.Prime) (hx : 0 < x) (s : Shape) :
    W M q (native L) s x = W M q (count (E1 L)) s x := by
  rw [W,W]
  congr 1
  exact sum_congr rfl fun j _ => by
    rw [native,count,Shape.Y1 s L (Nat.mul_pos (pow_pos hq.pos j) hx)]

theorem exponent_mem {M q x : ℕ} {s : Shape} {A : Grid}
    (hq : q.Prime) (h : A ∈ layer M q s x) : A.exponent q ∈ js s M q x := by
  obtain ⟨ha,ht,rfl,rfl⟩ := mem_layer.mp h
  obtain ⟨hv,hl⟩ := mem_cells.mp ha
  rw [mem_js hq (A.rest_pos q),mul_assoc (A.shape.a*A.shape.b),n_decomp,
    ← shape_D,← top_largest]
  exact ⟨hv.2.2,hl,ht⟩

theorem exponent_inj {M q x : ℕ} {s : Shape} {A B : Grid}
    (ha : A ∈ layer M q s x) (hb : B ∈ layer M q s x)
    (he : A.exponent q = B.exponent q) : A = B := by
  obtain ⟨_,_,rfl,rfl⟩ := mem_layer.mp ha
  obtain ⟨_,_,hs,hx⟩ := mem_layer.mp hb
  have hn : A.n = B.n := by rw [← A.n_decomp q,← B.n_decomp q,he,hx]
  apply Grid.ext
  · rw [← shape_mul_h,← shape_mul_h B,hs,hn]
  · rw [← shape_mul_g,← shape_mul_g B,hs,hn]

theorem exponent_surj {M q x j : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) (hj : j ∈ js s M q x) :
    ∃ A, ∃ _ : A ∈ layer M q s x, A.exponent q = j := by
  obtain ⟨hp,ho,_⟩ := mem_heads.mp hq
  obtain ⟨hx,_,hd⟩ := mem_lows.mp hx
  obtain ⟨hl,hm,ht⟩ := (mem_js hp (odd_pos hx)).mp hj
  have hn := Nat.mul_pos (pow_pos hp.pos j) (odd_pos hx)
  have hodd : Odd (q^j*x) := ho.pow.mul hx
  let A := s.atN (q^j*x) hn
  obtain ⟨hn',hs',hD,_⟩ := Shape.atN_data hs.2.2 hn
  have he : A.D = s.a*s.b*q^j*x := hD.trans (mul_assoc _ _ _).symm
  obtain ⟨hr,hj'⟩ := rest_data hp (odd_pos hx) hd j
  refine ⟨A,mem_layer.mpr ⟨mem_cells.mpr ⟨⟨hs.2.1.mul hodd,hs.1.mul hodd,hl.trans_eq he.symm⟩,
    he.trans_le hm⟩,by rw [top_largest,he,ht],hs',?_⟩,?_⟩
  · rw [rest,show A.n = _ from hn',hr]
  · rw [exponent,show A.n = _ from hn',hj']

theorem term_at (c : Grid → ℝ) (q : ℕ) (A : Grid) : atom q c A =
    I (A.shape.alpha q * A.shape.beta q * A.rest q) *
    (count c A.shape (q ^ A.exponent q * A.rest q) /
      ((A.shape.t : ℝ) * q ^ A.exponent q * A.rest q)) := by
  rw [atom,shape_rem,n_decomp,count,Shape.entries,dite_eq_left A.npos,reconstruct,
    shape_H,Nat.cast_mul,← mul_div_assoc,mul_assoc (A.shape.t : ℝ),← Nat.cast_pow,
    ← Nat.cast_mul (q ^ A.exponent q) (A.rest q),n_decomp]
  rfl

theorem Y2 {M q x : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) (c : Grid → ℝ) :
    W M q (count c) s x = ∑ A ∈ layer M q s x, atom q c A := by
  rw [W,mul_sum]
  symm
  refine sum_bij (fun A _ => A.exponent q) (fun _ => exponent_mem (mem_heads.mp hq).1)
    (fun _ ha _ hb => exponent_inj ha hb) (fun _ => exponent_surj hs hq hx) ?_
  intro A ha
  obtain ⟨_,_,rfl,rfl⟩ := mem_layer.mp ha
  exact term_at c q A

theorem Y2_native {M q x : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) (L : ℕ) :
    W M q (native L) s x = ∑ A ∈ layer M q s x, atom q (E1 L) A := by
  rw [W_native _ _ (mem_heads.mp hq).1 (odd_pos (mem_lows.mp hx).1),Y2 hs hq hx]

theorem W_nonneg {M q x : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) :
    0 ≤ W M q (count c) s x := by
  rw [Y2 hs hq hx]
  exact sum_nonneg fun A _ => div_nonneg (mul_nonneg (I_pos _).le (hc _)) A.real_H.le

end AC.Ratio
