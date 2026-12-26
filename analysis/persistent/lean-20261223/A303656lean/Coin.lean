module

public import A303656lean.Coordinates

/-! Two consecutive coins. The second event uses both the old and the new bit. -/

@[expose] public section

namespace AC.Coin

abbrev G : Bool → Type := fun _ => Bool

def bad (k : Bool) (x : Point G) : Prop :=
  if k then x false = x true else x false = true

theorem adapted : Adapted bad := by
  intro k x y he
  cases k
  · simp only [bad, Bool.false_eq_true, ↓reduceIte]
    rw [he false (le_refl false)]
  · simp only [bad, ↓reduceIte]
    rw [he true (le_refl true), he false (show false ≤ true by decide)]

theorem coinPrefix :
    (∀ k, ∃ D : (∀ i : {i // i ≤ k}, G i) → Prop,
        ∀ x : Point G, bad k x ↔ D (fun i => x i)) ∧
    DependsOn (fun x => bad true (Function.update x true false)) {i | i < true} ∧
    bad true (fun _ => false) ∧ ¬bad true (fun i => i) := by
  exact ⟨(adapted_iff bad).mp adapted, adapted_slice adapted true false, rfl, Bool.false_ne_true⟩

end AC.Coin
