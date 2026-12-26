module

public import A303656lean.SharedLift

/-! R4. The same lift works on every parity class. For a general prime
the tame-phase statement below is unconditional at exponents divisible by p. -/

@[expose] public noncomputable section

namespace AC.IntCRT

open Local Finset
open scoped Classical

theorem all_parities {V : Panel} (h : ∀ p ∈ V, jointNR p) (z : Targets) :
    ∃ r : Lifts, ∀ p ∈ V, ((r p).val : ZMod p.val) = z p ∧ ∀ c : Parity, ∀ a b : ℕ,
      obstructs p r (c.1.val + 2*a) (c.2.val + 2*b) ↔ value p.val c a b = z p := by
  have hx (p : IP) : ∃ r : ZMod (p.val^2), p ∈ V →
      (r.val : ZMod p.val) = z p ∧ ∀ x y : ℕ,
        Exact p.val 1 (residual r.val x y) ↔ (3:ZMod p.val)^x + 5^y = z p := by
    by_cases hp : p ∈ V
    · obtain ⟨r,hr⟩ := L1_lift p (h p hp) (z p)
      exact ⟨r,fun _ => hr⟩
    exact ⟨0,fun he => (hp he).elim⟩
  choose r hr using hx
  refine ⟨r,fun p hp => ⟨(hr p hp).1,fun c a b => ?_⟩⟩
  rw [value_exp]
  exact (hr p hp).2 _ _

theorem cover_iff {V : Panel} {z : Targets} {r : Lifts} {e : ℕ}
    (hl : ∀ p ∈ V, ∀ c : Parity, ∀ a b : ℕ,
      obstructs p r (e*(c.1.val + 2*a)) (e*(c.2.val + 2*b)) ↔ value p.val c a b = z p) :
    (∀ x y : ℕ, ∃ p ∈ V, obstructs p r (e*x) (e*y)) ↔ (∀ c, ¬ Avoids c V z) := by
  simp only [avoids_iff]
  constructor
  · rintro h c ⟨a,b,he⟩
    obtain ⟨p,hp,ho⟩ := h (c.1.val + 2*a) (c.2.val + 2*b)
    exact he p hp ((hl p hp c a b).mp ho)
  intro h x y
  let c : Parity := (⟨x%2,by omega⟩,⟨y%2,by omega⟩)
  have he := h c
  push Not at he
  obtain ⟨p,hp,hz⟩ := he (x/2) (y/2)
  have ho := (hl p hp c (x/2) (y/2)).mpr hz
  simp only [c,Nat.mod_add_div] at ho
  exact ⟨p,hp,ho⟩

theorem CRT_from_all_classes (V : Panel) (z : Targets) (h : ∀ p ∈ V, jointNR p)
    (hc : ∀ c, ¬ Avoids c V z) :
    ∃ r : Lifts, (∀ p ∈ V, ((r p).val : ZMod p.val) = z p) ∧
      ∀ n : ℕ, 1 < n → n ≡ crtRep V r [MOD modulus V] → exceptional n := by
  obtain ⟨r,hr⟩ := all_parities h z
  refine ⟨r,fun _ hp => (hr _ hp).1,integer_CRT V r ?_⟩
  have hh := (cover_iff (z := z) (r := r) (e := 1) (V := V) (by
    simpa only [one_mul] using (fun p hp => (hr p hp).2))).mpr hc
  simpa only [one_mul] using hh

theorem no_obstructions {V : Panel} (r : Lifts) {c : Parity}
    (ha : Avoids c V (fun p => ((r p).val : ZMod p.val))) :
    ∃ a b : ℕ, ∀ p ∈ V, ¬ obstructs p r (c.1.val + 2*a) (c.2.val + 2*b) := by
  obtain ⟨a,b,h⟩ := (avoids_iff ..).mp ha
  refine ⟨a,b,fun p hp ho => h p hp ?_⟩
  rw [value_exp]
  exact ((exact_iff p (r p) _ _).mp ho).1

end AC.IntCRT
