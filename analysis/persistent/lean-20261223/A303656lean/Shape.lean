module

public import A303656lean.CycloCounts
public import A303656lean.PlusPanel

/-! SHAPES (Y1). A shape has the orientation (a,b) = (g/n,h/n).
Primitivity and membership in a cutoff are explicit predicates. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

@[ext] structure Shape where
  a : ℕ
  b : ℕ
  apos : 0 < a
  bpos : 0 < b
  deriving DecidableEq

def Shape.reduced (s : Shape) : Prop := Odd s.a ∧ Odd s.b ∧ s.a.Coprime s.b
instance (s : Shape) : Decidable s.reduced := by unfold Shape.reduced; infer_instance

def Shape.t (s : Shape) := max s.a s.b

def Shape.atN (s : Shape) (n : ℕ) (hn : 0 < n) : Grid :=
  ⟨s.b*n, s.a*n, Nat.mul_pos s.bpos hn, Nat.mul_pos s.apos hn⟩

theorem Shape.tpos (s : Shape) : 0 < s.t := lt_of_lt_of_le s.apos (le_max_left ..)

def Grid.n (A : Grid) := A.h.gcd A.g

theorem Grid.npos (A : Grid) : 0 < A.n := Nat.gcd_pos_of_pos_left _ A.hpos
theorem Grid.n_dvd_h (A : Grid) : A.n ∣ A.h := Nat.gcd_dvd_left ..
theorem Grid.n_dvd_g (A : Grid) : A.n ∣ A.g := Nat.gcd_dvd_right ..
theorem Grid.n_le_D (A : Grid) : A.n ≤ A.D :=
  (Nat.le_of_dvd A.hpos A.n_dvd_h).trans A.h_le_D

def Grid.shape (A : Grid) : Shape :=
  ⟨A.g / A.n, A.h / A.n,
    Nat.div_pos (Nat.le_of_dvd A.gpos A.n_dvd_g) A.npos,
    Nat.div_pos (Nat.le_of_dvd A.hpos A.n_dvd_h) A.npos⟩

theorem Grid.shape_cop (A : Grid) : A.shape.a.Coprime A.shape.b :=
  (Nat.coprime_div_gcd_div_gcd A.npos).symm

theorem Grid.shape_mul_g (A : Grid) : A.shape.a * A.n = A.g := Nat.div_mul_cancel A.n_dvd_g
theorem Grid.shape_mul_h (A : Grid) : A.shape.b * A.n = A.h := Nat.div_mul_cancel A.n_dvd_h

theorem Grid.reconstruct (A : Grid) : A.shape.atN A.n A.npos = A :=
  Grid.ext A.shape_mul_h A.shape_mul_g

theorem validCell.reduced {A : Grid} (ha : validCell A) : A.shape.reduced :=
  ⟨ha.2.1.of_dvd_nat (Nat.div_dvd_of_dvd A.n_dvd_g),
    ha.1.of_dvd_nat (Nat.div_dvd_of_dvd A.n_dvd_h),A.shape_cop⟩

theorem Shape.atN_data {s : Shape} (hc : s.a.Coprime s.b) {n : ℕ} (hn : 0 < n) :
    (s.atN n hn).n = n ∧ (s.atN n hn).shape = s ∧
    (s.atN n hn).D = s.a * s.b * n ∧ (s.atN n hn).H = s.t * n := by
  have e : (s.atN n hn).n = n := by
    rw [Grid.n,atN,Nat.gcd_mul_right,hc.symm.gcd_eq_one,one_mul]
  refine ⟨e,?_,?_,?_⟩
  · apply Shape.ext
    · change s.a * n / (s.atN n hn).n = s.a
      rw [e,Nat.mul_div_cancel _ hn]
    · change s.b * n / (s.atN n hn).n = s.b
      rw [e,Nat.mul_div_cancel _ hn]
  · rw [D,atN,Nat.lcm_mul_right,Nat.lcm_comm,hc.lcm_eq_mul]
  · rw [H,atN,t,max_comm,max_mul_of_nonneg _ _ (Nat.zero_le _)]

theorem Grid.shape_D (A : Grid) : A.D = A.shape.a * A.shape.b * A.n := by
  have h := (Shape.atN_data A.shape_cop A.npos).2.2.1
  rwa [reconstruct] at h

theorem Grid.shape_H (A : Grid) : A.H = A.shape.t * A.n := by
  have h := (Shape.atN_data A.shape_cop A.npos).2.2.2
  rwa [reconstruct] at h

theorem Grid.shape_unique (A : Grid) {s : Shape} {n : ℕ}
    (hc : s.a.Coprime s.b) (hh : A.h = s.b*n) (hg : A.g = s.a*n) :
    A.shape = s ∧ A.n = n := by
  have hn : 0 < n := Nat.pos_of_ne_zero fun h => A.hpos.ne' (by simp [hh,h])
  have e : A = s.atN n hn := Grid.ext hh hg
  rw [e]
  exact ⟨(Shape.atN_data hc hn).2.1,(Shape.atN_data hc hn).1⟩

def shapes (M : ℕ) : Finset Shape :=
  ((axes M ×ˢ axes M).image fun x => (⟨x.1.val,x.2.val,x.1.property,x.2.property⟩ : Shape)).filter
    Shape.reduced

theorem mem_shapes {s : Shape} {M : ℕ} :
    s ∈ shapes M ↔ s.reduced ∧ s.a ≤ M ∧ s.b ≤ M := by
  rw [shapes,mem_filter]
  constructor
  · rintro ⟨h,hs⟩
    obtain ⟨x,hx,rfl⟩ := mem_image.mp h
    obtain ⟨ha,hb⟩ := mem_product.mp hx
    exact ⟨hs,Nat.le_of_lt_succ (mem_range.mp (mem_subtype.mp ha)),
      Nat.le_of_lt_succ (mem_range.mp (mem_subtype.mp hb))⟩
  · rintro ⟨h,ha,hb⟩
    exact ⟨mem_image.mpr ⟨(⟨s.a,s.apos⟩,⟨s.b,s.bpos⟩),
      mem_product.mpr ⟨mem_subtype.mpr (mem_range.mpr (Nat.lt_succ_of_le ha)),
        mem_subtype.mpr (mem_range.mpr (Nat.lt_succ_of_le hb))⟩,rfl⟩,h⟩

theorem shape_mem {A : Grid} {M : ℕ} (hm : A ∈ cells M) : A.shape ∈ shapes M := by
  obtain ⟨h,h'⟩ := mem_cells.mp hm
  exact mem_shapes.mpr ⟨h.reduced,
    (Nat.div_le_self A.g A.n).trans (A.g_le_D.trans h'),
    (Nat.div_le_self A.h A.n).trans (A.h_le_D.trans h')⟩

namespace Shape

def entries (s : Shape) (c : Grid → ℝ) (n : ℕ) : ℝ :=
  if h : 0 < n then c (s.atN n h) else 0

def Y1set (s : Shape) (L n : ℕ) : Panel :=
  (inertFactors L (cycloGcd (s.b*n) (s.a*n))).filter fun p => ¬ p.val ∣ s.a*s.b*n

def C (s : Shape) (L n : ℕ) : ℝ := (s.Y1set L n).card

theorem Y1 (s : Shape) (L : ℕ) {n : ℕ} (hn : 0 < n) :
    s.C L n = s.entries (E1 L) n := by
  have e : s.Y1set L n = cycloCell L (s.b*n) (s.a*n) := by
    ext p
    rw [Y1set,cycloCell,mem_filter,mem_filter]
    simp only [p.prime.dvd_mul]
    tauto
  rw [C,e,entries,dite_eq_left hn,E1_cyclo]
  rfl

theorem Y1_mem (s : Shape) (L : ℕ) {n : ℕ} (hn : 0 < n) {p : IP} :
    p ∈ s.Y1set L n ↔ L < p.val ∧ p.h = s.b*n ∧ p.g = s.a*n := by
  have h := Nat.mul_pos s.bpos hn
  rw [← mem_exactOrders h,← cycloCell_eq L h]
  rw [Y1set,cycloCell,mem_filter,mem_filter]
  simp only [p.prime.dvd_mul]
  tauto

end Shape

end AC
