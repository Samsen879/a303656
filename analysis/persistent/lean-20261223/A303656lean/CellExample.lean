module

public import A303656lean.JointCut
public import A303656lean.Prices

/-! Nonempty joint cuts, an ordered cross term, and strict increase. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset

theorem D7 : p7.grid.D = 3 := by rw [square7]; decide
theorem D19 : p19.grid.D = 9 := by rw [sq19]; decide

theorem joint3 : jointCut 3 3 = {p7} := by
  ext p
  rw [mem_jointCut,mem_singleton]
  constructor
  · rintro ⟨_,hle⟩
    have hh : p.h = 3 := by
      have h : p.h ≤ 3 := p.grid.h_le_D.trans hle
      have ho := Nat.odd_iff.mp p.h_odd
      have hn := p.h_ne_one
      omega
    have hd : p.val ∣ 9^3 - 1 := by
      rw [order_dvd_sub p 3 _ (by decide),Nat.cast_ofNat]
      exact dvd_of_eq hh
    rw [show 9^3-1 = (2^3 * 7) * 13 by decide] at hd
    have hm := p.mod4
    have hg := p.ge_seven
    rcases p.prime.dvd_mul.mp hd with hd|hd
    · rcases p.prime.dvd_mul.mp hd with hd|hd
      · have := Nat.le_of_dvd (by decide : 0 < 2) (p.prime.dvd_of_dvd_pow hd)
        omega
      · exact Subtype.ext ((Nat.prime_dvd_prime_iff_eq p.prime (by decide)).mp hd)
    · have := (Nat.prime_dvd_prime_iff_eq p.prime (by decide)).mp hd
      omega
  · rintro rfl
    exact ⟨by decide,D7.le⟩

theorem count3 : nativeCount 3 square3 = 1 := by
  have hc : square3 ∈ cells 3 := by
    rw [← square7,mem_cells]
    exact ⟨p7.valid,D7.le⟩
  rw [← jointCut_multiplicity hc,joint3]
  simp [multiplicity,agreeCell,filter_singleton,square7]

theorem price719 :
    p7.grid.C p19.grid 3 (1 / p7.grid.H) (1 / p19.grid.H) = 1/27 ∧
    p7.grid.star p19.grid 3 = 1/27 ∧
    p7.grid.star p7.grid 3 = 1/9 ∧
    p7.grid.core p7.grid 3 = 1/9 := by
  have h₁ : p7.grid.star p19.grid 3 = 1/27 := by
    rw [Grid.star,numerator,shared,low7,low19,square7,sq19]
    norm_num [relative,common,square3,square9,H]
  rw [C_eq_star,h₁,star_diag,core_diag,remD,low7,primary7,square7]
  norm_num [D,square3,H]

theorem strict719 :
    Beyond 3 both ∧ tailBill {p7} = 4/27 ∧ tailBill both = 64/243 ∧
    tailBill {p7} < tailBill both ∧
    tailBill both = cellBill (cells 9) (multiplicity both) ∧
    (∀ M : ℕ, 9 ≤ M → both ⊆ jointCut 3 M) := by
  have hb : Beyond 3 both := fun p _ => p.property.2.1
  have hm : ∀ p ∈ both, p.grid.D ≤ 9 := by simp [both,D7,D19]
  have hs := (ssubset_iff_of_subset seven_sub).mpr
    ⟨p19,by simp [both],by simp [ne719.symm]⟩
  exact ⟨hb,bill7,both_price,tailBill_strict hs,group_cells hm,
    fun _ h p hp => mem_jointCut.mpr ⟨hb p hp,(hm p hp).trans h⟩⟩

theorem cut_example :
    jointCut 3 3 = {p7} ∧ nativeCount 3 square3 = 1 ∧
    cellBill (cells 3) (nativeCount 3) = 4/27 ∧
    (¬TailBound 3 (4/27)) ∧ (¬∀ M : ℕ, 1 ≤ M → cellBill (cells M) (nativeCount 3) ≤ 4/27) := by
  have h : ¬TailBound 3 (4/27) := by
    intro hc
    exact (not_lt_of_ge bill7.ge) (hc {p7} (fun p _ => p.property.2.1))
  refine ⟨joint3,count3,?_,h,mt (tail_iff_joint ..).mpr h⟩
  rw [← jointCut_bill,joint3,bill7]

theorem duplicate_cell :
    (2:ℝ)*2*square3.edge square3 = 4*(4/27 : ℝ) := by
  rw [← square7,edge,ite_eq_left rfl,top7,price719.2.2.2]
  norm_num [κ,schedC]

end AC.Small
