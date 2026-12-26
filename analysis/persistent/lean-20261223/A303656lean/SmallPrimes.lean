module

public import A303656lean.Inert

/-! Kernel-checked certificates for the periods used in the examples. -/

@[expose] public section

namespace AC

def HasOrder (p b n : ℕ) : Prop :=
  0 < n ∧ (b : ZMod p) ^ n = 1 ∧
    ∀ m : Fin n, 0 < m.val → (b : ZMod p) ^ m.val ≠ 1

instance (p b n : ℕ) : Decidable (HasOrder p b n) := by
  unfold HasOrder
  infer_instance

theorem hasOrder_iff {p b n : ℕ} :
    HasOrder p b n ↔ 0 < n ∧ orderOf (b : ZMod p) = n := by
  constructor
  · rintro ⟨hn,h,hm⟩
    exact ⟨hn,(orderOf_eq_iff hn).mpr ⟨h,fun m hlt => hm ⟨m,hlt⟩⟩⟩
  · rintro ⟨hn,h⟩
    obtain ⟨h,hm⟩ := (orderOf_eq_iff hn).mp h
    exact ⟨hn,h,fun m => hm _ m.isLt⟩

namespace Small

def p7 : IP := ⟨7, by decide⟩
def p19 : IP := ⟨19, by decide⟩
def p31 : IP := ⟨31, by decide⟩
def p43 : IP := ⟨43, by decide⟩

theorem checkPeriods (p : IP) {m n : ℕ} (ha : HasOrder p.val 9 m) (hb : HasOrder p.val 25 n) :
    p.h = m ∧ p.g = n := by
  constructor
  · simpa only [IP.h, IP.g, Nat.cast_ofNat] using (hasOrder_iff.mp ha).2
  · simpa only [IP.h, IP.g, Nat.cast_ofNat] using (hasOrder_iff.mp hb).2

theorem periods7 : p7.h = 3 ∧ p7.g = 3 := by
  exact checkPeriods p7 (by decide) (by decide)

theorem periods19 : p19.h = 9 ∧ p19.g = 9 := by
  exact checkPeriods p19 (by decide) (by decide)

theorem periods31 : p31.h = 15 ∧ p31.g = 3 := by
  exact checkPeriods p31 (by decide) (by decide)

theorem periods43 : p43.h = 21 ∧ p43.g = 21 := by
  exact checkPeriods p43 (by decide) (by decide)

theorem inertExamples :
    (p7.h = 3 ∧ p7.g = 3) ∧ (p19.h = 9 ∧ p19.g = 9) ∧
    (p31.h = 15 ∧ p31.g = 3) ∧ (p43.h = 21 ∧ p43.g = 21) ∧
    Odd p31.h ∧ Odd p31.g ∧ p31.h ∣ 15 ∧ p31.g ∣ 15 ∧
    p31.grid.primes.Nonempty ∧ (∀ j ∈ p31.grid.primes, Odd j) ∧
    (p31.val - 1).factorization 2 = 1 ∧ value 7 (0,1) 2 2 = 0 := by
  exact ⟨periods7,periods19,periods31,periods43,p31.h_odd,p31.g_odd,p31.h_dvd,p31.g_dvd,
    p31.support_nonempty,fun _ => p31.support_odd,p31.v2,by decide⟩

end Small

end AC
