module

public import A303656lean.ProfileProduct

/-! Combine an arbitrary avoidance witness with a 2-primary cylinder.
The exponents are ordinary nonnegative integers throughout. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset

def active (q : ℕ) : Panel :=
  (q.primeFactors.subtype Inert).filter (fun p => p.val^2 ∣ q)

theorem mem_active {q : ℕ} (hq : q ≠ 0) {p : IP} :
    p ∈ active q ↔ p.val^2 ∣ q := by
  rw [active,mem_filter,mem_subtype]
  exact and_iff_right_of_imp fun h =>
    Nat.mem_primeFactors.mpr ⟨p.prime,(dvd_pow_self _ (by decide : 2 ≠ 0)).trans h,hq⟩

def output (A : ℤ) : Targets := fun _ => A

theorem glue_axis (V : Panel) (r : IP → ℕ) (ho : ∀ p, Odd (r p))
    (k a u : ℕ) : ∃ b : ℕ, b ≡ u [MOD 2^k] ∧ ∀ p ∈ V, b ≡ a [MOD r p] := by
  have hc : Nat.Coprime (2^k) (∏ p ∈ V, r p) := Nat.Coprime.prod_right
    fun p _ => (Nat.coprime_two_left.mpr (ho p)).pow_left _
  obtain ⟨b,hb,ha⟩ := Nat.chineseRemainder hc u a
  exact ⟨b,hb,fun _ hp => ha.of_dvd (dvd_prod_of_mem r hp)⟩

theorem value_period (p : IP) (c : Parity) {a b a' b' : ℕ}
    (ha : a ≡ a' [MOD p.h]) (hb : b ≡ b' [MOD p.g]) :
    value p.val c a b = value p.val c a' b' := by
  rw [value,value,pow_eq_pow_of_modEq ha (pow_orderOf_eq_one (9:ZMod p.val)),
    pow_eq_pow_of_modEq hb (pow_orderOf_eq_one (25:ZMod p.val))]

theorem glue {c : Parity} {V : Panel} {z : Targets} {k : ℕ} {A : ℤ}
    (ht : Supports2 k A c) (ha : Avoids c V z) :
    ∃ a b : ℕ, 0 < beta ((A:ZMod (2^k)) - value (2^k) c a b) ∧
      ∀ p ∈ V, value p.val c a b ≠ z p := by
  obtain ⟨u,v,h⟩ := support2_cylinder ht
  obtain ⟨a₀,b₀,h₀⟩ := (avoids_iff ..).mp ha
  obtain ⟨a,ha,ha'⟩ := glue_axis V IP.h IP.h_odd (k-3) a₀ u
  obtain ⟨b,hb,hb'⟩ := glue_axis V IP.g IP.g_odd (k-3) b₀ v
  refine ⟨a,b,h a b ha hb,fun p hp => ?_⟩
  rw [value_period p c (ha' p hp) (hb' p hp)]
  exact h₀ p hp

end AC.Local
