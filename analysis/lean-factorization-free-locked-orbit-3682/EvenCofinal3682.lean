import LockedOrbit

namespace EvenCofinal3682

open LockedOrbit

def F : Nat := 15741
def J : Int := 20514
def retainedZeros : Nat := Nat.lcm 211 1187
def zeros (k : Nat) : Nat := Nat.lcm k retainedZeros

private def primeMask (p : Nat) : Bool :=
  (List.range (p+1)).all fun d => decide (d∣p → d=1 ∨ d=p)

private theorem gcd_one_of_avoids {p z : Nat} (hp : 0<p) (hm : primeMask p=true)
    (h : ¬ p∣z) : Nat.gcd p z=1 := by
  have hd : Nat.gcd p z∣p := Nat.gcd_dvd_left p z
  have hmem : Nat.gcd p z∈List.range (p+1) :=
    List.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_of_dvd hp hd))
  have hz := (of_decide_eq_true (List.all_eq_true.mp hm _ hmem)) hd
  exact hz.elim id (fun he => False.elim (h (he ▸ Nat.gcd_dvd_right p z)))

/-- A nontrivial divisor of the supported inner clock contains one
    of the three supported primes. No data about exterior factors enter. -/
theorem supported_nontrivial {w r s t : Nat} (hw : 1<w)
    (hd : w∣3^r*11^s*53^t) : 3∣w ∨ 11∣w ∨ 53∣w := by
  by_cases h3 : 3∣w
  · exact Or.inl h3
  by_cases h11 : 11∣w
  · exact Or.inr (Or.inl h11)
  by_cases h53 : 53∣w
  · exact Or.inr (Or.inr h53)
  have hg3 : Nat.gcd (3^r) w=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) h3)
  have hg11 : Nat.gcd (11^s) w=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) h11)
  have hg53 : Nat.gcd (53^t) w=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) h53)
  have hg := Nat.gcd_eq_right_iff_dvd.mpr hd
  rw [Nat.gcd_mul_left_left_of_gcd_eq_one hg53,Nat.gcd_mul_left_left_of_gcd_eq_one hg11,hg3] at hg
  omega

private theorem gcd_three_power_bound {Z : Nat} (h3 : 3∣Z) (h9 : ¬ 9∣Z) (r : Nat) :
    Nat.gcd (3^r) Z∣3 := by
  cases r with
  | zero => simp
  | succ r =>
    obtain ⟨v,hv⟩ := h3
    have hv3 : ¬3∣v := by
      intro h
      apply h9
      rw [hv]
      exact Nat.mul_dvd_mul_left 3 h
    have hg : Nat.gcd (3^r) v=1 :=
      Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) hv3)
    rw [hv,Nat.pow_succ',Nat.gcd_mul_left,hg,Nat.mul_one]
    exact Nat.dvd_refl _

private theorem composite_bound {D Z r s t : Nat} (hD : D∣3^r*11^s*53^t)
    (h3 : 3∣Z) (h9 : ¬ 9∣Z) (h11 : ¬ 11∣Z) (h53 : ¬ 53∣Z) :
    Nat.gcd D Z∣3 := by
  have hg11 : Nat.gcd (11^s) Z=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) h11)
  have hg53 : Nat.gcd (53^t) Z=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (gcd_one_of_avoids (by decide) (by decide) h53)
  have h := Nat.gcd_dvd_gcd_of_dvd_left Z hD
  rw [Nat.gcd_mul_left_left_of_gcd_eq_one hg53,Nat.gcd_mul_left_left_of_gcd_eq_one hg11] at h
  exact Nat.dvd_trans h (gcd_three_power_bound h3 h9 r)

private theorem zero_avoids {c k : Nat} (hm : Nat.gcd c retainedZeros=1) (h : ¬ c∣k) :
    ¬ c∣zeros k := by
  intro hz
  have hh := Nat.gcd_eq_left_iff_dvd.mpr hz
  rw [zeros,exterior_does_not_enlarge_overlap hm] at hh
  exact h (Nat.gcd_eq_left_iff_dvd.mp hh)

/-- All depths on the three supported primes are permitted. The old
    inert-prime zero digits do not increase the effective overlap. -/
theorem paid_overlap {n r s t k : Nat} (hn : n=3^r*11^s*53^t)
    (h3 : 3∣k) (h9 : ¬ 9∣k) (h11 : ¬ 11∣k) (h53 : ¬ 53∣k) :
    Nat.gcd (Nat.lcm n F) (zeros k)∣3 := by
  have he : n*F=3^(r+3)*11^(s+1)*53^(t+1) := by
    rw [hn,Nat.pow_add,Nat.pow_add,Nat.pow_add]
    change (3^r*11^s*53^t)*(3^3*11^1*53^1)=
      (3^r*3^3)*(11^s*11^1)*(53^t*53^1)
    ac_rfl
  have hD := Nat.lcm_dvd_mul n F
  rw [he] at hD
  exact composite_bound hD (Nat.dvd_trans h3 (Nat.dvd_lcm_left _ _))
    (zero_avoids (by decide) h9) (zero_avoids (by decide) h11) (zero_avoids (by decide) h53)

def Locks (k j : Nat) : Prop :=
  k∣j ∧ j%106=56 ∧ j%297=21 ∧ 211∣j ∧ 1187∣j

theorem recover_locks {k j : Nat} (h2 : 2∣k) (hz : zeros k∣j)
    (hj : (F:Int)∣(j:Int)-J) : Locks k j := by
  have hk := Nat.dvd_trans (Nat.dvd_lcm_left k retainedZeros) hz
  have hold := Nat.dvd_trans (Nat.dvd_lcm_right k retainedZeros) hz
  have hd2 : (2:Int)∣(j:Int)-J := Int.dvd_sub
    (Int.natCast_dvd_natCast.mpr (Nat.dvd_trans h2 hk)) (by decide)
  have hd53 : (53:Int)∣(j:Int)-J := Int.dvd_trans (by decide : (53:Int)∣(F:Int)) hj
  have hd106 : (106:Int)∣(j:Int)-J :=
    Int.ofNat_dvd_left.mpr (show Nat.lcm 2 53∣((j:Int)-J).natAbs from
      Nat.lcm_dvd (Int.ofNat_dvd_left.mp hd2) (Int.ofNat_dvd_left.mp hd53))
  have hd297 : (297:Int)∣(j:Int)-J := Int.dvd_trans (by decide : (297:Int)∣(F:Int)) hj
  have h1 := (CongruenceJoin.congruent_iff_dvd 106 _ _).mpr hd106
  have h2' := (CongruenceJoin.congruent_iff_dvd 297 _ _).mpr hd297
  exact ⟨hk,Int.ofNat_inj.mp h1,Int.ofNat_inj.mp h2',
    Nat.dvd_trans (Nat.dvd_lcm_left 211 1187) hold,
    Nat.dvd_trans (Nat.dvd_lcm_right 211 1187) hold⟩

/-- The two power tests produce a positive scalar witness satisfying both
    original old phases and all three zero congruences. -/
theorem cofinal_witness {α : Type} {read : Int → α} {n d g H r s t k : Nat} {b : Int}
    (hn : n=3^r*11^s*53^t) (hd : 0<d) (hH : 0<H) (hk : 0<k) (h2 : 2∣k)
    (h3 : 3∣k) (h9 : ¬ 9∣k) (h11 : ¬ 11∣k) (h53 : ¬ 53∣k)
    (hchart : ExactCycle read (n*d)) (hnd : Nat.gcd n d=1) (hFd : Nat.gcd F d=1)
    (order : ∀ z : Nat, n∣g*z ↔ H∣z)
    (houtside : read (b*(n:Int))=read 0)
    (hinside : read (((b-(g:Int)*J)*(d:Int))*(H/Nat.gcd H F:Nat))=read 0) :
    ∃ j : Nat, 0<j ∧ Locks k j ∧ d∣j ∧ read ((g:Int)*j)=read b := by
  have hnp : 0<n := by
    rw [hn]
    exact Nat.mul_pos (Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide)))
      (Nat.pow_pos (by decide))
  have hp := paid_overlap hn h3 h9 h11 h53
  have hpayF := Nat.dvd_trans hp (by decide : 3∣F)
  have hpayJ := Int.dvd_trans (Int.natCast_dvd_natCast.mpr hp) (by decide : (3:Int)∣J)
  have hz : 0<zeros k := Nat.lcm_pos hk (by decide)
  obtain ⟨j,hj,hF,hZ,hdj,hg⟩ :=
    (locked_power_criterion hnp hd hH (by decide) hz hchart order hnd hFd hpayF hpayJ).mp
      ⟨houtside,hinside⟩
  exact ⟨j,hj,recover_locks h2 hZ hF,hdj,hg⟩

end EvenCofinal3682

#print axioms EvenCofinal3682.paid_overlap
#print axioms EvenCofinal3682.recover_locks
#print axioms EvenCofinal3682.cofinal_witness
