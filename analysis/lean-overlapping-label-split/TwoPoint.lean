import SignedSupport

namespace SignedSupport

theorem cauchy_support (xs : List Atom) (h : Valid xs) {m z : Rat}
    (hz : 0 < z) (hmom : moment xs 1 = m) (hzom : moment xs 2 = z) :
    m ^ 2 / z ≤ support xs := by
  let t := m / z
  have ht : t * z = m := Rat.div_mul_cancel (Rat.ne_of_gt hz)
  have hsq : t ^ 2 * z = t * m := by
    calc
      t ^ 2 * z = t * (t * z) := by grind
      _ = t * m := by rw [ht]
  have hval : m ^ 2 / z = t * m := by
    dsimp [t]
    rw [Rat.div_def, Rat.div_def]
    grind
  have heval := eval_le_support xs h t 0
  rw [hmom, hzom] at heval
  unfold eval at heval
  rw [hval]
  grind

private theorem integral_zero (xs : List Atom) : integral xs (fun _ => 0) = 0 := by
  induction xs <;> simp_all [integral, Rat.mul_zero, Rat.zero_add]

theorem centered_cubic (xs : List Atom) (t : Rat) :
    integral xs (fun x => x * (x - t) ^ 2) =
      moment xs 3 - 2 * t * moment xs 2 + t ^ 2 * moment xs 1 := by
  induction xs with
  | nil => simp [integral, moment, Rat.mul_zero, Rat.zero_add, Rat.sub_eq_add_neg] <;> decide +kernel
  | cons a xs ih =>
    simp only [integral, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    simp only [moment, integral, List.map_cons, List.sum_cons]
    grind

theorem cauchy_third (xs : List Atom) (h : Valid xs) {m z : Rat}
    (hm : 0 < m) (hmom : moment xs 1 = m) (hzom : moment xs 2 = z) :
    z ^ 2 / m ≤ moment xs 3 := by
  let t := z / m
  have ht : t * m = z := Rat.div_mul_cancel (Rat.ne_of_gt hm)
  have hsq : t ^ 2 * m = t * z := by
    calc
      t ^ 2 * m = t * (t * m) := by grind
      _ = t * z := by rw [ht]
  have hval : z ^ 2 / m = t * z := by
    dsimp [t]
    rw [Rat.div_def, Rat.div_def]
    grind
  have hnonneg : integral xs (fun _ => 0) ≤ integral xs (fun x => x * (x - t) ^ 2) :=
    integral_mono xs (fun a ha => (h a ha).2) (fun a ha =>
      Rat.mul_nonneg (h a ha).1 Lean.Grind.OrderedRing.sq_nonneg)
  rw [integral_zero, centered_cubic, hmom, hzom, hsq] at hnonneg
  rw [hval]
  grind

/-- The mass q is split between zero and the positive height z/m. -/
def twoPoint (q m z : Rat) : List Atom :=
  [⟨0, q - m ^ 2 / z⟩, ⟨z / m, m ^ 2 / z⟩]

theorem twoPoint_attains (q m z : Rat) (hm : 0 < m) (hz : 0 < z)
    (hcap : m ^ 2 / z ≤ q) :
    Valid (twoPoint q m z) ∧
      integral (twoPoint q m z) (fun _ => 1) = q ∧
      support (twoPoint q m z) = m ^ 2 / z ∧
      moment (twoPoint q m z) 1 = m ∧ moment (twoPoint q m z) 2 = z ∧
      moment (twoPoint q m z) 3 = z ^ 2 / m := by
  let t := z / m
  let p := m ^ 2 / z
  have hpt : 0 < t := Rat.mul_pos hz (Rat.inv_pos.mpr hm)
  have hp : 0 < p := Rat.mul_pos (Rat.pow_pos hm) (Rat.inv_pos.mpr hz)
  have ht : t * m = z := Rat.div_mul_cancel (Rat.ne_of_gt hm)
  have hpz : p * z = m ^ 2 := Rat.div_mul_cancel (Rat.ne_of_gt hz)
  have h1 : p * t = m := by
    apply cancel_right (Rat.ne_of_gt hm)
    rw [Rat.mul_assoc, ht, hpz, Rat.pow_succ _ 1, Rat.pow_one]
  have h2 : p * t ^ 2 = z := by
    calc
      p * t ^ 2 = (p * t) * t := by grind
      _ = z := by rw [h1, Rat.mul_comm, ht]
  have h3 : p * t ^ 3 = z ^ 2 / m := by
    calc
      p * t ^ 3 = (p * t ^ 2) * t := by grind
      _ = z ^ 2 / m := by
        rw [h2]
        dsimp [t]
        rw [Rat.div_def, Rat.div_def]
        grind
  have hq : 0 ≤ q - p := (Rat.le_iff_sub_nonneg _ _).mp hcap
  change Valid [⟨0, q - p⟩, ⟨t, p⟩] ∧
    integral [⟨0, q - p⟩, ⟨t, p⟩] (fun _ => 1) = q ∧
    support [⟨0, q - p⟩, ⟨t, p⟩] = p ∧
    moment [⟨0, q - p⟩, ⟨t, p⟩] 1 = m ∧
    moment [⟨0, q - p⟩, ⟨t, p⟩] 2 = z ∧
    moment [⟨0, q - p⟩, ⟨t, p⟩] 3 = z ^ 2 / m
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro a ha
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl
    · exact ⟨Rat.le_refl, hq⟩
    · exact ⟨Rat.le_of_lt hpt, Rat.le_of_lt hp⟩
  · simp [integral, Rat.mul_one, Rat.add_zero]
    grind
  · simp [support, integral, indicator, hpt, Rat.lt_irrefl, Rat.mul_one, Rat.mul_zero,
      Rat.add_zero, Rat.zero_add]
  · simpa [moment, integral, Rat.mul_zero, Rat.zero_add, Rat.add_zero] using h1
  · simpa [moment, integral, Rat.pow_succ _ 1, Rat.mul_zero, Rat.zero_add, Rat.add_zero] using h2
  · simpa [moment, integral, Rat.pow_succ _ 2, Rat.pow_succ _ 1,
      Rat.mul_zero, Rat.zero_add, Rat.add_zero] using h3

end SignedSupport
