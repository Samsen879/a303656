import NativeData

namespace Native2825

open QuadraticCert

def g₁ (i : Nat) : Rat := lookup direction1 i 0
def g₂ (i : Nat) : Rat := lookup direction2 i 0

def weightsAt (p : Point) : Nat → Rat := phaseWeight g₁ g₂ p

def branch : Quadratic := asQuadratic (prefixEdges ++ selectedEdges phases tailKinds) g₁ g₂

def directedScore (p : Point) : Rat := directed phases prefixEdges tailKinds (weightsAt p)

/-- The exact weight constraints used for the published positivity triangle. -/
def InTriangle (p : Point) : Prop := ∀ i ∈ phases, (1 / 2 : Rat) ≤ weightsAt p i

theorem candidate_interior : ∀ i ∈ phases, (1 / 2 : Rat) < weightsAt candidate i := by
  have h : phases.all (fun i => decide ((1 / 2 : Rat) < weightsAt candidate i)) = true := by
    decide +kernel
  simpa using h

theorem triangle_membership : InTriangle candidate :=
  fun i hi => Rat.le_of_lt (candidate_interior i hi)

def crossSide (u v p : Point) : Rat :=
  (v.x - u.x) * (p.y - u.y) - (v.y - u.y) * (p.x - u.x)

theorem vertex_and_side_checks :
    vertices = [⟨21 / 13, -21 / 26⟩, ⟨-105 / 16, 105 / 16⟩, ⟨-105 / 64, 0⟩] ∧
    (vertices.zip (vertices.drop 1 ++ vertices.take 1)).all
      (fun (u, v) => decide (0 < crossSide u v candidate)) = true := by
  decide +kernel

theorem coefficients_match : branch = reportedQuadratic := by
  decide +kernel

theorem branch_centered : branch.Centered candidate := by
  rw [coefficients_match, ← Quadratic.check_center_iff]
  decide +kernel

theorem branch_pd_checks : 0 < branch.form.a ∧ 0 < branch.form.det := by
  rw [coefficients_match]
  decide +kernel

theorem branch_psd_check : branch.form.checkPSD = true :=
  (Form.check_psd_true _).mpr (Or.inl ⟨branch_pd_checks.1, Rat.le_of_lt branch_pd_checks.2⟩)

theorem branch_psd : branch.form.PSD :=
  (Form.check_psd_iff _).mp branch_psd_check

def stationaryOf (q : Quadratic) : Point :=
  let h := q.linearX / 2
  let j := q.linearY / 2
  ⟨(q.form.c * h - q.form.b * j) / q.form.det,
    (q.form.a * j - q.form.b * h) / q.form.det⟩

theorem stationary_formula : candidate = stationaryOf branch := by
  rw [coefficients_match]
  decide +kernel

theorem branch_value_exact : branch.eval candidate = replayValue := by
  rw [coefficients_match]
  decide +kernel

theorem published_brackets :
    (-145498855289 / 1000000000000 : Rat) ≤ candidate.x ∧
    candidate.x ≤ -145498855288 / 1000000000000 ∧
    (452247746242 / 1000000000000 : Rat) ≤ candidate.y ∧
    candidate.y ≤ 452247746243 / 1000000000000 ∧
    (31255556441 / 1000000000000000 : Rat) ≤ replayValue ∧
    replayValue ≤ 31255556442 / 1000000000000000 := by
  decide +kernel

def perturbed : Point := ⟨candidate.x + 1 / 1000000, candidate.y⟩

theorem perturbation_rejected : branch.checkCenter perturbed = false := by
  rw [coefficients_match]
  decide +kernel

theorem legal_selected_branch : Legal phases tailKinds := by
  apply (check_legal_iff phases tailKinds).mp
  decide +kernel

theorem branch_dominates (p : Point) : directedScore p ≤ branch.eval p := by
  unfold directedScore branch weightsAt
  rw [quadratic_as_credit]
  exact directed_le_branch phases prefixEdges tailKinds legal_selected_branch _

theorem global_branch_maximum (p : Point) : branch.eval p ≤ replayValue := by
  rw [← branch_value_exact]
  have h := Quadratic.maximize_of_quadratic_upper (fun _ => True) branch.eval branch candidate trivial
    (fun _ _ => Rat.le_refl) rfl branch_centered branch_psd
  exact h.2 p trivial

/-- Transfer of the already proved upper branch, with a separately checked exact contact. -/
theorem finite_directed_maximum_of_contact (hContact : directedScore candidate = replayValue) :
    MaximizesOn InTriangle directedScore candidate :=
  Quadratic.maximize_of_quadratic_upper InTriangle directedScore branch candidate
    triangle_membership (fun p _ => branch_dominates p) (hContact.trans branch_value_exact.symm)
    branch_centered branch_psd

end Native2825
