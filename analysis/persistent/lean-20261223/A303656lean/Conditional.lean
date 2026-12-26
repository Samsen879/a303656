module

public import A303656lean.Inflation
public import Mathlib.Algebra.Group.Equiv.Basic
public import Mathlib.Algebra.Group.Prod

/-! Exact finite conditional means. Only the uniform law is used in this file.
A compatible pair is the kernel of the difference of two reductions. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {S X Y U : Type*} [Fintype S] [Fintype X] [Fintype Y] [Fintype U]

/-- Conditional average for a uniform quotient. The size factor is |U|. -/
def fibreAvg (p : X → U) (f : X → ℝ) (u : U) : ℝ :=
  (Fintype.card U : ℝ) * avg (fun x => bit (p x = u) * f x)

theorem scaled_atom (u : U) (g : U → ℝ) :
    (Fintype.card U : ℝ) * avg (fun t => bit (t = u) * g t) = g u := by
  have : Nonempty U := ⟨u⟩
  rw [avg, mul_div_cancel₀ _ (card_pos_real U).ne', sum_eq_single u]
  · rw [bit_of rfl, one_mul]
  · exact fun t _ ne => by rw [bit_not_of ne, zero_mul]
  · exact fun h => False.elim (h (mem_univ _))

theorem fibreAvg_dual (p : X → U) (f : X → ℝ) (g : U → ℝ) :
    avg (fun u => fibreAvg p f u * g u) = avg (fun x => f x * g (p x)) := by
  unfold fibreAvg
  simp only [mul_assoc, ← avg_mul_right, avg_mul (Fintype.card U : ℝ)]
  rw [avg_comm (fun u x => bit (p x = u) * (f x * g u)), ← avg_mul]
  apply avg_congr
  intro x
  simp_rw [show ∀ t : U, bit (p x = t) = bit (t = p x) from fun t => congrArg bit (propext eq_comm)]
  exact scaled_atom (p x) (fun u => f x * g u)

theorem avg_fibreAvg (p : X → U) (f : X → ℝ) :
    avg (fibreAvg p f) = avg f := by
  simpa using fibreAvg_dual p f (fun _ => 1)

theorem fibreAvg_nonneg (p : X → U) {f : X → ℝ} (hf : ∀ x, 0 ≤ f x)
    (u : U) : 0 ≤ fibreAvg p f u :=
  mul_nonneg (Nat.cast_nonneg _) (avg_nonneg fun x => mul_nonneg (bit_nonneg _) (hf x))

theorem fibreAvg_le (p : X → U) {f : X → ℝ} (hf : ∀ x, 0 ≤ f x)
    (u : U) : fibreAvg p f u ≤ (Fintype.card U : ℝ) * avg f := by
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  exact avg_mono fun x => mul_le_of_le_one_left (hf x) (bit_le _)

theorem pair_expand (p : X → U) (q : Y → U) (f : X → ℝ) (g : Y → ℝ) :
    avg (fun u => fibreAvg p f u * fibreAvg q g u) =
      (Fintype.card U : ℝ) * avg (fun z : X × Y => bit (p z.1 = q z.2) * (f z.1 * g z.2)) := by
  rw [fibreAvg_dual p f (fibreAvg q g), avg_prod, ← avg_mul]
  apply avg_congr
  intro x
  rw [fibreAvg, mul_left_comm (f x), ← avg_mul (f x)]
  apply congrArg ((Fintype.card U : ℝ) * ·)
  apply avg_congr
  intro y
  rw [mul_left_comm, show bit (q y = p x) = bit (p x = q y) from congrArg bit (propext eq_comm)]

section Groups

variable [AddCommGroup S] [AddCommGroup X] [AddCommGroup Y] [AddCommGroup U]

theorem avg_shift (f : X → ℝ) (x : X) : avg (fun y => f (x + y)) = avg f :=
  avg_equiv (Equiv.addLeft x) f

theorem avg_quotient (p : X →+ U) (hs : Surjective p) (g : U → ℝ) :
    avg (fun x => g (p x)) = avg g := by
  calc
    _ = avg (fun t => avg (fun x => g (t + p x))) := by
      conv => lhs; rw [← avg_const (X := U) (avg _)]
      apply avg_congr
      intro t
      obtain ⟨y, rfl⟩ := hs t
      simp_rw [← map_add]
      exact (avg_shift (fun z => g (p z)) y).symm
    _ = _ := by
      rw [avg_comm (fun t x => g (t + p x))]
      simp only [add_comm _ (p _), avg_shift, avg_const]

theorem quotient_atom (p : X →+ U) (hs : Surjective p) (u : U) :
    (Fintype.card U : ℝ) * avg (fun x => bit (p x = u)) = 1 := by
  rw [avg_quotient p hs (fun t => bit (t = u))]
  simpa only [mul_one] using scaled_atom u (fun _ => 1)

/-- Averaging a translate of a parametrization of ker p gives the literal
conditional mean, with no injectivity assumption on the parametrization. -/
theorem avg_coset (p : X →+ U) (φ : S →+ X) (hs : Surjective p)
    (hz : ∀ s, p (φ s) = 0) (hl : ∀ x, p x = 0 → ∃ s, φ s = x)
    (f : X → ℝ) (x : X) :
    avg (fun s => f (x + φ s)) = fibreAvg p f (p x) := by
  let a (y : X) := avg (fun s => f (y + φ s))
  have he (y : X) (h : p y = p x) : a y = a x := by
    obtain ⟨s, hφ⟩ := hl (y - x) (by rw [map_sub, h, sub_self])
    calc
      _ = avg (fun t => f (x + φ (s + t))) := by
        apply avg_congr
        intro t
        rw [map_add, hφ, ← add_assoc, add_sub_cancel]
      _ = _ := avg_shift (fun t => f (x + φ t)) s
  change a x = _
  calc
    _ = (Fintype.card U : ℝ) * avg (fun y => bit (p y = p x) * a x) := by
      rw [avg_mul_right, ← mul_assoc, quotient_atom p hs, one_mul]
    _ = (Fintype.card U : ℝ) * avg (fun y => bit (p y = p x) * a y) := by
      apply congrArg ((Fintype.card U : ℝ) * ·)
      apply avg_congr
      intro y
      by_cases h : p y = p x
      · rw [he y h]
      · rw [bit_not_of h, zero_mul, zero_mul]
    _ = _ := by
      unfold fibreAvg
      apply congrArg ((Fintype.card U : ℝ) * ·)
      unfold a
      simp_rw [← avg_mul]
      rw [avg_comm (fun y s => bit (p y = p x) * f (y + φ s))]
      conv => rhs; rw [← avg_const (X := S) (avg _)]
      apply avg_congr
      intro s
      have h := avg_shift (fun y => bit (p y = p x) * f y) (φ s)
      simpa only [map_add, hz, add_zero, add_comm (φ s)] using h

/-- Pulling back the uniform law on the compatible pairs. A point of S maps to
one point in each factor. The common residue is the only compatibility test. -/
theorem avg_compatible (p : X →+ U) (q : Y →+ U) (a : S →+ X) (b : S →+ Y)
    (hs : Surjective p) (he : ∀ z, p (a z) = q (b z))
    (hl : ∀ x y, p x = q y → ∃ z, a z = x ∧ b z = y)
    (f : X → ℝ) (g : Y → ℝ) :
    avg (fun z => f (a z) * g (b z)) = avg (fun u => fibreAvg p f u * fibreAvg q g u) := by
  let d : X × Y →+ U := {
    toFun := fun z => p z.1 - q z.2
    map_zero' := by simp
    map_add' := by
      intro z w
      simp only [Prod.fst_add, Prod.snd_add, map_add]
      exact add_sub_add_comm _ _ _ _ }
  have hd : Surjective d := by
    intro u
    obtain ⟨x, rfl⟩ := hs u
    exact ⟨(x, 0), by simp [d]⟩
  have hz : ∀ z, d ((a.prod b) z) = 0 := by
    intro z
    exact sub_eq_zero.mpr (he z)
  have hl' : ∀ w, d w = 0 → ∃ z, (a.prod b) z = w := by
    rintro ⟨x, y⟩ h
    obtain ⟨z, hx, hy⟩ := hl x y (sub_eq_zero.mp h)
    exact ⟨z, Prod.ext hx hy⟩
  have ht := avg_coset d (a.prod b) hd hz hl' (fun w => f w.1 * g w.2) 0
  rw [pair_expand]
  rw [map_zero] at ht
  simpa only [zero_add, AddMonoidHom.prod_apply, fibreAvg,
    show ∀ z, d z = p z.1 - q z.2 from fun _ => rfl, sub_eq_zero] using ht

end Groups

/-- K(u), in the original torus, before normalization. -/
def hits (p : X → U) (F : X → Prop) (u : U) : ℕ :=
  (univ.filter (fun x => p x = u ∧ F x)).card

def bMean (p : X → U) (F : X → Prop) (u : U) : ℝ :=
  (Fintype.card U : ℝ) * hits p F u / Fintype.card X

theorem bMean_eq (p : X → U) (F : X → Prop) :
    bMean p F = fibreAvg p (fun x => bit (F x)) := by
  funext u
  have he (x : X) : bit (p x = u) * bit (F x) = bit (p x = u ∧ F x) := by
    by_cases hx : p x = u <;> simp [hx]
  simp only [bMean, hits, fibreAvg, he, avg_bit, mul_div_assoc]

theorem bMean_nonneg (p : X → U) (F : X → Prop) (u : U) : 0 ≤ bMean p F u := by
  rw [bMean_eq]
  exact fibreAvg_nonneg p (fun x => bit_nonneg _) _

theorem bMean_avg (p : X → U) (F : X → Prop) :
    avg (bMean p F) = avg (fun x => bit (F x)) := by
  rw [bMean_eq, avg_fibreAvg]

theorem pair_count [Nonempty U] (p : X → U) (q : Y → U) (F : X → Prop) (F' : Y → Prop) :
    avg (fun u => bMean p F u * bMean q F' u) =
      (Fintype.card U : ℝ) / (Fintype.card X * (Fintype.card Y : ℝ)) *
        ∑ u, (hits p F u : ℝ) * hits q F' u := by
  have hu := (card_pos_real U).ne'
  rw [avg, sum_div_by, mul_sum]
  apply sum_congr rfl
  intro u _
  unfold bMean
  rw [div_mul_div_comm, div_right_comm, mul_mul_mul_comm, mul_assoc,
    mul_div_cancel_left₀ _ hu, div_mul_eq_mul_div]


/-- The minimum in D-CRIT (8), keeping all three candidates. -/
def pairCap (D hp hq wp wq : ℝ) : ℝ :=
  min (D * wp * wq) (min (wp / hq) (wq / hp))

theorem avg_mul_bound {f g : X → ℝ} {c w : ℝ} (hg : ∀ x, 0 ≤ g x)
    (hc : 0 ≤ c) (hf : ∀ x, f x ≤ c) (hw : avg g ≤ w) :
    avg (fun x => f x * g x) ≤ c * w := by
  calc
    _ ≤ avg (fun x => c * g x) := avg_mono fun x => mul_le_mul_of_nonneg_right (hf x) (hg x)
    _ ≤ _ := by rw [avg_mul]; exact mul_le_mul_of_nonneg_left hw hc

theorem bMean_pair_bound (p : X → U) (q : Y → U) (F : X → Prop) (F' : Y → Prop)
    {hp hq wp wq : ℝ} (h₁ : 0 ≤ hp) (h₂ : 0 ≤ hq)
    (hw : avg (fun x => bit (F x)) ≤ wp) (hw' : avg (fun y => bit (F' y)) ≤ wq)
    (hr : ∀ u, bMean p F u ≤ 1 / hp) (hr' : ∀ u, bMean q F' u ≤ 1 / hq) :
    avg (fun u => bMean p F u * bMean q F' u) ≤ pairCap (Fintype.card U) hp hq wp wq := by
  have ha := (bMean_avg p F).trans_le hw
  have hb := (bMean_avg q F').trans_le hw'
  have hw0 := (avg_nonneg (bMean_nonneg p F)).trans ha
  have hcap (u : U) : bMean p F u ≤ (Fintype.card U : ℝ) * wp := by
    rw [bMean_eq]
    exact (fibreAvg_le p (fun x => bit_nonneg _) u).trans
      (mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg _))
  refine le_min (avg_mul_bound (bMean_nonneg q F') (mul_nonneg (Nat.cast_nonneg _) hw0)
    hcap hb) (le_min ?_ ?_)
  · have h := avg_mul_bound (bMean_nonneg p F) (one_div_nonneg.mpr h₂) hr' ha
    rw [one_div_mul_eq_div] at h
    simp_rw [mul_comm (bMean p F _) (bMean q F' _)]
    exact h
  · have h := avg_mul_bound (bMean_nonneg q F') (one_div_nonneg.mpr h₁) hr hb
    rwa [one_div_mul_eq_div] at h

theorem pair_identity_raw [AddCommGroup S] [AddCommGroup X] [AddCommGroup Y] [AddCommGroup U]
    (p : X →+ U) (q : Y →+ U) (a : S →+ X) (b : S →+ Y)
    (hs : Surjective p) (he : ∀ z, p (a z) = q (b z))
    (hl : ∀ x y, p x = q y → ∃ z, a z = x ∧ b z = y) (F : X → Prop) (F' : Y → Prop) :
    avg (fun z => bit (F (a z)) * bit (F' (b z))) =
      avg (fun u => bMean p F u * bMean q F' u) ∧
    avg (fun u => bMean p F u * bMean q F' u) =
      (Fintype.card U : ℝ) / (Fintype.card X * (Fintype.card Y : ℝ)) *
        ∑ u, (hits p F u : ℝ) * hits q F' u := by
  refine ⟨?_, pair_count p q F F'⟩
  rw [bMean_eq, bMean_eq]
  exact avg_compatible p q a b hs he hl (fun x => bit (F x)) (fun y => bit (F' y))

end AC
