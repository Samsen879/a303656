module

public import A303656lean.ShiftTies

/-! The finite frequency bound for a divisor of a numerical shift
difference. A collision of ordinary powers is also a collision after
the preperiod. This works even for moduli divisible by five. -/

@[expose] public noncomputable section

namespace AC.Window

open Finset

variable {α β : Type*} {s : Finset α} {f g : α → ℝ}

theorem mean_mono (h : ∀ x ∈ s, f x ≤ g x) : mean s f ≤ mean s g :=
  div_le_div_of_nonneg_right (sum_le_sum h) (Nat.cast_nonneg _)

theorem mean_const (hs : 0 < s.card) (c : ℝ) : mean s (fun _ => c) = c := by
  rw [mean,sum_const,nsmul_eq_mul,mul_comm,mul_div_cancel_right₀ _ (Nat.cast_pos.mpr hs).ne']

theorem mean_le (hs : 0 < s.card) {c : ℝ} (h : ∀ x ∈ s, f x ≤ c) : mean s f ≤ c :=
  (mean_mono h).trans_eq (mean_const hs c)

theorem mean_add (s : Finset α) (f g : α → ℝ) :
    mean s (fun x => f x + g x) = mean s f + mean s g := by
  rw [mean,mean,mean,sum_add_distrib,add_div]

theorem mean_mul (s : Finset α) (c : ℝ) (f : α → ℝ) :
    mean s (fun x => c * f x) = c * mean s f := by
  rw [mean,mean,← mul_sum,mul_div_assoc]

theorem mean_sum (s : Finset α) (t : Finset β) (f : α → β → ℝ) :
    mean s (fun x => ∑ y ∈ t, f x y) = ∑ y ∈ t, mean s (fun x => f x y) := by
  unfold mean
  rw [sum_comm,sum_div_by]

end AC.Window

namespace AC.Corr

open Finset Limit Local Window Romanoff

def gap (z : Index × Index) := Nat.dist (shift z.1) (shift z.2)

theorem gap_le {X : ℕ} {z : Index × Index} (hz : z ∈ pairBox X) : gap z ≤ 2*X := by
  obtain ⟨hi,hj⟩ := mem_product.mp hz
  have h₁ := short_shift hi
  have h₂ := short_shift hj
  unfold gap Nat.dist
  omega

theorem gap_dvd (d : ℕ) (z : Index × Index) :
    d ∣ gap z ↔ shift z.1 ≡ shift z.2 [MOD d] := by
  unfold gap
  rcases le_total (shift z.1) (shift z.2) with h|h
  · rw [Nat.dist_eq_sub_of_le h,Nat.modEq_iff_dvd' h]
  rw [Nat.dist_comm,Nat.dist_eq_sub_of_le h,← Nat.modEq_iff_dvd' h]
  exact ⟨Nat.ModEq.symm,Nat.ModEq.symm⟩

theorem period_of_pow_eq {d x y : ℕ} (hd : 0 < d) (h : 5^x ≡ 5^y [MOD d]) :
    x ≡ y [MOD axis d 5] := by
  let q : ℕ+ := ⟨d,hd⟩
  apply (Nat.ModEq.refl d).add_left_cancel
  apply (period_iff q 5 (d+x) (d+y)).mp
  rw [powerAt_eventual q 5 (d+x) (Nat.le_add_right _ _),
    powerAt_eventual q 5 (d+y) (Nat.le_add_right _ _),pow_add,pow_add]
  apply congrArg (_ * ·)
  rw [← Nat.cast_pow,← Nat.cast_pow,ZMod.natCast_eq_natCast_iff]
  exact h

theorem row_card {d : ℕ} (hd : 0 < d) (i : Index) (c k : ℕ) :
    ((range k).filter fun j => d ∣ gap (i,c,j)).card ≤ k / axis d 5 + 1 := by
  refine le_trans (b := (range (k/axis d 5+1)).card)
    (card_le_card_of_injOn (fun j => j / axis d 5) ?_ ?_) (card_range ..).le
  · intro j hj
    exact mem_range.mpr (Nat.lt_succ_of_le
      (Nat.div_le_div_right (mem_range.mp (mem_filter.mp hj).1).le))
  intro x hx y hy he
  have h := ((gap_dvd d (i,c,x)).mp (mem_filter.mp hx).2).symm.trans
    ((gap_dvd d (i,c,y)).mp (mem_filter.mp hy).2)
  have hm := period_of_pow_eq hd ((Nat.ModEq.refl (3^c)).add_left_cancel
    (show 3^c+5^x ≡ 3^c+5^y [MOD d] from h))
  change x % axis d 5 = y % axis d 5 at hm
  have hp := Nat.mod_add_div x (axis d 5)
  change x / axis d 5 = y / axis d 5 at he
  rw [hm,he,Nat.mod_add_div] at hp
  exact hp.symm

theorem congruence_mean {X d : ℕ} (hw : 0 < width 5 X) (hd : 0 < d) :
    mean (pairBox X) (fun z => bit (d ∣ gap z)) ≤
      1 / (axis d 5:ℝ) + 1 / width 5 X := by
  rw [pairBox,mean_prod]
  apply mean_le (box_pos hw)
  intro i _
  rw [box,mean_prod]
  apply mean_le (by rw [card_range]; exact hw.trans_le (width_lower X))
  intro c _
  have hp : 0 < (width 5 X:ℝ) := Nat.cast_pos.mpr hw
  have h := Nat.cast_le (α := ℝ) |>.mpr (row_card hd i c (width 5 X))
  rw [Nat.cast_add,Nat.cast_one] at h
  have hh : (∑ j ∈ range (width 5 X), bit (d ∣ gap (i,c,j))) =
      (((range (width 5 X)).filter fun j => d ∣ gap (i,c,j)).card:ℝ) := by
    rw [← sum_boole]
    exact sum_congr rfl fun j _ => by by_cases hj : d ∣ gap (i,c,j) <;> simp [bit,hj]
  rw [mean,hh,card_range,div_le_iff₀ hp,add_mul,div_mul_cancel₀ _ hp.ne',
    div_mul_eq_mul_div,one_mul]
  exact h.trans (add_le_add_left Nat.cast_div_le _)

end AC.Corr
