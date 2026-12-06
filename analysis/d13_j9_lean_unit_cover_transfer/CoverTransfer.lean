import ProgressionExclusion

namespace CoverTransfer

open SmallerFactor ReceiptFold

def InProgression (r : Progression) (x : Nat) : Prop :=
  ∃ i < r.count, x = r.term i

def Window (lo hi step residue x : Nat) : Prop :=
  lo ≤ x ∧ x ≤ hi ∧ x % step = residue

def TrueUnit (m : Nat) (r : Progression) : Prop :=
  Nat.gcd (modProduct m (List.range' r.first r.count r.step)) m = 1

theorem true_unit_of_receipt {m residue : Nat} {r : Progression}
    (faithful : residue = modProduct m (List.range' r.first r.count r.step))
    (unit : Nat.gcd residue m = 1) : TrueUnit m r := by
  simpa only [TrueUnit, ← faithful] using unit

/-- Value containment and reduction of the new class suffice; the old key plays no role. -/
theorem exact_subset {old : Progression} {lo hi a newLo newHi d b : Nat}
    (hOld : ExactWindow old lo hi a) (hLo : lo ≤ newLo) (hHi : newHi ≤ hi)
    (hStep : old.step ∣ d) (hClass : b % old.step = a) {x : Nat}
    (hx : Window newLo newHi d b x) : InProgression old x := by
  apply hOld.address_iff.mp
  refine ⟨Nat.le_trans hLo hx.1, Nat.le_trans hx.2.1 hHi, ?_⟩
  rw [← Nat.mod_mod_of_dvd x hStep, hx.2.2, hClass]

theorem exclude_member {m x : Nat} {r : Progression} (hu : TrueUnit m r)
    (hx : 1 < x) (hd : x ∣ m) (hr : InProgression r x) : False := by
  obtain ⟨i, hi, he⟩ := hr
  have hm : x ∈ List.range' r.first r.count r.step :=
    List.mem_range'.mpr ⟨i, hi, he⟩
  exact nonunit_of_shared_divisor hx hd (Nat.dvd_refl _) hm hu

/-- A certified cover of either factor excludes the pair, independent of size order. -/
theorem exclude_pair {m₁ m₂ x y : Nat} {r₁ r₂ : Progression}
    (h₁ : TrueUnit m₁ r₁) (h₂ : TrueUnit m₂ r₂)
    (h : (1 < x ∧ x ∣ m₁ ∧ InProgression r₁ x) ∨
      (1 < y ∧ y ∣ m₂ ∧ InProgression r₂ y)) : False := by
  rcases h with ⟨hx, hd, hr⟩ | ⟨hy, hd, hr⟩
  · exact exclude_member h₁ hx hd hr
  · exact exclude_member h₂ hy hd hr

theorem pair_caps {B H x y : Nat} (hB : 0 < B) (hx : B ≤ x) (hy : B ≤ y)
    (hp : x*y ≤ H) : x ≤ H/B ∧ y ≤ H/B := by
  refine ⟨(Nat.le_div_iff_mul_le hB).mpr ?_, (Nat.le_div_iff_mul_le hB).mpr ?_⟩
  · exact Nat.le_trans (Nat.mul_le_mul_left x hy) hp
  · rw [Nat.mul_comm y B]
    exact Nat.le_trans (Nat.mul_le_mul_right y hx) hp

end CoverTransfer
