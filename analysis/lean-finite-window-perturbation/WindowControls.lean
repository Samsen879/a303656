import Perturbation

namespace WindowPerturb.Controls

open SignedSupport (moment support)

/-- The three weighted rows from the published synthetic control. -/
def rows : List Row :=
  [Row.ofCounts (1 / 2) [(0, 1)], Row.ofCounts (1 / 4) [(1, 2)],
    Row.ofCounts (1 / 4) [(3, 2 / 3)]]

theorem rows_valid : Valid rows := by
  intro r hr
  simp only [rows, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl
  all_goals
    apply of_counts_valid
    · decide +kernel
    · intro p hp
      simp only [List.mem_singleton] at hp
      subst p
      decide +kernel

theorem measured_moments :
    moment (sourceAtoms rows) 1 = 1 ∧ moment (scoreAtoms rows) 1 = 1 ∧
      moment (sourceAtoms rows) 2 = 5 / 2 ∧ moment (scoreAtoms rows) 2 = 2 ∧
      signedDrop rows = 1 / 2 ∧ support (sourceAtoms rows) = 1 / 2 ∧
      support (scoreAtoms rows) = 1 / 2 := by
  decide +kernel

def good : Budget := ⟨39 / 40, 5 / 2, 1 / 2, 1 / 20, 1 / 20⟩

theorem good_verified : Verified rows good := by
  constructor <;> decide +kernel

theorem good_value : good.cap = 21 / 10 ∧ good.floor = 507 / 1120 ∧
    good.check = some (507 / 1120) := by
  decide +kernel

theorem good_certified : (507 / 1120 : Rat) ≤ support (sourceAtoms rows) :=
  certified_floor rows rows_valid good good_verified good_value.2.2

theorem old_floor_certified : (20 / 51 : Rat) ≤ support (sourceAtoms rows) := by
  have h := (finite_coarse_floor rows rows_valid good good_verified (m := 1)
    (by decide +kernel) (by decide +kernel)).2
  have he : (1 : Rat)^2 / good.oldCap = 20 / 51 := by decide +kernel
  rwa [he] at h

theorem published_coarse_certified : (2 / 5 : Rat) ≤ support (sourceAtoms rows) := by
  have h := (cauchy_with_bounds (sourceAtoms rows) (source_valid rows rows_valid)
    (m := 1) (U := 5 / 2) (by decide +kernel) (by decide +kernel) (by decide +kernel)).2
  have he : (1 : Rat)^2 / (5 / 2) = 2 / 5 := by decide +kernel
  rwa [he] at h

theorem good_nominal_improves : (2 / 5 : Rat) < 507 / 1120 := by
  have h := (nominal_improvement_iff good 1 (by decide +kernel) (by decide +kernel)).mpr
    (by decide +kernel)
  have he : (1 : Rat)^2 / good.oldUpper = 2 / 5 := by decide +kernel
  rwa [he, good_value.2.1] at h

theorem good_finite_improves : (20 / 51 : Rat) < 507 / 1120 := by
  have h := (finite_improvement_iff good 1 (by decide +kernel) (by decide +kernel)).mpr
    (by decide +kernel)
  have he : (1 : Rat)^2 / good.oldCap = 20 / 51 := by decide +kernel
  rwa [he, good_value.2.1] at h

def overBudget : Budget := { good with errorD := 3 / 5 }

theorem over_budget_verified : Verified rows overBudget := by
  constructor <;> decide +kernel

theorem over_budget_check :
    overBudget.check = some (1521 / 4240) ∧
    overBudget.oldCap < overBudget.cap ∧ overBudget.floor ≤ (1 : Rat)^2 / overBudget.oldCap := by
  decide +kernel

theorem over_budget_certified : (1521 / 4240 : Rat) ≤ support (sourceAtoms rows) :=
  certified_floor rows rows_valid overBudget over_budget_verified over_budget_check.1

def thinMargin : Budget := { good with errorD := 2 / 5 }

theorem thin_margin_rejected_by_comparator :
    thinMargin.cap < thinMargin.oldCap ∧
    ¬ ((1 : Rat)^2 / thinMargin.oldCap < thinMargin.floor) := by
  refine ⟨by decide +kernel, ?_⟩
  intro h
  have ht := (finite_improvement_iff thinMargin 1 (by decide +kernel) (by decide +kernel)).mp h
  have hn : ¬ ((1 : Rat)^2 * thinMargin.netDrop >
      thinMargin.oldCap * ((1 : Rat)^2 - thinMargin.firstLow ^ 2)) := by decide +kernel
  exact hn ht

def zeroCap : Budget := ⟨39 / 40, 5 / 2, 5 / 2, 0, 0⟩
def negativeCap : Budget := ⟨39 / 40, 5 / 2, 3, 0, 0⟩

theorem invalid_caps :
    zeroCap.cap = 0 ∧ negativeCap.cap = -1 / 2 ∧
      zeroCap.check = none ∧ negativeCap.check = none := by
  refine ⟨by decide +kernel, by decide +kernel, ?_, ?_⟩
  · exact reject_nonpositive_cap zeroCap (by decide +kernel)
  · exact reject_nonpositive_cap negativeCap (by decide +kernel)

theorem invalid_no_verified_witness : ¬ Verified rows zeroCap ∧ ¬ Verified rows negativeCap :=
  ⟨fun h => invalid_cap_impossible rows rows_valid zeroCap (by decide +kernel) h (by decide +kernel),
    fun h => invalid_cap_impossible rows rows_valid negativeCap (by decide +kernel) h (by decide +kernel)⟩

def falsePositive : Row := ⟨0, 1, 1 / 2⟩

theorem source_zero_countercontrol :
    ¬ falsePositive.Valid ∧ support (sourceAtoms [falsePositive]) = 0 ∧
      support (scoreAtoms [falsePositive]) = 1 / 2 := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    obtain ⟨_, _, _, he⟩ := h
    have hf := he.mpr (by decide +kernel)
    have hz : ¬ 0 < falsePositive.source := by decide +kernel
    exact hz hf
  · decide +kernel
  · decide +kernel

end WindowPerturb.Controls
