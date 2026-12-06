import NativePairGates

open MovingOffset.ValuationShells MovingOffset.WeightedClocks MovingOffset.PeriodicTruncation
open MovingOffset.ClockLift

namespace A303656.Native223727

private theorem countToSum (n : Nat) (test : Nat → Bool) :
    countPrefix n test = sumRange n (fun k => if test k then 1 else 0) := by
  unfold countPrefix sumRange
  induction (List.range n) with
  | nil => rfl
  | cons a l ih =>
    rw [List.countP_cons, List.map_cons, List.sum_cons, ih, Nat.add_comm]

private theorem excludeOne (m b : Nat) (hb : b<m) :
    sumRange m (fun k => if k%m != b then 1 else 0) = m-1 := by
  rw [← countToSum]
  have ht := countMod_prefix m m b hb
  have hp : 0<m := by omega
  have h1 : countPrefix m (fun k => k%m == b) = 1 := by
    rw [ht]
    simp [residueMass, Nat.div_self hp]
  have h := List.length_eq_countP_add_countP (fun k => k%m == b) (l := List.range m)
  have he : (List.range m).countP (fun k => decide (¬(k%m == b)=true)) =
      countPrefix m (fun k => k%m != b) := by
    apply List.countP_congr
    intro k _
    simp only [decide_eq_true_eq, bne_iff_ne, beq_iff_eq, Ne]
  rw [List.length_range, he] at h
  change m = countPrefix m (fun k => k%m == b) + countPrefix m (fun k => k%m != b) at h
  omega

private theorem oneLocalPeriod (q p : Nat) (hq : 0<q) (R : Nat → Bool) (bad : Nat → Nat)
    (hd : ∀ a<q, R a → bad a<p) :
    countPrefix (q*p) (fun v => R (v%q) && ((v/q)%p != bad (v%q))) =
      sumRange q (fun a => if R a then p-1 else 0) := by
  rw [countToSum, sumRange_grid]
  apply sumRange_congr
  intro a ha
  have hr (k : Nat) : (a+q*k)%q=a := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha]
  have hk (k : Nat) : (a+q*k)/q=k := by
    rw [Nat.add_mul_div_left _ _ hq, Nat.div_eq_of_lt ha, Nat.zero_add]
  simp only [hr, hk]
  by_cases h : R a = true
  · simp only [h, Bool.true_and, if_true]
    exact excludeOne p (bad a) (hd a ha h)
  · simp only [Bool.eq_false_iff.mpr h, Bool.false_and, Bool.false_eq_true, if_false]
    change sumRange p (fun k => if (false : Bool) then 1 else 0) = 0
    rw [← countToSum]
    simp [countPrefix]

theorem localMarginal223 (c : Bool) : countPrefix (q₁*p₁) (gate223 c) = 444 := by
  unfold gate223
  rw [oneLocalPeriod q₁ p₁ (by decide) (root223 c) (digit223 c)]
  · cases c <;> decide +kernel
  · cases c <;> intro a _ h <;> simp [digit223] <;> split <;> decide

theorem localMarginal727 (c : Bool) : countPrefix (q₂*p₂) (gate727 c) = 726 := by
  unfold gate727
  rw [oneLocalPeriod q₂ p₂ (by decide) (root727 c) (fun _ => digit727 c)]
  · cases c <;> decide +kernel
  · cases c <;> intros <;> decide

theorem marginalCounts (c : Bool) :
    countPrefix liftedPeriod (gate223 c) = 4196244 ∧
    countPrefix liftedPeriod (gate727 c) = 323796 := by
  have a := periodicPrefix _ _ (gate223Periodic c) liftedPeriod
  have b := periodicPrefix _ _ (gate727Periodic c) liftedPeriod
  unfold remainder at a b
  rw [localMarginal223 c, show liftedPeriod%(q₁*p₁)=0 by decide] at a
  rw [localMarginal727 c, show liftedPeriod%(q₂*p₂)=0 by decide] at b
  exact ⟨a,b⟩

private def missingDigit (p b : Nat) (hp : 0<p) : ClockProfile :=
  ⟨p, hp, fun _ k => if k != b then 1 else 0⟩

set_option maxRecDepth 5000 in
theorem twoDigitCount (b₁ b₂ : Nat) (h₁ : b₁<p₁) (h₂ : b₂<p₂) :
    sumRange (p₁*p₂) (fun k => if (k%p₁ != b₁) && (k%p₂ != b₂) then 1 else 0) = 161172 := by
  let c₁ := missingDigit p₁ b₁ (by decide)
  let c₂ := missingDigit p₂ b₂ (by decide)
  have cop : ([c₁,c₂] : List ClockProfile).Pairwise (fun c d => Nat.Coprime c.modulus d.modulus) := by
    apply List.Pairwise.cons
    · intro x hx
      have he : x=c₂ := List.mem_singleton.mp hx
      subst x
      change Nat.Coprime p₁ p₂
      decide
    · exact List.Pairwise.cons (by simp) List.Pairwise.nil
  have h := rowMass [c₁,c₂] cop 0
  change sumRange (p₁*p₂)
    (fun k => (if k%p₁ != b₁ then 1 else 0)*((if k%p₂ != b₂ then 1 else 0)*1)) =
      sumRange p₁ (fun k => if k != b₁ then 1 else 0) *
        (sumRange p₂ (fun k => if k != b₂ then 1 else 0)*1) at h
  have hA : sumRange p₁ (fun k => if k != b₁ then 1 else 0) = p₁-1 := by
    rw [← excludeOne p₁ b₁ h₁]
    apply sumRange_congr
    intro k hk
    rw [Nat.mod_eq_of_lt hk]
  have hB : sumRange p₂ (fun k => if k != b₂ then 1 else 0) = p₂-1 := by
    rw [← excludeOne p₂ b₂ h₂]
    apply sumRange_congr
    intro k hk
    rw [Nat.mod_eq_of_lt hk]
  rw [hA,hB] at h
  refine (sumRange_congr ?_).trans h
  intro k _
  cases (k%p₁ != b₁) <;> cases (k%p₂ != b₂) <;> decide

theorem jointResidueCounts :
    countPrefix (p₁*p₂) (fun k => jointGate true (49+basePeriod*k)) = 161172 ∧
    countPrefix (p₁*p₂) (fun k => jointGate true (140+basePeriod*k)) = 161172 := by
  constructor
  · rw [countToSum]
    simpa only [jointAt49] using twoDigitCount 192 585 (by decide) (by decide)
  · rw [countToSum]
    simpa only [jointAt140] using twoDigitCount 80 221 (by decide) (by decide)

theorem compatibleCount : countPrefix liftedPeriod (jointGate true) = 322344 := by
  rw [show liftedPeriod=basePeriod*(p₁*p₂) by decide, countToSum, sumRange_grid]
  have h : ∀ a < basePeriod,
      sumRange (p₁*p₂) (fun k => if jointGate true (a+basePeriod*k) then 1 else 0) =
        if a=49 ∨ a=140 then 161172 else 0 := by
    intro a ha
    by_cases h49 : a=49
    · subst a
      rw [← countToSum]
      exact jointResidueCounts.1
    · by_cases h140 : a=140
      · subst a
        rw [← countToSum]
        exact jointResidueCounts.2
      · simp only [compatibleOnly ha h49 h140, Bool.false_eq_true, if_false, h49, h140, or_self]
        change sumRange (p₁*p₂) (fun _ => if (false : Bool) then 1 else 0) = 0
        rw [← countToSum]
        simp [countPrefix]
  rw [sumRange_congr h]
  decide +kernel

theorem incompatibleCount : countPrefix liftedPeriod (jointGate false) = 0 := by
  rw [show jointGate false = (fun _ => false) from funext incompatibleRejects]
  simp [countPrefix]

theorem baseCounts :
    countPrefix basePeriod (fun v => root223 true (v%q₁) && root727 true (v%q₂)) = 2 ∧
    countPrefix basePeriod (fun v => root223 false (v%q₁) && root727 false (v%q₂)) = 0 := by
  decide +kernel

theorem productCountercontrols :
    countPrefix liftedPeriod (jointGate true)*liftedPeriod =
      7*(countPrefix liftedPeriod (gate223 true)*countPrefix liftedPeriod (gate727 true)) ∧
    countPrefix liftedPeriod (jointGate false)*liftedPeriod <
      countPrefix liftedPeriod (gate223 false)*countPrefix liftedPeriod (gate727 false) := by
  rw [compatibleCount, incompatibleCount, (marginalCounts true).1, (marginalCounts true).2,
    (marginalCounts false).1, (marginalCounts false).2]
  decide +kernel

theorem nativeWitness :
    J true=11088 ∧ N 49=77647 ∧
      exactPower (V true) p₁ 1 49 = true ∧ exactPower (V true) p₂ 1 49 = true := by
  refine ⟨by decide, by decide, ?_⟩
  have h : jointGate true 49 = true := jointAt49 0
  rw [jointCertified, Bool.and_eq_true] at h
  exact h

/-- Both incompatible marginals have actual witnesses in the same fixed row. -/
theorem incompatibleMarginalWitnesses :
    J false = 1584 ∧ exactPower (V false) p₁ 1 3 = true ∧
      exactPower (V false) p₂ 1 46 = true ∧ ∀ v, jointGate false v = false := by
  exact ⟨by decide, (gate223Certified false 3) ▸ (by decide : gate223 false 3 = true),
    (gate727Certified false 46) ▸ (by decide : gate727 false 46 = true), incompatibleRejects⟩

theorem nativeBlockCounts (c : Bool) :
    countPrefix liftedPeriod (exactPower (V c) p₁ 1) = 4196244 ∧
    countPrefix liftedPeriod (exactPower (V c) p₂ 1) = 323796 ∧
    countPrefix liftedPeriod (fun v => exactPower (V c) p₁ 1 v && exactPower (V c) p₂ 1 v) =
      (if c then 322344 else 0) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [← funext (gate223Certified c)]
    exact (marginalCounts c).1
  · rw [← funext (gate727Certified c)]
    exact (marginalCounts c).2
  · rw [← funext (jointCertified c)]
    cases c
    · exact incompatibleCount
    · exact compatibleCount

theorem jointAnyCompleteWindow (c : Bool) (start : Nat) :
    countWindow start liftedPeriod (fun v => exactPower (V c) p₁ 1 v && exactPower (V c) p₂ 1 v) =
      (if c then 322344 else 0) := by
  rw [← funext (jointCertified c)]
  have h := periodicWindow liftedPeriod (jointGate c) (jointPeriodic c) start liftedPeriod
  have hq : (start+liftedPeriod)/liftedPeriod = start/liftedPeriod+1 := by
    simpa only [Nat.mul_one] using Nat.add_mul_div_left start 1 (by decide : 0<liftedPeriod)
  unfold crossings remainder at h
  rw [hq, Nat.add_sub_cancel_left, Nat.one_mul, Nat.add_mod_right] at h
  rw [Nat.add_right_cancel h]
  cases c
  · exact incompatibleCount
  · exact compatibleCount

theorem nativeWitnessResidues :
    Congruent ((p₁ : Int)^2) (25*V true 49) 21408 ∧
      Congruent ((p₂ : Int)^2) (25*V true 49) 294435 := by
  constructor
  · rw [← scaledNative]
    have h := residueCorrect ((p₁ : Int)^2) true 49 (by decide)
    rwa [show residue ((p₁ : Int)^2) true 49 = 21408 by decide +kernel] at h
  · rw [← scaledNative]
    have h := residueCorrect ((p₂ : Int)^2) true 49 (by decide)
    rwa [show residue ((p₂ : Int)^2) true 49 = 294435 by decide +kernel] at h

end A303656.Native223727
