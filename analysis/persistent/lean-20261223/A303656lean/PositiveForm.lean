module

public import A303656lean.Geometric
public import A303656lean.Energy

/-! The finite nonnegative quadratic form (E3). Two different coefficient
functions are permitted, so a cross term can be estimated separately. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

def odds (M : ℕ) := (upto M).filter Odd

theorem mem_odds {d M : ℕ} : d ∈ odds M ↔ Odd d ∧ d ≤ M := by
  rw [odds,mem_filter,mem_upto]
  exact ⟨fun h => ⟨h.2,h.1.2⟩,fun h => ⟨⟨odd_pos h.1,h.2⟩,h.1⟩⟩

theorem odds_dvd {n M : ℕ} (ho : Odd n) (hm : n ≤ M) :
    (odds M).filter (· ∣ n) = n.divisors := by
  ext d
  rw [mem_filter,mem_odds,Nat.mem_divisors]
  exact ⟨fun h => ⟨h.2,(odd_pos ho).ne'⟩,fun h => ⟨⟨ho.of_dvd_nat h.1,
    (Nat.le_of_dvd (odd_pos ho) h.1).trans hm⟩,h.1⟩⟩

theorem odds_sum {n M : ℕ} (ho : Odd n) (hm : n ≤ M) (f : ℕ → ℝ) :
    (∑ d ∈ odds M, if d ∣ n then f d else 0) = ∑ d ∈ n.divisors, f d := by
  rw [← sum_filter,odds_dvd ho hm]

theorem sum_interchange {α β ι : Type*} (D : Finset ι) (S : Finset α) (T : Finset β)
    (w : ι → ℝ) (f : ι → α → ℝ) (g : ι → β → ℝ) :
    (∑ d ∈ D, w d * (∑ x ∈ S, f d x) * ∑ y ∈ T, g d y) =
      ∑ x ∈ S, ∑ y ∈ T, ∑ d ∈ D, w d * f d x * g d y := by
  have step (d : ι) : w d * (∑ x ∈ S, f d x) * (∑ y ∈ T, g d y) =
      ∑ x ∈ S, ∑ y ∈ T, w d * f d x * g d y := by
    rw [mul_sum _ _ (w d),sum_mul]
    exact sum_congr rfl fun _ _ => mul_sum ..
  simp_rw [step]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_comm

namespace Positive

def part (A : Grid) (c : Grid → ℝ) (k d e : ℕ) : ℝ :=
  unitPrice A k * c A * bit (d ∣ (A.low k).h ∧ e ∣ (A.low k).g)

def Z (S : Finset Grid) (c : Grid → ℝ) (k d e : ℕ) :=
  ∑ A ∈ S, part A c k d e

theorem Z_zero {S : Finset Grid} {M : ℕ} (hs : S ⊆ cells M)
    (c : Grid → ℝ) (k d e : ℕ) (he : ¬ (d ∈ odds M ∧ e ∈ odds M)) :
    Z S c k d e = 0 := by
  apply sum_eq_zero
  intro A ha
  obtain ⟨hv,hl⟩ := mem_cells.mp (hs ha)
  have hn : ¬ (d ∣ (A.low k).h ∧ e ∣ (A.low k).g) := by
    intro h
    have hd := h.1.trans (A.low_fits k).1
    have hg := h.2.trans (A.low_fits k).2
    exact he ⟨mem_odds.mpr ⟨hv.1.of_dvd_nat hd,
      (Nat.le_of_dvd A.hpos hd).trans (A.h_le_D.trans hl)⟩,
      mem_odds.mpr ⟨hv.2.1.of_dvd_nat hg,(Nat.le_of_dvd A.gpos hg).trans (A.g_le_D.trans hl)⟩⟩
  rw [part,bit_not_of hn,mul_zero]

theorem common_factor (A B : Grid) (c c' : Grid → ℝ) (k d e : ℕ) :
    b d e * part A c k d e * part B c' k d e =
      if d ∣ (A.shared B k).h then
        if e ∣ (A.shared B k).g then c A * c' B * (unitPrice A k * unitPrice B k) * b d e
        else 0
      else 0 := by
  rw [← bit_mul_ite,← bit_mul_ite]
  simp only [part,shared,common,Nat.dvd_gcd_iff,bit_and]
  ring

theorem divisor_pair {M : ℕ} {A : Grid} (ha : A ∈ cells M) (B : Grid)
    (c c' : Grid → ℝ) (k : ℕ) :
    (∑ d ∈ odds M, ∑ e ∈ odds M, b d e * part A c k d e * part B c' k d e) =
      c A * c' B * cap A B k := by
  obtain ⟨hv,hl⟩ := mem_cells.mp ha
  have h := A.shared_left B k
  have hu := (Nat.le_of_dvd A.hpos h.1).trans (A.h_le_D.trans hl)
  have hw := (Nat.le_of_dvd A.gpos h.2).trans (A.g_le_D.trans hl)
  simp_rw [common_factor]
  have cond (P : Prop) [Decidable P] (f : ℕ → ℝ) :
      (∑ e ∈ odds M, if P then f e else 0) = if P then ∑ e ∈ odds M, f e else 0 := by
    split <;> simp [*]
  simp_rw [cond ( _ ∣ (A.shared B k).h)]
  rw [← sum_filter]
  have hh := hv.1.of_dvd_nat h.1
  have hg := hv.2.1.of_dvd_nat h.2
  rw [odds_dvd hh hu]
  simp_rw [odds_sum hg hw,← mul_sum]
  rw [show (∑ d ∈ (A.shared B k).h.divisors, ∑ e ∈ (A.shared B k).g.divisors,
    b d e) = base (A.shared B k).size from
    sum_invPair (fun a b => base (a*b)) (A.shared B k).hpos (A.shared B k).gpos]
  rw [cap,mul_assoc]

def formRow (M : ℕ) (S : Finset Grid) (c c' : Grid → ℝ) (k : ℕ) :=
  ∑ d ∈ odds M, ∑ e ∈ odds M, b d e * Z S c k d e * Z S c' k d e

theorem formRow_eq {M : ℕ} {S : Finset Grid} (hs : S ⊆ cells M)
    (c c' : Grid → ℝ) (k : ℕ) :
    formRow M S c c' k = ∑ A ∈ S, ∑ B ∈ S, c A * c' B * cap A B k := by
  have h := sum_interchange (odds M ×ˢ odds M) S S (fun x => b x.1 x.2)
    (fun x A => part A c k x.1 x.2) (fun x A => part A c' k x.1 x.2)
  simp only [sum_product] at h
  refine h.trans ?_
  exact sum_congr rfl fun _ ha => sum_congr rfl fun _ _ => divisor_pair (hs ha) _ c c' k

end Positive

end AC
