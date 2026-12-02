import ThirdThreshold

namespace SharedCap.Controls

def profile (q₁ q₂ q₃ q₄ : Rat) : List Row :=
  [⟨5, q₁, 3 / 25⟩, ⟨3, q₂, 11 / 100⟩, ⟨2, q₃, 1 / 10⟩, ⟨0, q₄, 1 / 10⟩]

def totalCap : Rat := 13 / 50

def fixture : List Row := profile (3 / 25) (11 / 100) (3 / 100) 0

theorem fixture_valid : Valid fixture := by
  intro r hr
  simp only [fixture, profile, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl | rfl <;> decide +kernel

theorem profile_upper (q₁ q₂ q₃ q₄ : Rat) (h : Valid (profile q₁ q₂ q₃ q₄))
    (hQ : totalMass (profile q₁ q₂ q₃ q₄) ≤ totalCap) :
    totalLoss (profile q₁ q₂ q₃ q₄) ≤ 99 / 100 := by
  have hb := shared_cap_bound (profile q₁ q₂ q₃ q₄) totalCap 2 h hQ (by decide +kernel)
  have he : thresholdBound (profile q₁ q₂ q₃ q₄) totalCap 2 = 99 / 100 := by
    change thresholdBound (profile 0 0 0 0) totalCap 2 = 99 / 100
    decide +kernel
  rwa [he] at hb

theorem fixture_sorted : sorted fixture = fixture := by
  have h35 : (3 : Rat) ≤ 5 := by decide +kernel
  have h02 : (0 : Rat) ≤ 2 := by decide +kernel
  have h25 : (2 : Rat) ≤ 5 := by decide +kernel
  have h23 : (2 : Rat) ≤ 3 := by decide +kernel
  simp [sorted, fixture, profile, List.mergeSort, descending, h35, h02, h25, h23]

theorem fixture_sharp :
    totalMass fixture = totalCap ∧ totalLoss fixture = 99 / 100 ∧
      thresholdBound fixture totalCap 2 = 99 / 100 ∧ thirdCap fixture totalCap = some (99 / 100) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  rw [thirdCap, fixture_sorted]
  decide +kernel

theorem fixture_certified : totalLoss fixture ≤ 99 / 100 :=
  third_cap_sound fixture totalCap _ fixture_valid (by decide +kernel) fixture_sharp.2.2.2

def oldTotalCap : Rat := 1 / 5

theorem stale_cap_countercontrol :
    thirdCap fixture oldTotalCap = some (87 / 100) ∧
      thresholdBound fixture oldTotalCap 2 = 87 / 100 ∧
      oldTotalCap < totalMass fixture ∧
      thresholdBound fixture oldTotalCap 2 < totalLoss fixture := by
  refine ⟨?_, by decide +kernel, by decide +kernel, by decide +kernel⟩
  rw [thirdCap, fixture_sorted]
  decide +kernel

def tied : List Row :=
  [⟨1, 0, 1 / 5⟩, ⟨3, 1 / 10, 3 / 20⟩, ⟨3, 1 / 10, 1 / 4⟩, ⟨5, 1 / 5, 1 / 5⟩]

theorem tied_valid : Valid tied := by
  intro r hr
  simp only [tied, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl | rfl <;> decide +kernel

theorem tied_sorted : sorted tied =
    [⟨5, 1 / 5, 1 / 5⟩, ⟨3, 1 / 10, 3 / 20⟩, ⟨3, 1 / 10, 1 / 4⟩, ⟨1, 0, 1 / 5⟩] := by
  have h31 : ¬(3 : Rat) ≤ 1 := by decide +kernel
  have h53 : ¬(5 : Rat) ≤ 3 := by decide +kernel
  have h33 : (3 : Rat) ≤ 3 := Rat.le_refl
  simp [sorted, tied, List.mergeSort, descending, h31, h53, h33]

theorem tied_values :
    (sorted tied).map Row.loss = [5, 3, 3, 1] ∧
      totalMass tied = 2 / 5 ∧ totalLoss tied = 8 / 5 ∧
      thirdCap tied (2 / 5) = some (8 / 5) := by
  refine ⟨?_, by decide +kernel, by decide +kernel, ?_⟩
  · rw [tied_sorted]
    decide +kernel
  · rw [thirdCap, tied_sorted]
    decide +kernel

theorem tied_certified : totalLoss tied ≤ 8 / 5 :=
  third_cap_sound tied (2 / 5) _ tied_valid (by decide +kernel) tied_values.2.2.2

end SharedCap.Controls
