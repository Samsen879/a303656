import ConditionalBounds

namespace ConditionalBounds

def restrict (B : Branch α) (pick : α → Bool) : Branch α :=
  { B with eligible := fun a => B.eligible a && pick a }

theorem splitMass (M : Model α) (test pick : α → Bool) :
    M.mass test =
      M.mass (fun a => test a && pick a) + M.mass (fun a => test a && !(pick a)) := by
  cases M with
  | mk atoms w =>
    induction atoms with
    | nil => simp [Model.mass, Rat.zero_add]
    | cons a rest ih =>
      simp only [Model.mass, List.foldr_cons] at *
      rw [ih]
      cases test a <;> cases pick a <;>
        simp [Rat.zero_add, Rat.add_assoc, Rat.add_left_comm]

theorem splitEligible (M : Model α) (B : Branch α) (pick : α → Bool) :
    M.mass B.eligible =
      M.mass (restrict B pick).eligible + M.mass (restrict B (fun a => !(pick a))).eligible :=
  splitMass M B.eligible pick

theorem restrictSurvives (B : Branch α) (pick : α → Bool) :
    (restrict B pick).survives = fun a => B.survives a && pick a := by
  funext a
  change ((B.eligible a && pick a) && !(B.rejectLeft a || B.rejectRight a)) =
    ((B.eligible a && !(B.rejectLeft a || B.rejectRight a)) && pick a)
  cases B.eligible a <;> cases pick a <;> cases B.rejectLeft a <;> cases B.rejectRight a <;> decide

theorem splitSurviving (M : Model α) (B : Branch α) (pick : α → Bool) :
    M.mass B.survives =
      M.mass (restrict B pick).survives + M.mass (restrict B (fun a => !(pick a))).survives := by
  rw [restrictSurvives, restrictSurvives]
  exact splitMass M B.survives pick

private theorem massRatio (M : Model α) (B : Branch α) (positive : 0 < M.mass B.eligible) :
    M.mass B.eligible * conditional M B = M.mass B.survives := by
  unfold conditional
  rw [Rat.mul_comm, Rat.div_mul_cancel (Rat.ne_of_gt positive)]

/-- Exact recombination, with the two conditional proportions weighted by
their eligible masses in the parent. -/
theorem conditionalRecombine (M : Model α) (B : Branch α) (pick : α → Bool)
    (yes : 0 < M.mass (restrict B pick).eligible)
    (no : 0 < M.mass (restrict B (fun a => !(pick a))).eligible) :
    conditional M B =
      (M.mass (restrict B pick).eligible * conditional M (restrict B pick) +
        M.mass (restrict B (fun a => !(pick a))).eligible *
          conditional M (restrict B (fun a => !(pick a)))) / M.mass B.eligible := by
  rw [massRatio _ _ yes, massRatio _ _ no, ← splitSurviving M B pick]
  rfl

inductive BoundTree (α : Type u) where
  | leaf (lower upper : Rat)
  | fork (pick : α → Bool) (yes no : BoundTree α)

def BoundTree.Valid (M : Model α) (B : Branch α) : BoundTree α → Prop
  | .leaf lo hi => 0 < M.mass B.eligible ∧ lo ≤ conditional M B ∧ conditional M B ≤ hi
  | .fork pick yes no =>
    yes.Valid M (restrict B pick) ∧ no.Valid M (restrict B (fun a => !(pick a)))

/-- Carry absolute survivor-mass endpoints through the tree. Normalize only
after adding disjoint child contributions. -/
def BoundTree.totals (M : Model α) (B : Branch α) : BoundTree α → Rat × Rat
  | .leaf lo hi => (M.mass B.eligible*lo, M.mass B.eligible*hi)
  | .fork pick yes no =>
    let a := yes.totals M (restrict B pick)
    let b := no.totals M (restrict B (fun a => !(pick a)))
    (a.1+b.1, a.2+b.2)

private theorem addLE {a b c d : Rat} (h₁ : a ≤ b) (h₂ : c ≤ d) :
    a+c ≤ b+d :=
  Rat.le_trans ((Rat.add_le_add_right (c := c)).mpr h₁)
    ((Rat.add_le_add_left (c := b)).mpr h₂)

theorem BoundTree.totalsSound (M : Model α) (B : Branch α) (tree : BoundTree α)
    (valid : tree.Valid M B) :
    0 < M.mass B.eligible ∧
      (tree.totals M B).1 ≤ M.mass B.survives ∧ M.mass B.survives ≤ (tree.totals M B).2 := by
  induction tree generalizing B with
  | leaf lo hi =>
    obtain ⟨hp, hlo, hhi⟩ := valid
    refine ⟨hp, ?_, ?_⟩
    · exact (massRatio M B hp) ▸ Rat.mul_le_mul_of_nonneg_left hlo (Rat.le_of_lt hp)
    · exact (massRatio M B hp) ▸ Rat.mul_le_mul_of_nonneg_left hhi (Rat.le_of_lt hp)
  | fork pick a b ihA ihB =>
    obtain ⟨va, vb⟩ := valid
    obtain ⟨ha, la, ua⟩ := ihA _ va
    obtain ⟨hb, lb, ub⟩ := ihB _ vb
    refine ⟨?_, ?_, ?_⟩
    · rw [splitEligible M B pick]
      have step : M.mass (restrict B pick).eligible ≤
          M.mass (restrict B pick).eligible + M.mass (restrict B (fun a => !(pick a))).eligible := by
        simpa only [Rat.add_zero] using addLE (Rat.le_refl (a := M.mass (restrict B pick).eligible))
          (Rat.le_of_lt hb)
      exact Rat.not_le.mp (fun h => (Rat.not_le.mpr ha) (Rat.le_trans step h))
    · rw [splitSurviving M B pick]
      exact addLE la lb
    · rw [splitSurviving M B pick]
      exact addLE ua ub

theorem BoundTree.recombineBounds (M : Model α) (B : Branch α) (tree : BoundTree α)
    (valid : tree.Valid M B) :
    (tree.totals M B).1 / M.mass B.eligible ≤ conditional M B ∧
      conditional M B ≤ (tree.totals M B).2 / M.mass B.eligible := by
  obtain ⟨hp, hlo, hhi⟩ := tree.totalsSound M B valid
  have hInv := Rat.le_of_lt (Rat.inv_pos.mpr hp)
  unfold conditional
  simp only [Rat.div_def]
  exact ⟨Rat.mul_le_mul_of_nonneg_right hlo hInv, Rat.mul_le_mul_of_nonneg_right hhi hInv⟩

end ConditionalBounds
