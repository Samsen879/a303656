import NativePairPeriods
import WeightedProfiles
import PeriodicCounts

open MovingOffset MovingOffset.ClockLift MovingOffset.FiniteClocks
open MovingOffset.ValuationShells MovingOffset.WeightedClocks MovingOffset.PeriodicTruncation

namespace A303656.Native223727

def digit223 (c : Bool) (a : Nat) : Nat :=
  if c then (if a=0 then 158 else 46) else (if a=3 then 205 else 93)

def digit727 (c : Bool) : Nat := if c then 443 else 152

theorem digits223 (c : Bool) (a k : Nat) (ha : root223 c a) :
    exactPower (V c) p₁ 1 (a+q₁*k) = true ↔ k%p₁≠digit223 c a := by
  cases c
  · have h : a=3 ∨ a=10 := by simpa [root223] using ha
    rcases h with rfl | rfl
    · exact certifyDigit false p₁ q₁ 3 205 66 218 136 41
        (by decide) (by decide) (by decide) (by decide) affineSeed223
        (by decide +kernel) (by decide +kernel) (by decide) (by decide) k
    · exact certifyDigit false p₁ q₁ 10 93 66 63 136 41
        (by decide) (by decide) (by decide) (by decide) affineSeed223
        (by decide +kernel) (by decide +kernel) (by decide) (by decide) k
  · have h : a=0 ∨ a=7 := by simpa [root223] using ha
    rcases h with rfl | rfl
    · exact certifyDigit true p₁ q₁ 0 158 66 109 60 197
        (by decide) (by decide) (by decide) (by decide) affineSeed223
        (by decide +kernel) (by decide +kernel) (by decide) (by decide) k
    · exact certifyDigit true p₁ q₁ 7 46 66 139 60 197
        (by decide) (by decide) (by decide) (by decide) affineSeed223
        (by decide +kernel) (by decide +kernel) (by decide) (by decide) k

theorem digits727 (c : Bool) (a k : Nat) (ha : root727 c a) :
    exactPower (V c) p₂ 1 (a+q₂*k) = true ↔ k%p₂≠digit727 c := by
  cases c
  · have h : a=46 := by simpa [root727] using ha
    subst a
    exact certifyDigit false p₂ q₂ 46 152 389 384 74 560
      (by decide) (by decide) (by decide) (by decide) affineSeed727
      (by decide +kernel) (by decide +kernel) (by decide) (by decide) k
  · have h : a=49 := by simpa [root727] using ha
    subst a
    exact certifyDigit true p₂ q₂ 49 443 389 405 475 401
      (by decide) (by decide) (by decide) (by decide) affineSeed727
      (by decide +kernel) (by decide +kernel) (by decide) (by decide) k

def gate223 (c : Bool) (v : Nat) : Bool :=
  root223 c (v%q₁) && ((v/q₁)%p₁ != digit223 c (v%q₁))

def gate727 (c : Bool) (v : Nat) : Bool :=
  root727 c (v%q₂) && ((v/q₂)%p₂ != digit727 c)

def jointGate (c : Bool) (v : Nat) : Bool := gate223 c v && gate727 c v

theorem gate223Certified (c : Bool) (v : Nat) : gate223 c v = exactPower (V c) p₁ 1 v := by
  apply Bool.eq_iff_iff.mpr
  by_cases h : root223 c (v%q₁) = true
  · have hx := digits223 c (v%q₁) (v/q₁) h
    rw [Nat.mod_add_div] at hx
    simp only [gate223, h, Bool.true_and, bne_iff_ne]
    exact hx.symm
  · have hfalse : exactPower (V c) p₁ 1 v = false := by
      apply Bool.eq_false_iff.mpr
      intro hx
      have hd := ((exactPower_iff _ _ _ _).mp hx).1
      rw [Int.pow_one] at hd
      exact h ((root223_iff c v).mp hd)
    simp [gate223, Bool.eq_false_iff.mpr h, hfalse]

theorem gate727Certified (c : Bool) (v : Nat) : gate727 c v = exactPower (V c) p₂ 1 v := by
  apply Bool.eq_iff_iff.mpr
  by_cases h : root727 c (v%q₂) = true
  · have hx := digits727 c (v%q₂) (v/q₂) h
    rw [Nat.mod_add_div] at hx
    simp only [gate727, h, Bool.true_and, bne_iff_ne]
    exact hx.symm
  · have hfalse : exactPower (V c) p₂ 1 v = false := by
      apply Bool.eq_false_iff.mpr
      intro hx
      have hd := ((exactPower_iff _ _ _ _).mp hx).1
      rw [Int.pow_one] at hd
      exact h ((root727_iff c v).mp hd)
    simp [gate727, Bool.eq_false_iff.mpr h, hfalse]

theorem jointCertified (c : Bool) (v : Nat) :
    jointGate c v = (exactPower (V c) p₁ 1 v && exactPower (V c) p₂ 1 v) := by
  rw [jointGate, gate223Certified, gate727Certified]

private theorem projectedCoords (q p r k factor : Nat) (hq : 0 < q)
    (hfactor : basePeriod = q*factor) :
    (r+basePeriod*k)%q=r%q ∧
      (r+basePeriod*k)/q%p=(r/q+factor*k)%p := by
  rw [hfactor, Nat.mul_assoc, Nat.add_mul_mod_self_left, Nat.add_mul_div_left _ _ hq]
  constructor <;> rfl

theorem gate223Periodic (c : Bool) : Periodic (q₁*p₁) (gate223 c) := by
  intro v
  simp only [gate223, Nat.mod_mul_right_mod, Nat.mod_mul_right_div_self, Nat.mod_mod]

theorem gate727Periodic (c : Bool) : Periodic (q₂*p₂) (gate727 c) := by
  intro v
  simp only [gate727, Nat.mod_mul_right_mod, Nat.mod_mul_right_div_self, Nat.mod_mod]

theorem jointPeriodic (c : Bool) : Periodic liftedPeriod (jointGate c) := by
  intro v
  unfold jointGate
  rw [← gate223Periodic c (v%liftedPeriod), ← gate727Periodic c (v%liftedPeriod),
    Nat.mod_mod_of_dvd _ (show q₁*p₁∣liftedPeriod by decide),
    Nat.mod_mod_of_dvd _ (show q₂*p₂∣liftedPeriod by decide),
    gate223Periodic c, gate727Periodic c]

set_option maxRecDepth 7000 in
private theorem jointBaseTable :
    ∀ c : Bool, ∀ r : Fin basePeriod,
      (root223 c (r.val%q₁) && root727 c (r.val%q₂)) =
        (c && (r.val == 49 || r.val == 140)) := by
  decide +kernel

theorem projectedOverlap (c : Bool) (v : Nat) :
    (root223 c (v%q₁) && root727 c (v%q₂)) =
      (c && (v%basePeriod == 49 || v%basePeriod == 140)) := by
  have h := jointBaseTable c ⟨v%basePeriod, Nat.mod_lt _ (by decide)⟩
  rw [Nat.mod_mod_of_dvd _ (by decide : q₁∣basePeriod),
    Nat.mod_mod_of_dvd _ (by decide : q₂∣basePeriod)] at h
  exact h

private theorem impliesOverlap (c : Bool) (v : Nat) (h : jointGate c v) :
    (root223 c (v%q₁) && root727 c (v%q₂)) = true := by
  simp only [jointGate, gate223, gate727, Bool.and_eq_true] at h ⊢
  exact ⟨h.1.1,h.2.1⟩

theorem incompatibleRejects (v : Nat) : jointGate false v = false := by
  apply Bool.eq_false_iff.mpr
  intro h
  have hp := impliesOverlap false v h
  rw [projectedOverlap] at hp
  contradiction

theorem compatibleOnly {r k : Nat} (hr : r < basePeriod) (h49 : r≠49) (h140 : r≠140) :
    jointGate true (r+basePeriod*k) = false := by
  apply Bool.eq_false_iff.mpr
  intro h
  have hp := impliesOverlap true _ h
  rw [projectedOverlap, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr] at hp
  simp [h49, h140] at hp

private theorem affineBad {p a s goal b : Nat} (hc : Nat.Coprime s p) (hb : b<p)
    (ha : (a+s*b)%p=goal) (k : Nat) : (a+s*k)%p=goal ↔ k%p=b := by
  constructor
  · intro ht
    have hh := addMulResidueCancel hc (ht.trans ha.symm)
    rwa [Nat.mod_eq_of_lt hb] at hh
  · intro hk
    have h : (a+s*(k%p))%p = (a+s*k)%p := by
      rw [Nat.add_mod_eq_add_mod_left a (Nat.mul_mod_mod _ _ _)]
    rw [hk] at h
    exact h.symm.trans ha

theorem jointAt49 (k : Nat) :
    jointGate true (49+basePeriod*k) = ((k%p₁ != 192) && (k%p₂ != 585)) := by
  obtain ⟨a₁,b₁⟩ := projectedCoords q₁ p₁ 49 k 13 (by decide) (by decide)
  obtain ⟨a₂,b₂⟩ := projectedCoords q₂ p₂ 49 k 2 (by decide) (by decide)
  unfold jointGate gate223 gate727
  rw [a₁,b₁,a₂,b₂]
  change ((((3+13*k)%p₁ != 46) && ((0+2*k)%p₂ != 443))) = _
  apply Bool.eq_iff_iff.mpr
  simp only [Bool.and_eq_true, bne_iff_ne, Ne,
    affineBad (a := 3) (goal := 46) (by decide : Nat.Coprime 13 p₁) (by decide : 192<p₁) (by decide) k,
    affineBad (a := 0) (goal := 443) (by decide : Nat.Coprime 2 p₂) (by decide : 585<p₂) (by decide) k]

theorem jointAt140 (k : Nat) :
    jointGate true (140+basePeriod*k) = ((k%p₁ != 80) && (k%p₂ != 221)) := by
  obtain ⟨a₁,b₁⟩ := projectedCoords q₁ p₁ 140 k 13 (by decide) (by decide)
  obtain ⟨a₂,b₂⟩ := projectedCoords q₂ p₂ 140 k 2 (by decide) (by decide)
  unfold jointGate gate223 gate727
  rw [a₁,b₁,a₂,b₂]
  change ((((10+13*k)%p₁ != 158) && ((1+2*k)%p₂ != 443))) = _
  apply Bool.eq_iff_iff.mpr
  simp only [Bool.and_eq_true, bne_iff_ne, Ne,
    affineBad (a := 10) (goal := 158) (by decide : Nat.Coprime 13 p₁) (by decide : 80<p₁) (by decide) k,
    affineBad (a := 1) (goal := 443) (by decide : Nat.Coprime 2 p₂) (by decide : 221<p₂) (by decide) k]

end A303656.Native223727
