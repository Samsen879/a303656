module

public import A303656lean.Conditional

/-! Row and column injectivity bounds on every rectangular quotient fibre. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {X Y U V : Type*}

/-- Both projections restrict to injections on the set of solutions. -/
def Matching (F : X × Y → Prop) : Prop :=
  (∀ a b b', F (a,b) → F (a,b') → b = b') ∧
  (∀ a a' b, F (a,b) → F (a',b) → a = a')

theorem Matching.left {F : X × Y → Prop} (h : Matching F) {z z' : X × Y}
    (hz : F z) (hz' : F z') (e : z.1 = z'.1) : z = z' := by
  obtain ⟨a, b⟩ := z
  obtain ⟨a', b'⟩ := z'
  change a = a' at e
  subst a'
  exact Prod.ext rfl (h.1 a b b' hz hz')

theorem Matching.right {F : X × Y → Prop} (h : Matching F) {z z' : X × Y}
    (hz : F z) (hz' : F z') (e : z.2 = z'.2) : z = z' := by
  obtain ⟨a, b⟩ := z
  obtain ⟨a', b'⟩ := z'
  change b = b' at e
  subst b'
  exact Prod.ext (h.2 a a' b hz hz') rfl

variable [Fintype X] [Fintype Y] [Fintype U] [Fintype V]

theorem matching_card {F : X × Y → Prop} (h : Matching F) [DecidablePred F] :
    (univ.filter F).card ≤ min (Fintype.card X) (Fintype.card Y) := by
  rw [← card_univ, ← card_univ]
  refine le_min (card_le_card_of_injOn Prod.fst (fun _ _ => mem_univ _) ?_)
    (card_le_card_of_injOn Prod.snd (fun _ _ => mem_univ _) ?_)
  · exact fun _ ha _ hb => h.left (mem_filter.mp ha).2 (mem_filter.mp hb).2
  · exact fun _ ha _ hb => h.right (mem_filter.mp ha).2 (mem_filter.mp hb).2

theorem rect_bound {x y n : ℕ} (hx : 0 < x) (hy : 0 < y) (hn : n ≤ min x y) :
    (n : ℝ) / ((x : ℝ) * y) ≤ 1 / (max x y : ℕ) := by
  have hd : 0 < (max x y : ℕ) := lt_of_lt_of_le hx (le_max_left ..)
  rw [div_le_div_iff₀ (by positivity) (by exact_mod_cast hd), one_mul]
  exact_mod_cast (Nat.mul_le_mul_right (max x y) hn).trans_eq (min_mul_max x y)

theorem matching_density [Nonempty X] [Nonempty Y] {F : X × Y → Prop} (h : Matching F) :
    avg (fun z => bit (F z)) ≤ 1 / (max (Fintype.card X) (Fintype.card Y) : ℕ) := by
  rw [avg_bit F, Fintype.card_prod, Nat.cast_mul]
  exact rect_bound Fintype.card_pos Fintype.card_pos (matching_card h)

variable [AddCommGroup X] [AddCommGroup Y] [AddCommGroup U] [AddCommGroup V]

theorem quotient_size (p : X →+ U) (hp : Surjective p) (u : U) [DecidableEq U] :
    Fintype.card U * (univ.filter (fun x => p x = u)).card = Fintype.card X := by
  have h := quotient_atom p hp u
  rw [avg_bit (fun x => p x = u), ← mul_div_assoc,
    div_eq_iff (card_pos_real X).ne', one_mul] at h
  exact_mod_cast h

theorem quotient_div (p : X →+ U) (hp : Surjective p) (u : U) [DecidableEq U] :
    (univ.filter (fun x => p x = u)).card = Fintype.card X / Fintype.card U :=
  Nat.eq_div_of_mul_eq_right Fintype.card_pos.ne' (quotient_size p hp u)

theorem quotient_mul (p : X →+ U) (hp : Surjective p) :
    Fintype.card U * (Fintype.card X / Fintype.card U) = Fintype.card X := by
  rw [← quotient_div p hp 0]
  exact quotient_size p hp 0

def hitSet (p : X → U) (F : X → Prop) (u : U) : Finset X :=
  univ.filter (fun x => p x = u ∧ F x)

omit [Fintype U] [AddCommGroup X] [AddCommGroup U] in
theorem mem_hitSet {p : X → U} {F : X → Prop} {u : U} {x : X} :
    x ∈ hitSet p F u ↔ p x = u ∧ F x := by simp [hitSet]

theorem hits_le (p : X →+ U) (q : Y →+ V) (hp : Surjective p) (hq : Surjective q)
    {F : X × Y → Prop} (h : Matching F) (u : U × V) :
    hits (p.prodMap q) F u ≤ min (Fintype.card X / Fintype.card U)
      (Fintype.card Y / Fintype.card V) := by
  rw [← quotient_div p hp u.1, ← quotient_div q hq u.2]
  change (hitSet (p.prodMap q) F u).card ≤ _
  refine le_min (card_le_card_of_injOn Prod.fst ?_ ?_) (card_le_card_of_injOn Prod.snd ?_ ?_)
  · intro z hz
    exact mem_filter.mpr ⟨mem_univ _, congrArg Prod.fst (mem_hitSet.mp hz).1⟩
  · exact fun _ ha _ hb => h.left (mem_hitSet.mp ha).2 (mem_hitSet.mp hb).2
  · intro z hz
    exact mem_filter.mpr ⟨mem_univ _, congrArg Prod.snd (mem_hitSet.mp hz).1⟩
  · exact fun _ ha _ hb => h.right (mem_hitSet.mp ha).2 (mem_hitSet.mp hb).2

theorem bMean_rect (p : X →+ U) (q : Y →+ V) (hp : Surjective p) (hq : Surjective q)
    (F : X × Y → Prop) (u : U × V) :
    bMean (p.prodMap q) F u =
      (hits (p.prodMap q) F u : ℝ) / ((Fintype.card X / Fintype.card U : ℕ) *
        ((Fintype.card Y / Fintype.card V : ℕ) : ℝ)) := by
  have hv : Fintype.card (X × Y) = Fintype.card (U × V) *
      ((Fintype.card X / Fintype.card U) * (Fintype.card Y / Fintype.card V)) := by
    rw [Fintype.card_prod, Fintype.card_prod, mul_mul_mul_comm, quotient_mul p hp, quotient_mul q hq]
  rw [bMean, hv, Nat.cast_mul, Nat.cast_mul, mul_div_mul_left _ _ (card_pos_real (U × V)).ne']

theorem bMean_rect_le (p : X →+ U) (q : Y →+ V) (hp : Surjective p) (hq : Surjective q)
    {F : X × Y → Prop} (h : Matching F) (u : U × V) :
    bMean (p.prodMap q) F u ≤ 1 /
      (max (Fintype.card X / Fintype.card U) (Fintype.card Y / Fintype.card V) : ℕ) := by
  rw [bMean_rect p q hp hq]
  apply rect_bound _ _ (hits_le p q hp hq h u)
  · exact Nat.div_pos (Fintype.card_le_of_surjective p hp) Fintype.card_pos
  · exact Nat.div_pos (Fintype.card_le_of_surjective q hq) Fintype.card_pos

end AC
