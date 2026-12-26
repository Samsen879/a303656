module

public import A303656lean.SkewPanel

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid AC.Ratio

theorem coeff_single_example :
    Ratio.J 3 = 5/4 ∧ Ratio.J 9 = 9/2 ∧ Ratio.J 37 = 35/2 ∧
    Ratio.J 27 = 27/2 ∧ 0 < Ratio.J 45 ∧ JS 9 3 = 2 ∧ JS 9 9 = 6 := by
  have h := J_local (by decide : Nat.Prime 3) (by decide : 0 < 1)
  have h' := J_local (by decide : Nat.Prime 3) (by decide : 0 < 2)
  have l := J_local (by decide : Nat.Prime 37) (by decide : 0 < 1)
  have hd : 3 ∈ Nat.primeFactors 9 := Nat.mem_primeFactors.mpr (by decide)
  have e := JS_euler hd 0
  have e' := JS_euler hd 1
  norm_num [schedC] at h h' l
  rw [Nat.totient_prime_pow (by decide) (by decide)] at e e'
  norm_num at e e'
  exact ⟨h.2.1,h.2.2,l.2.1,h'.2.2,J_pos (by decide),e,e'⟩

theorem smooth3 : 3 ∈ smooth 135 9 :=
  mem_smooth.mpr ⟨by decide,by decide,Nat.primeFactors_mono (by decide) (by decide)⟩

theorem split_example :
    21 ∈ lows 135 5 ∧ 3 ∈ smooth 135 9 ∧ 7 ∈ clean 135 9 5 ∧
    (∀ u ∈ smooth 135 9, ∀ z ∈ clean 135 9 5, u*z=21 → u=3 ∧ z=7) ∧
    Gamma skew skew' 5 21 21 = 189/16 := by
  have hw : 7 ∈ clean 135 9 5 := mem_clean.mpr (by decide)
  have hp : 3 ∈ smooth 135 (joint skew skew' 5) := by rw [skew_low.2.2.2.2]; exact smooth3
  have hz : 7 ∈ clean 135 (joint skew skew' 5) 5 := by rw [skew_low.2.2.2.2]; exact hw
  refine ⟨mem_lows.mpr (by decide),smooth3,hw,fun _ hu _ h => split_unique hu smooth3 h hw,?_⟩
  have he := Gamma_split hp hp hz hz
  rw [skew_Gamma,Nat.gcd_self,show I 7 = 4/3 by
    rw [I,(by decide : Nat.Prime 7).primeFactors]
    norm_num [infl,schedC]] at he
  norm_num at he
  exact he

theorem Y3_example :
    skew ≠ skew' ∧ Y3 135 (count (multiplicity uneven)) = 128/2025 ∧
    Y3 3 (native 3) = 4/27 ∧ Y3 3 (native 3) ≤ Y3 9 (native 3) ∧
    ¬RatioCondition 3 (4/27) := by
  refine ⟨by decide,(Y3_finite uneven_data.1).trans uneven_data.2.2,?_,
    Y3_mono 3 (by decide : 3 ≤ 9), mt (P113 ..).mpr cut_example.2.2.2.1⟩
  rw [Y3_native,joint3,bill7]

theorem ratio_tail_nonempty :
    Beyond (10^7) {large} ∧ 0 < Y3 large.grid.D (count (multiplicity {large})) ∧
    Y3 large.grid.D (count (multiplicity {large})) ≤ Y3 large.grid.D (native (10^7)) := by
  rw [Y3_finite (M := large.grid.D) (V := {large}) (by simp),Y3_native]
  exact ⟨actual_tail_nonempty.1,actual_tail_nonempty.2.1,
    tailBill_mono (singleton_subset_iff.mpr (mem_jointCut.mpr ⟨by decide,le_rfl⟩))⟩

theorem ratio_cross (M : ℕ) (hm : 135 ≤ M) :
    Y3pair M 5 (count (multiplicity uneven)) skew skew' = 4/405 ∧
    (∀ u ∈ smooth M (joint skew skew' 5), ∀ v ∈ smooth M (joint skew skew' 5),
      0 ≤ outer M 5 (count (multiplicity uneven)) skew skew' u v) ∧
    (∃ u ∈ smooth M (joint skew skew' 5), ∃ v ∈ smooth M (joint skew skew' 5),
      0 < outer M 5 (count (multiplicity uneven)) skew skew' u v) := by
  have hq : 5 ∈ heads M := mem_heads.mpr ⟨by decide,by decide,le_trans (by decide : 5 ≤ 135) hm⟩
  have hs := shape31.1
  have ht := skew'_data.1
  have hn : skew ≠ skew' := by decide
  have he : p31.grid ≠ p271.grid := fun h => hn
    (hs.symm.trans ((congrArg Grid.shape h).trans ht))
  have hb (p : IP) (s : Shape) (h : p ∈ uneven) (h' : p.grid.shape = s) :
      p.grid ∈ band M 5 s := by
    rw [mem_band,mem_cells]
    exact ⟨⟨p.valid,(uneven_data.1 p h).trans hm⟩,uneven_data.2.1 p h,h'⟩
  have hp := hb p31 skew (by simp [uneven]) hs
  have hp' := hb p271 skew' (by simp [uneven]) ht
  have occ (A : Grid) (h : multiplicity uneven A ≠ 0) : A = p31.grid ∨ A = p271.grid := by
    obtain ⟨p,hp,rfl⟩ := occupied h
    simp only [uneven,mem_insert,mem_singleton] at hp
    rcases hp with rfl|rfl <;> simp
  have eq : Y3pair M 5 (count (multiplicity uneven)) skew skew' = 4/405 := by
    rw [Y3pair_eq _ (mem_heads.mp hq).1,pairCost_eq skew_reduced skew'_reduced hq,
      sum_eq_single_of_mem _ hp]
    · rw [sum_eq_single_of_mem _ hp']
      · simp [multiplicity,agreeCell,uneven,filter_insert,filter_singleton,he,he.symm,
          skew_cross.1]
      · intro B hb hn'
        have h0 : multiplicity uneven B = 0 := by
          by_contra h
          obtain rfl := (occ B h).resolve_right hn'
          exact hn (hs.symm.trans (mem_band.mp hb).2.2)
        simp [h0]
    · intro A ha hn'
      have h0 : multiplicity uneven A = 0 := by
        by_contra h
        obtain rfl := (occ A h).resolve_left hn'
        exact hn ((mem_band.mp ha).2.2.symm.trans ht)
      simp [h0]
  refine ⟨eq,fun _ hu _ hv => outer_nonneg skew_reduced skew'_reduced hq hu hv
    (multiplicity_nonneg _),?_⟩
  have hh : 0 < Y3pair M 5 (count (multiplicity uneven)) skew skew' := by rw [eq]; norm_num
  unfold Y3pair at hh
  by_contra! hn'
  exact hh.not_ge (sum_nonpos fun u hu => sum_nonpos (hn' u hu))

end AC.Small
