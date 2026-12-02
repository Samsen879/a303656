import Quadratic

namespace QuadraticCert

private theorem min_le_left (a b : Rat) : min a b ≤ a := by
  rw [Rat.min_def]
  split
  next => exact Rat.le_refl
  next h => exact Rat.le_of_lt (Rat.not_le.mp h)

private theorem min_le_right (a b : Rat) : min a b ≤ b := by
  rw [Rat.min_def]
  split
  next h => exact h
  next => exact Rat.le_refl

/-- The base branch makes the lower envelope nonempty. -/
def envelope (base : Quadratic) : List Quadratic → Point → Rat
  | [], p => base.eval p
  | q :: qs, p => min (q.eval p) (envelope base qs p)

theorem envelope_le_branch (base : Quadratic) (others : List Quadratic)
    (chosen : Quadratic) (h : chosen ∈ base :: others) (p : Point) :
    envelope base others p ≤ chosen.eval p := by
  induction others with
  | nil =>
    have he : chosen = base := by simpa using h
    subst chosen
    exact Rat.le_refl
  | cons q qs ih =>
    change min (q.eval p) (envelope base qs p) ≤ chosen.eval p
    rcases List.mem_cons.mp h with he | ht
    · subst chosen
      exact Rat.le_trans (min_le_right _ _) (ih List.mem_cons_self)
    · rcases List.mem_cons.mp ht with he | hm
      · subst chosen
        exact min_le_left _ _
      · exact Rat.le_trans (min_le_right _ _) (ih (List.mem_cons_of_mem base hm))

def checkCandidate (base : Quadratic) (others : List Quadratic)
    (chosen : Quadratic) (candidate : Point) : Bool :=
  decide (chosen ∈ base :: others) &&
    decide (envelope base others candidate = chosen.eval candidate) &&
    chosen.checkCenter candidate && chosen.form.checkPSD

theorem check_candidate_iff (base : Quadratic) (others : List Quadratic)
    (chosen : Quadratic) (candidate : Point) :
    checkCandidate base others chosen candidate = true ↔
      chosen ∈ base :: others ∧ envelope base others candidate = chosen.eval candidate ∧
        chosen.Centered candidate ∧ chosen.form.PSD := by
  simp [checkCandidate, Quadratic.check_center_iff, Form.check_psd_iff, and_assoc]

/-- A successful local certificate proves a global maximum of the finite envelope. -/
theorem maximize_envelope_of_check (base : Quadratic) (others : List Quadratic)
    (chosen : Quadratic) (candidate : Point) (h : checkCandidate base others chosen candidate = true) :
    ∀ p, envelope base others p ≤ envelope base others candidate := by
  obtain ⟨hm, ht, hc, hp⟩ := (check_candidate_iff base others chosen candidate).mp h
  have hb := Quadratic.maximize_of_quadratic_upper (fun _ => True) (envelope base others)
    chosen candidate trivial (fun p _ => envelope_le_branch base others chosen hm p) ht hc hp
  exact fun p => hb.2 p trivial

end QuadraticCert
