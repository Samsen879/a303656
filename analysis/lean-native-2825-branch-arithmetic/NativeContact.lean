import NativeCertificate

namespace Native2825

open QuadraticCert

theorem label_and_direction_checks :
    tags = [8, 14, 28, 32, 34, 52, 86, 106] ∧ firstProfile = 7 / 480 ∧
    phaseMasses.sum = 1 ∧
    sumRat phases (fun i => phaseMasses[i]?.getD 0 * g₁ i) = 0 ∧
    sumRat phases (fun i => phaseMasses[i]?.getD 0 * g₂ i) = 0 := by
  decide +kernel

theorem row_menu_count : (rowChoices phases).length = 37 := by
  decide +kernel

theorem seed_contact : directedScore seed = branch.eval seed := by
  decide +kernel

theorem replay_contact : directedScore candidate = replayValue := by
  decide +kernel

theorem finite_directed_maximum : MaximizesOn InTriangle directedScore candidate :=
  finite_directed_maximum_of_contact replay_contact

theorem finite_directed_upper_everywhere (p : Point) : directedScore p ≤ replayValue :=
  Rat.le_trans (branch_dominates p) (global_branch_maximum p)

end Native2825
