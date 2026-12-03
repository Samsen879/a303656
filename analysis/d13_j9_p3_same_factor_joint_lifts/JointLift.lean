import MixedThreshold

namespace JointLift

def first (L r D : Int) : Int := L+(r-L)%D

/-- The upward-rounded endpoint belongs to the same progression. -/
theorem first_residue (L r D : Int) : first L r D % D = r%D := by
  unfold first
  calc
    (L+(r-L)%D)%D = (L%D+(r-L)%D)%D := by rw [Int.add_emod,Int.emod_emod]
    _ = (L+(r-L))%D := (Int.add_emod L (r-L) D).symm
    _ = r%D := by rw [show L+(r-L)=r by omega]

/-- Existence in a closed interval tests one lift of the full class. -/
theorem first_iff_nonempty {D L H r : Int} (hD : 0 < D) :
    (∃ x : Int, L ≤ x ∧ x ≤ H ∧ x%D = r%D) ↔ first L r D ≤ H := by
  constructor
  · rintro ⟨x,hL,hH,hx⟩
    have hrem : (r-L)%D = (x-L)%D := by
      rw [Int.sub_emod r,Int.sub_emod x,hx]
    have nn : 0 ≤ (x-L)/D := Int.ediv_nonneg (by omega) (by omega)
    have nn' := Int.mul_nonneg (Int.le_of_lt hD) nn
    have he := Int.mul_ediv_add_emod (x-L) D
    unfold first
    rw [hrem]
    omega
  · intro h
    refine ⟨first L r D, ?_,h,first_residue L r D⟩
    have hn := Int.emod_nonneg (r-L) (by omega : D ≠ 0)
    unfold first
    omega

/-- An interval narrower than a progression step has at most one lift. -/
theorem unique_in_short_window {D L H x y : Int} (hD : 0 < D)
    (hw : H-L < D) (hx : L ≤ x ∧ x ≤ H) (hy : L ≤ y ∧ y ≤ H)
    (he : x%D = y%D) : x = y := by
  obtain ⟨k,hk⟩ := Int.dvd_iff_emod_eq_zero.mpr
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp he)
  by_cases h1 : 1 ≤ k
  · have hmul := Int.mul_le_mul_of_nonneg_left h1 (Int.le_of_lt hD)
    rw [Int.mul_one] at hmul
    omega
  by_cases h2 : k ≤ -1
  · have hmul := Int.mul_le_mul_of_nonneg_left h2 (Int.le_of_lt hD)
    rw [Int.mul_neg,Int.mul_one] at hmul
    omega
  have hzero : k = 0 := by omega
  rw [hzero,Int.mul_zero] at hk
  omega

def allows (m n : Nat) (allowM allowN : Nat → Prop) (r : Nat) : Prop :=
  allowM (r%m) ∧ allowN (r%n)

/-- The same joint product residue carries both masks. -/
theorem project {m n M u : Nat} (hm : m ∣ M) (hn : n ∣ M)
    (allowM allowN : Nat → Prop) :
    allows m n allowM allowN (u%M) ↔
      allowM (u%m) ∧ allowN (u%n) := by
  unfold allows
  rw [Nat.mod_mod_of_dvd u hm,Nat.mod_mod_of_dvd u hn]

/-- The labeled lower bound uses one joint lift per factor. This applies
    to any common multiple and keeps every factor occurrence. -/
theorem lower_joint {m n M p q z L : Nat}
    (floorA floorB floorC : Nat → Nat)
    (domainA domainB domainC allowM allowN : Nat → Prop)
    (hM : 0 < M) (hm : m ∣ M) (hn : n ∣ M)
    (hp : floorA (p%M) ≤ p) (hq : floorB (q%M) ≤ q) (hz : floorC (z%M) ≤ z)
    (ha : domainA (p%M)) (hb : domainB (q%M)) (hc : domainC (z%M))
    (h1 : allowM ((p*q*z)%m)) (h2 : allowN ((p*q*z)%n))
    (htable : ∀ r s t, r < M → s < M → t < M →
      domainA r → domainB s → domainC t →
      allows m n allowM allowN ((r*s*t)%M) →
      L ≤ floorA r * floorB s * floorC t) :
    L ≤ p*q*z :=
  MixedThreshold.lower_of_table floorA floorB floorC domainA domainB domainC
    (allows m n allowM allowN) hM hp hq hz ha hb hc
    ((project hm hn allowM allowN).mpr ⟨h1,h2⟩) htable

/-- Source owner-30 order, a short interval, and two different marginal
    witnesses. The same interval contains no common witness. -/
theorem owner30_split_control :
    (296728554385 : Int)%2736 = 1 ∧ (296728554385 : Int)%17 = 3 ∧
    (296728557121 : Int)%2736 = 1 ∧ (296728557121 : Int)%23 = 22 ∧
    ¬ (∃ x : Int, 296728551649 ≤ x ∧ x ≤ 296728557121 ∧
      x%2736 = 1 ∧ x%17 = 3 ∧ x%23 = 22) := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  rintro ⟨x,hlo,hhi,hd,h17,h23⟩
  have h : x = 296728551649 ∨ x = 296728554385 ∨ x = 296728557121 := by omega
  rcases h with h|h|h
  · rw [h] at h17
    exact (by decide : (296728551649 : Int)%17 ≠ 3) h17
  · rw [h] at h23
    exact (by decide : (296728554385 : Int)%23 ≠ 22) h23
  · rw [h] at h17
    exact (by decide : (296728557121 : Int)%17 ≠ 3) h17

example : first 296728551649 296729438113 1069776 = 296729438113 := by decide

/-- The rejected projected sibling with its other two factors fixed. -/
theorem native_signed_lift {x : Int}
    (hx : 296728551649 ≤ x ∧ x ≤ 301761471269)
    (he : x%706654971936 = 299628041329%706654971936) :
    x = 299628041329 :=
  unique_in_short_window (L := 296728551649) (H := 301761471269)
    (by decide) (by decide) hx (by decide) he

def clearedUpper23 (u : Int) : Int := 11*u*u-(9-5*u*u)*(9-5*u*u)

theorem native_upper23_control :
    clearedUpper23 4%23 = 11 ∧
    (∀ x : Fin 23, ((x.val : Int)*x.val)%23 ≠ 11) ∧
    clearedUpper23 10%23 = 1 := by decide

example : (389539265617*299628041329*372400850593 : Int)%17 = 15 ∧
  (389539265617*299628041329*372400850593 : Int)%23 = 4 := by decide

end JointLift

#print axioms JointLift.first_residue
#print axioms JointLift.first_iff_nonempty
#print axioms JointLift.unique_in_short_window
#print axioms JointLift.project
#print axioms JointLift.lower_joint
#print axioms JointLift.owner30_split_control

#print axioms JointLift.native_signed_lift
#print axioms JointLift.native_upper23_control
