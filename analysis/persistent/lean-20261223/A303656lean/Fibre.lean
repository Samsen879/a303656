module

public import A303656lean.Inert

/-! Fibres on the periodic torus, with the target kept fixed. -/

@[expose] public section

namespace AC

open Finset Function Grid

/-- This version with displayed moduli is also used for exact evaluation. -/
def fibreOn (A : Grid) (n : ℕ) (c : Parity) (z : ZMod n) (t : A.Torus) : Prop :=
  value n c t.1.val t.2.val = z

instance (A : Grid) (n : ℕ) (c : Parity) (z : ZMod n) :
    DecidablePred (fibreOn A n c z) :=
  fun _ => decEq _ _

def fibreSize (A : Grid) (n : ℕ) (c : Parity) (z : ZMod n) : ℕ :=
  (univ.filter (fibreOn A n c z)).card

def largest (A : Grid) (n : ℕ) [NeZero n] (c : Parity) : ℕ :=
  univ.sup (fibreSize A n c)

namespace IP

variable (p : IP) (c : Parity) (z : ZMod p.val)

def fibre : p.grid.Torus → Prop := fibreOn p.grid p.val c z

noncomputable instance : DecidablePred (p.fibre c z) := inferInstanceAs (DecidablePred (fibreOn p.grid p.val c z))

theorem partition (x : p.grid.Torus) : ∃! y, p.fibre c y x := by
  exact ⟨value p.val c x.1.val x.2.val, rfl, fun _ hy => Eq.symm hy⟩

theorem fibre_nat (a b : ℕ) :
    p.fibre c z (a, b) ↔ value p.val c a b = z := by
  unfold fibre fibreOn value
  simp only [ZMod.val_natCast]
  change 3 ^ c.1.val * (9 : ZMod p.val) ^ (a % orderOf (9 : ZMod p.val)) +
    5 ^ c.2.val * (25 : ZMod p.val) ^ (b % orderOf (25 : ZMod p.val)) = z ↔ _
  rw [pow_mod_orderOf, pow_mod_orderOf]

theorem row_formula (a : ZMod p.grid.h) (b : ZMod p.grid.g) :
    p.fibre c z (a,b) ↔
      (25 : ZMod p.val) ^ b.val = (z - 3 ^ c.1.val * 9 ^ a.val) / 5 ^ c.2.val := by
  rw [eq_div_iff (pow_ne_zero _ p.five_ne), eq_sub_iff_add_eq, mul_comm, add_comm]
  rfl

theorem axis_inj (x : ZMod p.val) {n : ℕ} [NeZero n] (he : orderOf x = n) :
    Injective (fun a : ZMod n => x ^ a.val) := by
  intro a b hab
  apply ZMod.val_injective n
  apply pow_injOn_Iio_orderOf (x := x) _ _ hab
  · change a.val < orderOf x
    rw [he]
    exact a.val_lt
  · change b.val < orderOf x
    rw [he]
    exact b.val_lt

theorem fibre_matching : Matching (p.fibre c z) := by
  constructor
  · intro a b b' hb hb'
    exact p.axis_inj 25 (n := p.grid.g) rfl
      (((p.row_formula c z a b).mp hb).trans ((p.row_formula c z a b').mp hb').symm)
  · intro a a' b ha ha'
    unfold fibre fibreOn value at ha ha'
    exact p.axis_inj 9 (n := p.grid.h) rfl
      (mul_left_cancel₀ (pow_ne_zero _ p.three_ne) (add_right_cancel (ha.trans ha'.symm)))

/-- Either a row is empty, or its full inverse image in ℕ is one residue class. -/
theorem row_class (a : ℕ) :
    (∀ b : ℕ, value p.val c a b ≠ z) ∨
    ∃ b₀ : ZMod p.grid.g, ∀ b : ℕ, value p.val c a b = z ↔ (b : ZMod p.grid.g) = b₀ := by
  by_cases h : ∃ b, value p.val c a b = z
  · obtain ⟨b,hb⟩ := h
    right
    refine ⟨b,fun b' => ?_⟩
    rw [← p.fibre_nat c z a b']
    have hf := (p.fibre_nat c z a b).mpr hb
    exact ⟨fun hf' => (p.fibre_matching c z).1 _ _ _ hf' hf, fun e => e.symm ▸ hf⟩
  · exact Or.inl (fun b hb => h ⟨b,hb⟩)

noncomputable def omega : ℝ := avg (fun t => bit (p.fibre c z t))

noncomputable def weight : ℝ :=
  univ.sup' univ_nonempty (p.omega c)

theorem omega_eq :
    p.omega c z = (fibreSize p.grid p.val c z : ℝ) / (p.grid.size : ℝ) := by
  rw [omega, avg_bit (p.fibre c z), Grid.card_torus]
  rfl

theorem omega_le : p.omega c z ≤ p.weight c :=
  le_sup' (p.omega c) (mem_univ z)

theorem weight_eq :
    p.weight c = (largest p.grid p.val c : ℝ) / (p.grid.size : ℝ) := by
  apply le_antisymm
  · apply sup'_le
    intro u _
    rw [p.omega_eq]
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact_mod_cast (le_sup (s := univ) (f := fibreSize p.grid p.val c) (mem_univ u))
  · obtain ⟨u,_,hu⟩ := exists_mem_eq_sup univ univ_nonempty (fibreSize p.grid p.val c)
    rw [largest, hu, ← p.omega_eq]
    exact p.omega_le c u

theorem weight_bound : p.weight c ≤ 1 / (p.grid.H : ℝ) := by
  exact sup'_le _ _ fun y _ => Grid.grid_density (p.fibre_matching c y)

theorem lifted_density {M : Grid} (h : p.grid.Fits M) :
    avg (fun x => bit (h.event (p.fibre c z) x)) = p.omega c z := by
  exact h.event_avg (p.fibre c z)

end IP

end AC
