module

public import Mathlib.Logic.Function.DependsOn
public import Mathlib.Logic.Equiv.Prod
public import Mathlib.Order.Defs.LinearOrder

/-! Deterministic part of D-CRIT §3. A prefix function is pulled back to the full product.
The unrevealed coordinates can then be averaged out by a permutation. -/

@[expose] public section

namespace AC

open Function

variable {ι : Type*} {G : ι → Type*}

abbrev Point (G : ι → Type*) := ∀ i, G i

/-- Exchange a fresh sample with the current value at a single coordinate. -/
def exchange [DecidableEq ι] (G : ι → Type*) (k : ι) :
    Point G × G k ≃ Point G × G k where
  toFun z := (update z.1 k z.2, z.1 k)
  invFun z := (update z.1 k z.2, z.1 k)
  left_inv z := by simp [update_idem]
  right_inv z := by simp [update_idem]

theorem unchanged [DecidableEq ι] {J : Set ι} {β : Type*} {f : Point G → β}
    (hf : DependsOn f J) {k : ι} (hk : k ∉ J) (x : Point G) (y : G k) :
    f (update x k y) = f x := by
  apply hf
  intro i hi
  exact update_of_ne (show i ≠ k from fun h => hk (h ▸ hi)) _ _

theorem after_update [DecidableEq ι] {J : Set ι} {β : Type*} {f : Point G → β}
    {k : ι} (hf : DependsOn f (insert k J)) (y : G k) :
    DependsOn (fun x => f (update x k y)) J := by
  intro x x' h
  apply hf
  intro i hi
  by_cases e : i = k
  · subst i
    simp
  · rw [update_of_ne e, update_of_ne e]
    exact h i ((Set.mem_insert_iff.mp hi).resolve_left e)

variable [LinearOrder ι]

/-- A bad set at time k can read exactly the prefix ending at k. -/
def Adapted (B : ι → Point G → Prop) : Prop :=
  ∀ k, DependsOn (B k) {i | i ≤ k}

theorem adapted_iff (B : ι → Point G → Prop) :
    Adapted B ↔ ∀ k, ∃ D : (∀ i : {i // i ≤ k}, G i) → Prop,
      ∀ x : Point G, B k x ↔ D (fun i => x i) := by
  constructor
  · intro h k
    obtain ⟨D, hd⟩ := dependsOn_iff_exists_comp.mp (h k)
    exact ⟨D, fun x => iff_of_eq (congrFun hd x)⟩
  · intro h k x x' e
    obtain ⟨D, hd⟩ := h k
    exact (propext (hd x)).trans ((congrArg D (funext fun i => e i i.property)).trans
      (propext (hd x')).symm)

theorem adapted_slice {B : ι → Point G → Prop} (h : Adapted B) (k : ι) (y : G k) :
    DependsOn (fun x => B k (update x k y)) {i | i < k} := by
  apply after_update
  refine (h k).mono ?_
  intro i hi
  exact Set.mem_insert_iff.mpr (eq_or_lt_of_le hi)

end AC
