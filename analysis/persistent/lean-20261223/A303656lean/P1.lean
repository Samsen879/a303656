module

public import A303656lean.Synchronize
public import A303656lean.Extension

/-! R4 P1 (forward). The ordinary fibres at the fixed reductions of A
are sufficient. No zero-to-cover converse is assumed here. -/

@[expose] public noncomputable section

namespace AC.Local

def Covered (q : ℕ) (A : ℤ) (c : Parity) : Prop :=
  ∀ a b : ℕ, ∃ p ∈ active q, value p.val c a b = (A:ZMod p.val)

theorem covered_iff (q : ℕ) (A : ℤ) (c : Parity) :
    Covered q A c ↔ ¬ Avoids c (active q) (output A) := by
  rw [avoids_iff]
  unfold Covered output
  push Not
  rfl

theorem P1_alternative {q : ℕ} (hq : 0 < q) (A : ℤ) :
    ∃ c : Parity, Safe A c ∧ (0 < f q A ∨ Covered q A c) := by
  obtain ⟨c,hc⟩ := safe_exists A
  refine ⟨c,hc,?_⟩
  by_cases ha : Avoids c (active q) (output A)
  · exact Or.inl (P1_positive hq hc ha)
  exact Or.inr ((covered_iff ..).mpr ha)

theorem P1 {q : ℕ} (hq : 0 < q) {A : ℤ} (hz : f q A = 0) :
    ∃ c : Parity, (∀ k, Supports2 k A c) ∧ (∀ k b, 0 < threeBeta k A c.2 b) ∧
      ∀ a b : ℕ, ∃ p : IP, p.val^2 ∣ q ∧ value p.val c a b = (A:ZMod p.val) := by
  obtain ⟨c,hc,hh⟩ := P1_alternative hq A
  have h := hh.resolve_left (by rw [hz]; exact lt_irrefl _)
  refine ⟨c,hc.1,three_safe hc.2,fun a b => ?_⟩
  obtain ⟨p,hp,he⟩ := h a b
  exact ⟨p,(mem_active hq.ne').mp hp,he⟩

theorem P1_panel {q : ℕ} (hq : 0 < q) {V : Panel} (hv : active q ⊆ V)
    (h : ∀ c z, Avoids c V z) (A : ℤ) : 0 < f q A := by
  obtain ⟨c,hc⟩ := safe_exists A
  exact P1_positive hq hc ((h c (output A)).restrict hv)

theorem N_implies_LP (h : NoCover) : LP := by
  rw [LP_iff]
  exact fun q hq => P1_panel hq (V := active q) (fun _ h => h) (fun c z => h c _ z)

theorem tail_implies_LP (old : OldCertificate) (tail : TailCondition) : LP := by
  exact N_implies_LP (tail_implies_N old tail)

end AC.Local
