import FreshnessLock3557

namespace ReflectionControls3557

open SplitReflection3557 FreshnessLock3557

theorem published_factors :
    Split 34 10 1 3 ∧ Split 52 4 5 6 ∧ Split 754 10 19 15 := by
  exact ⟨⟨by decide,by decide,by decide,by decide,by decide⟩,
    ⟨by decide,by decide,by decide,by decide,by decide⟩,
    ⟨by decide,by decide,by decide,by decide,by decide⟩⟩

set_option maxRecDepth 8192 in
/-- The actual period of the ordered state used for the shift-52 control. -/
theorem period121 : walk (modStep 121) 110 (red 121 (1,1))=red 121 (1,1) := by decide

set_option maxRecDepth 8192 in
/-- Both matrix columns return as well, as the source's matrix check requires. -/
theorem basis121 :
    walk (modStep 121) 110 (1,0)=(1,0) ∧
    walk (modStep 121) 110 (0,1)=(0,1) :=
  by decide

set_option maxRecDepth 8192 in
theorem published52_state : red 121 (orbit 347536890)=(12,100) := by
  rw [orbit_period 121 period121]
  decide

theorem published52_residue :
    (height (orbit 347536890)-52)%121=110 := by
  have h :
      (height (orbit 347536890)-52)%121=(height (red 121 (orbit 347536890))-52)%121 :=
    residue_height (Int.emod_emod _ _).symm
  rw [h,published52_state]
  decide

theorem published52_locked :
    ∀ t : Nat, 0<height (orbit (347536890+89256597474000*t))-52 ∧
      Depth 11 1 (height (orbit (347536890+89256597474000*t))-52) := by
  have hd110 : Depth 11 1 110 := by decide
  have hd : Depth 11 1 (height (orbit 347536890)-52) :=
    (depth_congr (p:=11) (n:=1) published52_residue).mpr hd110
  have hl := lock_stride (p:=11) (s:=52) (n:=1) (j:=347536890) (k:=89256597474000)
    period121 (by decide) hd
  intro t
  have hm := height_mono (Nat.zero_le (347536890+89256597474000*t))
  change 74≤height (orbit (347536890+89256597474000*t)) at hm
  exact ⟨by omega,hl t⟩

/-- The publication's valuation-one remainder cannot be locked modulo p alone. -/
theorem shallow_modulus_rejected :
    (110:Int)%11=(121:Int)%11 ∧ Depth 11 1 110 ∧ ¬ Depth 11 1 121 := by decide

/-- Without ordinary coordinate coprimality, a common divisor can escape 2ab. -/
theorem nonprimitive_rejected :
    (3:Int)∣left 1 1 (3,3) ∧ (3:Int)∣right 1 1 (3,3) ∧ ¬ (3:Int)∣(2*1*1) := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- The shift-52 reflection at -1 copies to 659 modulo 14520.
    The conjugate factor and the quotient are both evaluated exactly. -/
theorem reflected52_control :
    right 5 6 (orbit 0)=11 ∧
    14520∣(left 5 6 (orbit 659)-left 5 6 (signedOrbit (Int.negSucc 0))) ∧
    (left 5 6 (orbit 659)/11)%1320=1319 ∧
    Depth 227 1 (left 5 6 (orbit 659)/11) ∧ Int.gcd 227 (2*5*6*4*11)=1 := by decide

set_option maxRecDepth 8192 in
/-- The constructed fresh prime is 3 mod 4, with its entire strict
    positive proper-divisor range checked. -/
theorem constructed_prime227 :
    1 < (227:Nat) ∧ (227:Nat)%4=3 ∧
      ∀ d : Fin 227, 2≤d.val → 227 % d.val≠0 := by decide

theorem reflected52_fresh : Depth 227 1 (height (orbit 659)-52) := by
  have hcopy := reflected52_control.2.1
  have hh : 4*right 5 6 (orbit 0)*330 ∣
      left 5 6 (orbit 659)-left 5 6 (signedOrbit (Int.negSucc 0)) := by
    rw [reflected52_control.1]
    exact hcopy
  have hm := height_mono (Nat.zero_le 659)
  change 74≤height (orbit 659) at hm
  have hx := reflected_candidate (F:=330) published_factors.2.1 (by omega) hh
  have ht := hx.2.2.2 227 1
  rw [reflected52_control.1] at ht
  exact ht reflected52_control.2.2.2.2 (by decide) reflected52_control.2.2.2.1

set_option maxRecDepth 8192 in
theorem reflected52_period : walk (modStep 14520) 660 (red 14520 (1,1))=red 14520 (1,1) := by
  have h1 : walk (modStep 14520) 110 (1,1)=(3631,8471) := by decide
  have h2 : walk (modStep 14520) 110 (3631,8471)=(1,9681) := by decide
  have h3 : walk (modStep 14520) 110 (1,9681)=(3631,3631) := by decide
  have h4 : walk (modStep 14520) 110 (3631,3631)=(1,4841) := by decide
  have h5 : walk (modStep 14520) 110 (1,4841)=(3631,13311) := by decide
  have h6 : walk (modStep 14520) 110 (3631,13311)=(1,1) := by decide
  change walk (modStep 14520) (110+110+110+110+110+110) (1,1)=(1,1)
  rw [walk_add,walk_add,walk_add,walk_add,walk_add,h1,h2,h3,h4,h5,h6]

theorem reflected52_copy_exists :
    ∃ i : Nat, 14520∣left 5 6 (orbit (0+1*i))-left 5 6 (signedOrbit (Int.negSucc 0)) :=
  reflected_congruence_from_return (a:=5) (b:=6) (F:=330)
    (e:=0) (k:=1) (t:=0) (h:=660) (by decide) (by decide) reflected52_period

theorem zero_factor_control :
    Split 74 210 1 1 ∧ height (orbit 0)=74 ∧ left 1 1 (orbit 0)=0 ∧ right 1 1 (orbit 0)=2 :=
  ⟨⟨by decide,by decide,by decide,by decide,by decide⟩,by decide,by decide,by decide⟩

#print axioms published_factors
#print axioms basis121
#print axioms published52_residue
#print axioms published52_locked
#print axioms shallow_modulus_rejected
#print axioms nonprimitive_rejected
#print axioms reflected52_control
#print axioms constructed_prime227
#print axioms reflected52_fresh
#print axioms reflected52_period
#print axioms reflected52_copy_exists
#print axioms zero_factor_control

end ReflectionControls3557
