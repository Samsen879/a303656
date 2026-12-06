import Directed

namespace QuadraticCert

structure Point where
  x : Rat
  y : Rat
  deriving Repr, DecidableEq

def Point.displacement (p center : Point) : Point := ⟨p.x - center.x, p.y - center.y⟩

structure Form where
  a : Rat
  b : Rat
  c : Rat
  deriving Repr, DecidableEq

namespace Form

def eval (q : Form) (p : Point) : Rat := q.a * p.x ^ 2 + 2 * q.b * p.x * p.y + q.c * p.y ^ 2

def det (q : Form) : Rat := q.a * q.c - q.b ^ 2

def PSD (q : Form) : Prop := ∀ p : Point, 0 ≤ q.eval p

def Criterion (q : Form) : Prop :=
  (0 < q.a ∧ 0 ≤ q.det) ∨ (q.a = 0 ∧ q.b = 0 ∧ 0 ≤ q.c)

def checkPSD (q : Form) : Bool :=
  decide ((0 < q.a ∧ 0 ≤ q.det) ∨ (q.a = 0 ∧ q.b = 0 ∧ 0 ≤ q.c))

theorem check_psd_true (q : Form) : q.checkPSD = true ↔ q.Criterion := by
  simp [checkPSD, Criterion]

theorem complete_square (q : Form) (p : Point) :
    q.a * q.eval p = (q.a * p.x + q.b * p.y) ^ 2 + q.det * p.y ^ 2 := by
  unfold eval det
  grind

theorem psd_of_criterion (q : Form) (h : q.Criterion) : q.PSD := by
  intro p
  rcases h with ⟨ha, hd⟩ | ⟨ha, hb, hc⟩
  · have hc : 0 ≤ q.a * q.eval p := by
      rw [complete_square]
      exact Rat.add_nonneg Lean.Grind.OrderedRing.sq_nonneg
        (Rat.mul_nonneg hd Lean.Grind.OrderedRing.sq_nonneg)
    apply (Lean.Grind.Field.IsOrdered.mul_le_mul_iff_of_pos_left ha).mp
    simpa only [Rat.mul_zero] using hc
  · have he : q.eval p = q.c * p.y ^ 2 := by unfold eval; rw [ha, hb]; grind
    rw [he]
    exact Rat.mul_nonneg hc Lean.Grind.OrderedRing.sq_nonneg

theorem criterion_of_psd (q : Form) (h : q.PSD) : q.Criterion := by
  have ha : 0 ≤ q.a := by
    have hx := h ⟨1, 0⟩
    simp only [eval] at hx
    grind
  have hc : 0 ≤ q.c := by
    have hx := h ⟨0, 1⟩
    simp only [eval] at hx
    grind
  by_cases hp : 0 < q.a
  · left
    refine ⟨hp, ?_⟩
    have hv := h ⟨-q.b, q.a⟩
    have he : q.eval ⟨-q.b, q.a⟩ = q.a * q.det := by
      unfold eval det
      grind
    rw [he] at hv
    apply (Lean.Grind.Field.IsOrdered.mul_le_mul_iff_of_pos_left hp).mp
    simpa only [Rat.mul_zero] using hv
  · have ha0 := Rat.le_antisymm (Rat.not_lt.mp hp) ha
    right
    refine ⟨ha0, ?_, hc⟩
    by_cases hb : q.b = 0
    · exact hb
    · have h2 : (2 : Rat) * q.b ≠ 0 := by
        intro hz
        exact (Rat.mul_eq_zero.mp hz).elim (by decide +kernel) hb
      let x := -(q.c + 1) / (2 * q.b)
      have hx : x * (2 * q.b) = -(q.c + 1) := Rat.div_mul_cancel h2
      have hv := h ⟨x, 1⟩
      unfold eval at hv
      rw [ha0] at hv
      grind

theorem check_psd_iff (q : Form) : q.checkPSD = true ↔ q.PSD :=
  (check_psd_true q).trans ⟨psd_of_criterion q, criterion_of_psd q⟩

end Form

structure Quadratic where
  constant : Rat
  linearX : Rat
  linearY : Rat
  form : Form
  deriving Repr, DecidableEq

namespace Quadratic

def eval (q : Quadratic) (p : Point) : Rat :=
  q.constant + q.linearX * p.x + q.linearY * p.y - q.form.eval p

def Centered (q : Quadratic) (p : Point) : Prop :=
  q.linearX = 2 * (q.form.a * p.x + q.form.b * p.y) ∧
    q.linearY = 2 * (q.form.b * p.x + q.form.c * p.y)

def checkCenter (q : Quadratic) (p : Point) : Bool :=
  decide (q.linearX = 2 * (q.form.a * p.x + q.form.b * p.y) ∧
    q.linearY = 2 * (q.form.b * p.x + q.form.c * p.y))

theorem check_center_iff (q : Quadratic) (p : Point) :
    q.checkCenter p = true ↔ q.Centered p := by
  simp [checkCenter, Centered]

theorem centered_error (q : Quadratic) (center p : Point) (h : q.Centered center) :
    q.eval center - q.eval p = q.form.eval (Point.displacement p center) := by
  obtain ⟨hx, hy⟩ := h
  unfold eval Form.eval Point.displacement
  rw [hx, hy]
  grind

theorem maximize_of_quadratic_upper (feasible : Point → Prop) (score : Point → Rat)
    (q : Quadratic) (candidate : Point) (hf : feasible candidate)
    (upper : ∀ x, feasible x → score x ≤ q.eval x) (touch : score candidate = q.eval candidate)
    (hc : q.Centered candidate) (hp : q.form.PSD) :
    MaximizesOn feasible score candidate :=
  maximize_of_centered_upper feasible score q.eval (fun x => q.form.eval (Point.displacement x candidate))
    candidate hf upper touch (fun x _ => centered_error q candidate x hc)
    (fun x _ => hp (Point.displacement x candidate))

end Quadratic
end QuadraticCert
