import Std

namespace QuadraticCert

def MaximizesOn (feasible : α → Prop) (score : α → Rat) (candidate : α) : Prop :=
  feasible candidate ∧ ∀ x, feasible x → score x ≤ score candidate

/-- A feasible point that touches a globally maximizing upper branch is a global maximizer. -/
theorem maximize_of_centered_upper (feasible : α → Prop) (score branch error : α → Rat)
    (candidate : α) (hf : feasible candidate)
    (upper : ∀ x, feasible x → score x ≤ branch x)
    (touch : score candidate = branch candidate)
    (centered : ∀ x, feasible x → branch candidate - branch x = error x)
    (nonneg : ∀ x, feasible x → 0 ≤ error x) :
    MaximizesOn feasible score candidate := by
  refine ⟨hf, fun x hx => ?_⟩
  have hsub : 0 ≤ branch candidate - branch x := (centered x hx).symm ▸ nonneg x hx
  rw [touch]
  exact Rat.le_trans (upper x hx) ((Rat.le_iff_sub_nonneg _ _).mpr hsub)

end QuadraticCert
