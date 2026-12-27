module

public import A303656lean.CutLimit
public import A303656lean.PlusExample

/-! Direct tests of the integral and limit readings, including a repeated
breakpoint, two distinct primes, and the failure of a too small bound. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset MeasureTheory Filter Topology

theorem leb_example :
    IntegrableOn (fun z => (∑ i, weights i * bit (z ≤ heights i))^2) (Set.Ici 0) ∧
    (∫ z in Set.Ici (0 : ℝ), (∑ i, weights i * bit (z ≤ heights i))^2) = 51 ∧
    Energy.Jreal 9 (multiplicity both) = 64/243 ∧
    Energy.Jreal 3 (E1 3) = 4/27 ∧ Ratio.Y3 3 (Ratio.native 3) = 4/27 := by
  have h := stair_lebesgue univ heights weights (by intro i _; unfold heights; split <;> norm_num)
  have e : Energy.Jreal 3 (E1 3) = 4/27 := (Energy.Jreal_eq ..).trans E2_example.2.1
  exact ⟨h.1,h.2.trans stair_example,(Energy.Jreal_eq ..).trans E2_example.1,e,
    (E2_Y3 3 3).symm.trans e⟩

theorem limit_both :
    Tendsto (fun M => Energy.Jreal M (multiplicity both)) atTop (𝓝 (64/243)) ∧
    Tendsto (fun M => Ratio.Y3 M (Ratio.count (multiplicity both))) atTop (𝓝 (64/243)) ∧
    Tendsto (fun M => Positive.Tplus M (multiplicity both)) atTop (𝓝 (64/243)) ∧
    ¬∃ l ≤ (4:ℝ)/27, Tendsto (fun M => Positive.Tplus M (E1 3)) atTop (𝓝 l) := by
  have h := E2_Y3_panel both
  rw [both_price] at h
  have hp := Positive.E3_limit_panel both
  have hh := Positive.Tplus_panel (M := 9) (V := both) (by simp [both,D7,D19])
  rw [← hh,E3_example.1] at hp
  exact ⟨h.1,h.2,hp,mt (Positive.E3_limit ..).mpr E3_example.2.2.2⟩

end AC.Small
