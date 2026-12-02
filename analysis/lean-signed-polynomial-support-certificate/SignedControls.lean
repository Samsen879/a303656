import TwoPoint

namespace SignedSupport.Controls

/-- The exact three-atom source fixture in #2809. -/
def sharp : List Atom := [⟨0, 1 / 2⟩, ⟨1, 1 / 4⟩, ⟨3, 1 / 4⟩]

def declaredBound : Rat := bound 1 (5 / 2) 7 (41 / 2)

def moments (xs : List Atom) : Rat × Rat × Rat × Rat :=
  (moment xs 1, moment xs 2, moment xs 3, moment xs 4)

theorem sharp_valid : Valid sharp := by
  intro a ha
  simp only [sharp, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl | rfl <;> decide +kernel

theorem sharp_values :
    moments sharp = (1, 5 / 2, 7, 41 / 2) ∧ support sharp = 1 / 2 ∧
      declaredBound = 1 / 2 ∧
      alpha 1 (5 / 2) 7 (41 / 2) = 4 / 3 ∧ beta 1 (5 / 2) 7 (41 / 2) = -1 / 3 := by
  decide +kernel

theorem sharp_contacts : Q (4 / 3) (-1 / 3) 0 = indicator 0 ∧
    Q (4 / 3) (-1 / 3) 1 = indicator 1 ∧ Q (4 / 3) (-1 / 3) 3 = indicator 3 := by
  decide +kernel

theorem sharp_proved_bound : declaredBound ≤ support sharp :=
  support_lower sharp sharp_valid
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem sharp_attains : support sharp = declaredBound := by
  decide +kernel

/-- The first–second extremizer has the same m,z and a smaller third. -/
def cauchy : List Atom := twoPoint 1 1 (5 / 2)

theorem cauchy_valid : Valid cauchy :=
  (twoPoint_attains 1 1 (5 / 2) (by decide +kernel) (by decide +kernel) (by decide +kernel)).1

theorem upper_third_countercontrol :
    moments cauchy = (1, 5 / 2, 25 / 4, 125 / 8) ∧
      moment cauchy 3 < 7 ∧ moment cauchy 4 ≤ 41 / 2 ∧
      support cauchy = 2 / 5 ∧ support cauchy < declaredBound := by
  decide +kernel

/-- A larger fourth with the same first three moments can have smaller support. -/
def largerFourth : List Atom := [⟨0, 9 / 16⟩, ⟨2, 3 / 8⟩, ⟨4, 1 / 16⟩]

theorem largerFourth_valid : Valid largerFourth := by
  intro a ha
  simp only [largerFourth, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl | rfl <;> decide +kernel

theorem lower_fourth_countercontrol :
    moments largerFourth = (1, 5 / 2, 7, 22) ∧ 41 / 2 < moment largerFourth 4 ∧
      support largerFourth = 7 / 16 ∧ support largerFourth < declaredBound := by
  decide +kernel

end SignedSupport.Controls
