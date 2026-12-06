import Std

namespace SignedSupport

structure Atom where
  height : Rat
  weight : Rat
  deriving Repr, DecidableEq

def Valid (xs : List Atom) : Prop :=
  ∀ a ∈ xs, 0 ≤ a.height ∧ 0 ≤ a.weight

def integral (xs : List Atom) (f : Rat → Rat) : Rat :=
  (xs.map (fun a => a.weight * f a.height)).sum

def moment (xs : List Atom) (k : Nat) : Rat := integral xs (fun x => x ^ k)

def indicator (x : Rat) : Rat := if 0 < x then 1 else 0

def support (xs : List Atom) : Rat := integral xs indicator

theorem integral_mono (xs : List Atom) {f g : Rat → Rat}
    (hw : ∀ a ∈ xs, 0 ≤ a.weight) (h : ∀ a ∈ xs, f a.height ≤ g a.height) :
    integral xs f ≤ integral xs g := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons a xs ih =>
    have head := Rat.mul_le_mul_of_nonneg_left (h a List.mem_cons_self) (hw a List.mem_cons_self)
    have tail := ih (fun b hb => hw b (List.mem_cons_of_mem a hb))
      (fun b hb => h b (List.mem_cons_of_mem a hb))
    change a.weight * f a.height + integral xs f ≤ a.weight * g a.height + integral xs g
    grind

def eval (a b m z c d : Rat) : Rat :=
  2 * a * m + (2 * b - a ^ 2) * z + (-(2 * a * b)) * c + (-(b ^ 2)) * d

def Q (a b x : Rat) : Rat := eval a b x (x ^ 2) (x ^ 3) (x ^ 4)

theorem q_square (a b x : Rat) : Q a b x = 1 - (1 - a * x - b * x ^ 2) ^ 2 := by
  unfold Q eval
  grind

theorem q_le_indicator (a b x : Rat) (hx : 0 ≤ x) : Q a b x ≤ indicator x := by
  by_cases hp : 0 < x
  · rw [q_square, indicator, if_pos hp]
    have hs : 0 ≤ (1 - a * x - b * x ^ 2) ^ 2 :=
      Lean.Grind.OrderedRing.sq_nonneg
    grind
  · have hz : x = 0 := Rat.le_antisymm (Rat.not_lt.mp hp) hx
    subst x
    simp [indicator, Q, eval, Rat.le_refl, Rat.pow_succ, Rat.mul_zero, Rat.zero_add]

theorem integral_q (xs : List Atom) (a b : Rat) :
    integral xs (Q a b) =
      eval a b (moment xs 1) (moment xs 2) (moment xs 3) (moment xs 4) := by
  induction xs with
  | nil => simp [integral, eval, moment, Rat.mul_zero, Rat.zero_add]
  | cons atom xs ih =>
    simp only [integral, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    simp only [moment, integral, List.map_cons, List.sum_cons]
    unfold Q eval
    grind

theorem eval_le_support (xs : List Atom) (h : Valid xs) (a b : Rat) :
    eval a b (moment xs 1) (moment xs 2) (moment xs 3) (moment xs 4) ≤ support xs := by
  rw [← integral_q]
  exact integral_mono xs (fun t ht => (h t ht).2)
    (fun t ht => q_le_indicator a b t.height (h t ht).1)

def gap (z L D : Rat) : Rat := z * D - L ^ 2

def alpha (m z L D : Rat) : Rat := (m * D - z * L) / gap z L D

def beta (m z L D : Rat) : Rat := (z ^ 2 - m * L) / gap z L D

def bound (m z L D : Rat) : Rat :=
  (m ^ 2 * D - 2 * m * z * L + z ^ 3) / gap z L D

theorem cancel_right {u v d : Rat} (hd : d ≠ 0) (h : u * d = v * d) : u = v := by
  simpa only [Rat.mul_div_cancel hd] using congrArg (fun x : Rat => x / d) h

theorem normal_equations (m z L D : Rat) (hg : gap z L D ≠ 0) :
    alpha m z L D * z + beta m z L D * L = m ∧
      alpha m z L D * L + beta m z L D * D = z := by
  have ha : alpha m z L D * gap z L D = m * D - z * L := Rat.div_mul_cancel hg
  have hb : beta m z L D * gap z L D = z ^ 2 - m * L := Rat.div_mul_cancel hg
  constructor
  · apply cancel_right hg
    calc
      (alpha m z L D * z + beta m z L D * L) * gap z L D =
          (alpha m z L D * gap z L D) * z + (beta m z L D * gap z L D) * L := by grind
      _ = m * gap z L D := by rw [ha, hb]; unfold gap; grind
  · apply cancel_right hg
    calc
      (alpha m z L D * L + beta m z L D * D) * gap z L D =
          (alpha m z L D * gap z L D) * L + (beta m z L D * gap z L D) * D := by grind
      _ = z * gap z L D := by rw [ha, hb]; unfold gap; grind

theorem eval_certificate (m z L D : Rat) (hg : gap z L D ≠ 0) :
    eval (alpha m z L D) (beta m z L D) m z L D = bound m z L D := by
  let a := alpha m z L D
  let b := beta m z L D
  change eval a b m z L D = bound m z L D
  obtain ⟨h1, h2⟩ := normal_equations m z L D hg
  change a * z + b * L = m at h1
  change a * L + b * D = z at h2
  have ha : a * gap z L D = m * D - z * L := Rat.div_mul_cancel hg
  have hb : b * gap z L D = z ^ 2 - m * L := Rat.div_mul_cancel hg
  have hc : bound m z L D * gap z L D = m ^ 2 * D - 2 * m * z * L + z ^ 3 :=
    Rat.div_mul_cancel hg
  calc
    eval a b m z L D =
        2 * (a * m + b * z) - (a * (a * z + b * L) + b * (a * L + b * D)) := by
      unfold eval
      grind
    _ = a * m + b * z := by rw [h1, h2]; grind
    _ = bound m z L D := by
      apply cancel_right hg
      calc
        (a * m + b * z) * gap z L D =
            (a * gap z L D) * m + (b * gap z L D) * z := by grind
        _ = bound m z L D * gap z L D := by rw [ha, hb, hc]; grind

theorem coefficient_signs (m z L D : Rat) (hm : 0 < m) (hz : 0 < z)
    (hg : 0 < gap z L D) (hL : z ^ 2 < m * L) :
    0 < alpha m z L D ∧ beta m z L D < 0 := by
  have hLpos : 0 < L := by
    by_cases h : 0 < L
    · exact h
    · have hmul := Rat.mul_le_mul_of_nonneg_left (Rat.not_lt.mp h) (Rat.le_of_lt hm)
      have hs := Rat.pow_nonneg (n := 2) (Rat.le_of_lt hz)
      grind
  have hprod := Rat.mul_pos hm hg
  have hpos := Rat.mul_pos hLpos (show 0 < m * L - z ^ 2 by grind)
  have hidentity : z * (m * D - z * L) = m * gap z L D + L * (m * L - z ^ 2) := by
    unfold gap
    grind
  have hanum : 0 < m * D - z * L :=
    (Rat.mul_pos_iff_of_pos_left hz).mp (by grind)
  have hinv := Rat.inv_pos.mpr hg
  constructor
  · exact Rat.mul_pos hanum hinv
  · apply (Rat.mul_neg_iff_of_pos_right hinv).mpr
    grind

theorem eval_from_bounds {a b m z L D c d : Rat} (ha : 0 < a) (hb : b < 0)
    (hc : L ≤ c) (hd : d ≤ D) : eval a b m z L D ≤ eval a b m z c d := by
  have hab : 2 * a * b < 0 :=
    (Rat.mul_neg_iff_of_pos_left (Rat.mul_pos (by decide) ha)).mpr hb
  have hcube : 0 ≤ -(2 * a * b) := by grind
  have hfour : -(b ^ 2) ≤ 0 := by
    have hs : 0 ≤ b ^ 2 := Lean.Grind.OrderedRing.sq_nonneg
    grind
  have h3 := Rat.mul_le_mul_of_nonneg_left hc hcube
  have h4 := Lean.Grind.OrderedRing.mul_le_mul_of_nonpos_left hd hfour
  unfold eval
  grind

/-- The first two moments are exact. The supplied third is a lower bound and fourth an upper bound. -/
theorem support_lower (xs : List Atom) (h : Valid xs) {m z L D : Rat}
    (hm : 0 < m) (hz : 0 < z) (hg : L ^ 2 < z * D) (hgap : z ^ 2 < m * L)
    (hmom : moment xs 1 = m) (hzom : moment xs 2 = z)
    (h3 : L ≤ moment xs 3) (h4 : moment xs 4 ≤ D) :
    bound m z L D ≤ support xs := by
  have hgpos : 0 < gap z L D := by unfold gap; grind
  obtain ⟨ha, hb⟩ := coefficient_signs m z L D hm hz hgpos hgap
  rw [← eval_certificate m z L D (Rat.ne_of_gt hgpos)]
  calc
    eval (alpha m z L D) (beta m z L D) m z L D ≤
        eval (alpha m z L D) (beta m z L D) m z (moment xs 3) (moment xs 4) :=
      eval_from_bounds ha hb h3 h4
    _ ≤ support xs := by rw [← hmom, ← hzom]; exact eval_le_support xs h _ _

theorem bound_eq_cauchy_plus (m z L D : Rat) (hz : 0 < z) (hg : 0 < gap z L D) :
    bound m z L D = m ^ 2 / z + (m * L - z ^ 2) ^ 2 / (z * gap z L D) := by
  have hzn := Rat.ne_of_gt hz
  have hgn := Rat.ne_of_gt hg
  have hboth := Rat.ne_of_gt (Rat.mul_pos hz hg)
  have h1 : bound m z L D * gap z L D = m ^ 2 * D - 2 * m * z * L + z ^ 3 :=
    Rat.div_mul_cancel hgn
  have h2 : m ^ 2 / z * z = m ^ 2 := Rat.div_mul_cancel hzn
  have h3 := Rat.div_mul_cancel (a := (m * L - z ^ 2) ^ 2) hboth
  apply cancel_right hboth
  calc
    bound m z L D * (z * gap z L D) = (bound m z L D * gap z L D) * z := by grind
    _ = (m ^ 2 * D - 2 * m * z * L + z ^ 3) * z := by rw [h1]
    _ = m ^ 2 * gap z L D + (m * L - z ^ 2) ^ 2 := by unfold gap; grind
    _ = (m ^ 2 / z + (m * L - z ^ 2) ^ 2 / (z * gap z L D)) * (z * gap z L D) := by
      rw [Rat.add_mul, h3, ← Rat.mul_assoc, h2]

theorem cauchy_lt_bound (m z L D : Rat) (hz : 0 < z)
    (hg : 0 < gap z L D) (hL : z ^ 2 < m * L) :
    m ^ 2 / z < bound m z L D := by
  rw [bound_eq_cauchy_plus m z L D hz hg]
  have hs : 0 < (m * L - z ^ 2) ^ 2 := Rat.pow_pos (by grind)
  have hi := Rat.inv_pos.mpr (Rat.mul_pos hz hg)
  have hp := Rat.mul_pos hs hi
  rw [← Rat.div_def] at hp
  grind

end SignedSupport
