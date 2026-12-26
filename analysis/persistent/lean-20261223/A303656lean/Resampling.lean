module

public import A303656lean.Moment
public import Mathlib.Algebra.Group.Pi.Basic

/-! The two proportions are evaluated at one old state, using two independent
copies of the new coordinate. They are never interpreted as a same-point intersection. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {ι : Type*} [LinearOrder ι] {G : ι → Type*}
variable {X Y U : Type*} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup U]

def AgreeOff (k : ι) (x y : Point G) : Prop := ∀ j, j ≠ k → x j = y j

theorem agree_update (k : ι) (x : Point G) (t : G k) : AgreeOff k x (update x k t) :=
  fun _ hj => (update_of_ne hj _ _).symm

abbrev Samples (G : ι → Type*) (k : ι) := Point G × G k × G k

variable [∀ i, AddCommGroup (G i)]

def fresh (G : ι → Type*) [∀ i, AddCommGroup (G i)] (k : ι) (left : Bool) :
    Samples G k →+ Point G where
  toFun z := update z.1 k (if left then z.2.1 else z.2.2)
  map_zero' := by
    funext i
    by_cases hi : i = k
    · subst i
      simp
    · simp [update_of_ne hi]
  map_add' z w := by
    funext i
    by_cases hi : i = k
    · subst i
      cases left <;> simp
    · simp [update_of_ne hi]

theorem fresh_agree (k : ι) (z : Samples G k) :
    AgreeOff k (fresh G k true z) (fresh G k false z) := by
  intro i hi
  simp [fresh, update_of_ne hi]

theorem fresh_lift {k : ι} {x y : Point G} (h : AgreeOff k x y) :
    ∃ z : Samples G k, fresh G k true z = x ∧ fresh G k false z = y := by
  refine ⟨(x, x k, y k), ?_, ?_⟩
  · exact update_eq_self _ _
  · exact update_eq_iff.mpr ⟨rfl, h⟩

def injectBlock (G : ι → Type*) [∀ i, AddCommGroup (G i)] (k : ι) : G k →+ Point G where
  toFun z := update (0 : Point G) k z
  map_zero' := update_eq_self _ _
  map_add' z w := by
    funext i
    by_cases hi : i = k
    · subst i
      simp
    · simp [update_of_ne hi]

theorem decompose_update (x : Point G) (k : ι) (t : G k) :
    update x k t = update x k 0 + injectBlock G k t := by
  funext i
  by_cases hi : i = k
  · subst i
    simp [injectBlock]
  · simp [injectBlock, update_of_ne hi]

variable [Fintype ι] [∀ i, Fintype (G i)] [Fintype X] [Fintype Y] [Fintype U]

theorem two_samples (k : ι) (F F' : Point G → Prop) :
    avg (fun x => fracAt k F x * fracAt k F' x) =
      avg (fun z : Samples G k => bit (F (fresh G k true z)) * bit (F' (fresh G k false z))) := by
  rw [avg_prod]
  apply avg_congr
  intro x
  rw [avg_prod]
  unfold fracAt
  rw [← avg_mul_right]
  apply avg_congr
  intro y
  rw [← avg_mul]
  rfl

omit [Fintype ι] in
theorem one_sample (k : ι) (a : Point G →+ X) (p : X →+ U) (hs : Surjective p)
    (he : ∀ x y, AgreeOff k x y → p (a x) = p (a y))
    (hl : ∀ t, p t = 0 → ∃ y : G k, a (update (0 : Point G) k y) = t)
    (F : X → Prop) (x : Point G) :
    fracAt k (fun z => F (a z)) x = bMean p F (p (a x)) := by
  let φ := a.comp (injectBlock G k)
  have hz (s : G k) : p (φ s) = 0 := by
    have e := he 0 _ (agree_update k (0 : Point G) s)
    rw [map_zero, map_zero] at e
    exact e.symm
  rw [bMean_eq, he x _ (agree_update k x 0), ← avg_coset p φ hs hz hl]
  apply avg_congr
  intro t
  simp only [decompose_update x k t, map_add, φ, AddMonoidHom.comp_apply]

theorem pair_samples (k : ι) (a : Point G →+ X) (b : Point G →+ Y)
    (p : X →+ U) (q : Y →+ U) (hs : Surjective p)
    (he : ∀ x y, AgreeOff k x y → p (a x) = q (b y))
    (hl : ∀ s t, p s = q t → ∃ x y, AgreeOff k x y ∧ a x = s ∧ b y = t)
    (F : X → Prop) (F' : Y → Prop) :
    avg (fun x => fracAt k (fun z => F (a z)) x * fracAt k (fun z => F' (b z)) x) =
      avg (fun u => bMean p F u * bMean q F' u) := by
  rw [two_samples]
  let a' := a.comp (fresh G k true)
  let b' := b.comp (fresh G k false)
  have he' (z) : p (a' z) = q (b' z) := he _ _ (fresh_agree k z)
  have hl' (s t) (h : p s = q t) : ∃ z, a' z = s ∧ b' z = t := by
    obtain ⟨x, y, hxy, hx, hy⟩ := hl s t h
    obtain ⟨z, ex, ey⟩ := fresh_lift hxy
    exact ⟨z, (congrArg a ex).trans hx, (congrArg b ey).trans hy⟩
  exact (pair_identity_raw p q a' b' hs he' hl' F F').1

end AC
