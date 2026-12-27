module

public import A303656lean.PairSum

/-! The odd order cells X_M, and finite reindexing by exact multiplicity. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

@[ext] theorem Grid.ext {A B : Grid} (hh : A.h = B.h) (hg : A.g = B.g) : A = B := by
  cases A
  cases B
  simp_all

instance : DecidableEq Grid := fun A B =>
  decidable_of_iff (A.h = B.h ∧ A.g = B.g) ⟨fun h => Grid.ext h.1 h.2, by rintro rfl; simp⟩

theorem Grid.D_gt_one_iff (A : Grid) : 1 < A.D ↔ A.primes.Nonempty := by
  rw [← primes_D, ← ne_empty_iff_nonempty, ne_eq, Nat.primeFactors_eq_empty]
  have := A.D_pos
  omega

theorem IP.D_gt_one (p : IP) : 1 < p.grid.D :=
  p.grid.D_gt_one_iff.mpr p.support_nonempty

def validCell (A : Grid) : Prop := Odd A.h ∧ Odd A.g ∧ 1 < A.D
instance (A : Grid) : Decidable (validCell A) := by unfold validCell; infer_instance

theorem IP.valid (p : IP) : validCell p.grid := ⟨p.h_odd,p.g_odd,p.D_gt_one⟩

theorem validCell.top_mem {A : Grid} (h : validCell A) : A.top ∈ A.primes :=
  Grid.top_mem (A.D_gt_one_iff.mp h.2.2)

theorem validCell.top_prime {A : Grid} (h : validCell A) : A.top.Prime :=
  (mem_primes.mp h.top_mem).1

theorem validCell.top_odd {A : Grid} (h : validCell A) : Odd A.top :=
  (h.1.mul h.2.1).of_dvd_nat (mem_primes.mp h.top_mem).2

theorem validCell.top_le {A : Grid} (h : validCell A) : A.top ≤ A.D := by
  have hm := h.top_mem
  rw [← primes_D] at hm
  exact Nat.le_of_dvd A.D_pos (Nat.mem_primeFactors.mp hm).2.1

def axes (M : ℕ) := (range (M+1)).subtype (0 < ·)

def mkCell (x : {n : ℕ // 0 < n} × {n : ℕ // 0 < n}) : Grid :=
  ⟨x.1.val,x.2.val,x.1.property,x.2.property⟩

def cells (M : ℕ) : Finset Grid :=
  ((axes M ×ˢ axes M).image mkCell).filter fun A => validCell A ∧ A.D ≤ M

theorem mem_cells {M : ℕ} {A : Grid} :
    A ∈ cells M ↔ validCell A ∧ A.D ≤ M := by
  rw [cells,mem_filter]
  refine ⟨And.right,fun h => ⟨?_,h⟩⟩
  refine mem_image.mpr ⟨(⟨A.h,A.hpos⟩,⟨A.g,A.gpos⟩),mem_product.mpr ⟨?_,?_⟩,rfl⟩
  · exact mem_subtype.mpr (mem_range.mpr (Nat.lt_succ_of_le (A.h_le_D.trans h.2)))
  · exact mem_subtype.mpr (mem_range.mpr (Nat.lt_succ_of_le (A.g_le_D.trans h.2)))

def agreeCell (V : Panel) (A : Grid) := V.filter fun p => p.grid = A

def multiplicity (V : Panel) (A : Grid) : ℝ := (agreeCell V A).card

def cellBill (S : Finset Grid) (c : Grid → ℝ) :=
  ∑ A ∈ S, ∑ B ∈ S, c A * c B * A.edge B

theorem group_grid {S : Finset Grid} {V : Panel} (hs : ∀ p ∈ V, p.grid ∈ S)
    (f : Grid → ℝ) :
    ∑ p ∈ V, f p.grid = ∑ A ∈ S, multiplicity V A * f A := by
  rw [← sum_fiberwise_of_maps_to' (g := IP.grid) hs f]
  simp only [sum_const,nsmul_eq_mul,multiplicity,agreeCell]

theorem group_pairs {S : Finset Grid} {V : Panel} (hs : ∀ p ∈ V, p.grid ∈ S)
    (f : Grid → Grid → ℝ) :
    (∑ p ∈ V, ∑ q ∈ V, f p.grid q.grid) =
      ∑ A ∈ S, ∑ B ∈ S, multiplicity V A * multiplicity V B * f A B := by
  rw [group_grid hs (fun A => ∑ q ∈ V, f A q.grid)]
  apply sum_congr rfl
  intro A _
  rw [group_grid hs (f A),mul_sum]
  simp only [mul_assoc]

theorem cellBill_congr {S : Finset Grid} {c c' : Grid → ℝ} (h : ∀ A ∈ S, c A = c' A) :
    cellBill S c = cellBill S c' := by
  exact sum_congr rfl fun A ha => sum_congr rfl fun B hb => by rw [h A ha,h B hb]

theorem group_cells {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    tailBill V = cellBill (cells M) (multiplicity V) := by
  rw [tailBill_pairs]
  exact group_pairs (fun p hp => mem_cells.mpr ⟨p.valid,hv p hp⟩) Grid.edge

theorem self_cell (A : Grid) (c : Grid → ℝ) :
    c A * c A * A.edge A =
      κ (schedC A.top) * I (A.remD A.top) * (c A)^2 /
        ((A.H : ℝ) * (A.primary A.top).H) := by
  rw [edge,ite_eq_left rfl,core_diag]
  ring

end AC
