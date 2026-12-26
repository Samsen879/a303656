module

public import A303656lean.Directions
public import A303656lean.RatioExample

/-! A two-prime update with a repeated prime factor, followed by a check
of both directions on two real prime labels. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset AC.Ratio

def labels : Finset ℕ := {1,3,5,9,15,45,75,135}

theorem integer_sieve :
    Sieve.initialArray labels (fun _ => (1:ℤ)) 3 = 6 ∧
    Sieve.compute 45 (Sieve.initialArray labels (fun _ => (1:ℤ))) 3 = 1 ∧
    Sieve.compute 45 (Sieve.initialArray labels (fun _ => (1:ℤ))) 15 = 2 ∧
    Sieve.compute 45 (Sieve.initialArray labels (fun _ => (1:ℤ))) 45 = 2 ∧
    (∀ i l : ℕ, l ∣ 45 →
      0 ≤ Sieve.sweep 45 3 ((Sieve.order 45 3).take i)
        (Sieve.run 45 (Sieve.initialArray labels (fun _ => (1:ℤ))) [5]) l) := by
  have h (l : ℕ) (hl : l ∣ 45) := Sieve.compute_eq labels (fun _ => (1:ℤ))
    (Nat.mem_divisors.mpr ⟨hl,by decide⟩)
  rw [h 3 (by decide),h 15 (by decide),h 45 (by decide),Sieve.initialArray]
  have h₁ : (labels.filter fun x => 3 ∣ x).card = 6 := by decide
  have h₂ : (labels.filter fun x => x.gcd 45 = 3).card = 1 := by decide
  have h₃ : (labels.filter fun x => x.gcd 45 = 15).card = 2 := by decide
  have h₄ : (labels.filter fun x => x.gcd 45 = 45).card = 2 := by decide
  simp only [sum_const,h₁,h₂,h₃,h₄,nsmul_eq_mul,mul_one,Nat.cast_ofNat,
    Nat.cast_one,true_and]
  intro i l hl
  exact Sieve.intermediate_nonneg (D := labels) (w := fun _ => (1:ℤ))
    (fun _ _ => zero_le_one) (q := 3) (ps := [5]) (by decide)
    (by
      intro p hp
      simp only [List.mem_toFinset,List.mem_cons,List.not_mem_nil,or_false] at hp
      rcases hp with rfl|rfl <;> exact Nat.mem_primeFactors.mpr (by decide)) i (Nat.mem_divisors.mpr ⟨hl,by decide⟩)

theorem Y5_native_helper :
    Y5 3 3 (count (E1 3)) p7.grid flat = 4/27 := by
  have hm : p7.grid ∈ band 3 3 flat := by
    rw [mem_band,mem_cells]
    exact ⟨⟨p7.valid,D7.le⟩,top7,shape7.1⟩
  have hw : ∀ p ∈ ({p7} : Panel), p.grid ∈ band 3 3 flat := by simpa using hm
  have h (A : Grid) (ha : A ∈ band 3 3 flat) : E1 3 A = multiplicity {p7} A := by
    rw [E1_eq,← jointCut_multiplicity (mem_band.mp ha).1,joint3]
  rw [Y5_finite flat_reduced (mem_heads.mpr (by decide))]
  have e : (∑ B ∈ band 3 3 flat, E1 3 B * p7.grid.core B 3) = 1/9 := by
    rw [← price719.2.2.2]
    have e := group_grid hw (fun A => p7.grid.core A 3)
    rw [sum_singleton] at e
    rw [e]
    exact sum_congr rfl fun A ha => by rw [h A ha]
  rw [e]
  norm_num [κ,schedC]

theorem Y5_example :
    Y5array 135 5 (count (multiplicity uneven)) p31.grid skew' = 16/1215 ∧
    Y5array 3 3 (native 3) p7.grid flat = 4/27 ∧
    Y5 135 5 (count (multiplicity uneven)) p31.grid skew' = 16/1215 ∧
    (∑ q ∈ heads 135, ∑ s ∈ shapes 135, ∑ t ∈ shapes 135,
      direction 135 q (multiplicity uneven) s t) = 128/2025 := by
  have he : Y5array 135 5 (count (multiplicity uneven)) p31.grid skew' = 16/1215 := by
    rw [array_panel skew'_reduced (mem_heads.mpr (by decide)) _ shape31.2.2.2.1 uneven_data.1]
    have h : skew ≠ skew' := by decide
    simp [uneven,filter_insert,filter_singleton,shape31.1,skew'_data.1,h,skew'_data.2.2.2.2.1]
    rw [edge,shape31.2.2.2.1,skew'_data.2.2.2.2.1,ite_eq_left rfl,skew_cross.1]
    norm_num [κ,schedC]
  refine ⟨he,?_,(array_eq_Y5 ..).symm.trans he,?_⟩
  · rw [native_count,array_eq_Y5,Y5_native_helper]
  · rw [via_array,← group_cells uneven_data.1,uneven_data.2.2]

theorem directions_example :
    (∑ ij ∈ ({(skew,skew'),(skew',skew)} : Finset (Shape × Shape)),
      direction 135 5 (multiplicity uneven) ij.1 ij.2) = 32/1215 ∧
    (∑ ij ∈ ({(flat,flat),(flat,flat)} : Finset (Shape × Shape)),
      direction 9 3 (multiplicity both) ij.1 ij.2) = 64/243 := by
  have hq : 5 ∈ heads 135 := mem_heads.mpr (by decide)
  have hq' : 3 ∈ heads 9 := mem_heads.mpr (by decide)
  have h := (ratio_cross 135 le_rfl).1
  rw [Y3pair_eq _ (by decide)] at h
  rw [directions skew_reduced skew'_reduced hq,directions flat_reduced flat_reduced hq',
    direction_eq skew_reduced skew'_reduced hq,direction_eq flat_reduced flat_reduced hq',
    h,E6_example.2.2.1,ite_eq_right (by decide : skew ≠ skew')]
  norm_num [κ,schedC]

end AC.Small
