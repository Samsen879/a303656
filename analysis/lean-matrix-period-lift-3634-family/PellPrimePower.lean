import MatrixPowerLift
import PellPeriodLocks

namespace PellPrimePower

open MatrixPowerLift
open SplitReflection3557 FreshnessLock3557 NestedSplit3557 UniformOddDepth

def pellMatrix : Mat2 := ⟨4,3,5,4⟩

theorem power_apply (n : Nat) (v : Pair) :
    (Mat2.power pellMatrix n).applyVec v=walk step n v := by
  induction n with
  | zero => simp [Mat2.power,Mat2.applyVec,Mat2.ident,walk]
  | succ n ih =>
    rw [Mat2.power,Mat2.apply_mul,ih]
    rfl

/-- Returning both columns is equivalent to entrywise congruence of the
    actual integer Pell matrix to the identity. -/
theorem return_iff_matrix (m : Int) (n : Nat) :
    MatrixReturn m n ↔ Mat2.ModIdentity m (Mat2.power pellMatrix n) := by
  let A := Mat2.power pellMatrix n
  have he1 : A.applyVec (1,0)=(A.a,A.c) := by simp [Mat2.applyVec]
  have he2 : A.applyVec (0,1)=(A.b,A.d) := by simp [Mat2.applyVec]
  have col1 :
      walk (modStep m) n (red m (1,0))=red m (A.a,A.c) := by
    rw [walk_red,← power_apply,he1]
  have col2 :
      walk (modStep m) n (red m (0,1))=red m (A.b,A.d) := by
    rw [walk_red,← power_apply,he2]
  constructor
  · rintro ⟨h1,h2⟩
    rw [col1] at h1
    rw [col2] at h2
    have ha : A.a%m=1%m := congrArg Prod.fst h1
    have hc : A.c%m=0%m := congrArg Prod.snd h1
    have hb : A.b%m=0%m := congrArg Prod.fst h2
    have hd : A.d%m=1%m := congrArg Prod.snd h2
    obtain ⟨a,ha'⟩ := (congr_iff_dvd _ _ _).mp ha
    obtain ⟨b,hb'⟩ := (congr_iff_dvd _ _ _).mp hb
    obtain ⟨c,hc'⟩ := (congr_iff_dvd _ _ _).mp hc
    obtain ⟨d,hd'⟩ := (congr_iff_dvd _ _ _).mp hd
    refine ⟨⟨a,b,c,d⟩,?_⟩
    apply Mat2.eq_of_entries
    · change A.a=1+m*a
      omega
    · change A.b=0+m*b
      omega
    · change A.c=0+m*c
      omega
    · change A.d=1+m*d
      omega
  · rintro ⟨B,hB⟩
    constructor
    · rw [col1]
      change A=_ at hB
      rw [hB]
      simp [red,Mat2.add,Mat2.ident,Mat2.scale]
    · rw [col2]
      change A=_ at hB
      rw [hB]
      simp [red,Mat2.add,Mat2.ident,Mat2.scale]

theorem return_lift {p r u : Nat} (hr : 1≤r)
    (h : MatrixReturn ((p:Int)^r) u) :
    MatrixReturn ((p:Int)^(r+1)) (u*p) :=
  (return_iff_matrix _ _).mpr (Mat2.period_lift hr ((return_iff_matrix _ _).mp h))

theorem return_lift_iter {p r u : Nat} (hr : 1≤r)
    (h : MatrixReturn ((p:Int)^r) u) (k : Nat) :
    MatrixReturn ((p:Int)^(r+k)) (u*p^k) :=
  (return_iff_matrix _ _).mpr (Mat2.period_lift_iter hr ((return_iff_matrix _ _).mp h) k)

private theorem red_lcm {m n : Nat} {x y : Pair}
    (hm : red (m:Int) x=red (m:Int) y) (hn : red (n:Int) x=red (n:Int) y) :
    red (Nat.lcm m n:Int) x=red (Nat.lcm m n:Int) y := by
  have lift (a b : Int) (h1 : a%(m:Int)=b%(m:Int)) (h2 : a%(n:Int)=b%(n:Int)) :
      a%(Nat.lcm m n:Int)=b%(Nat.lcm m n:Int) := by
    have hm' := (congr_iff_dvd _ _ _).mp h1
    have hn' := (congr_iff_dvd _ _ _).mp h2
    apply (congr_iff_dvd _ _ _).mpr
    exact Int.ofNat_dvd_left.mpr
      (Nat.lcm_dvd (Int.ofNat_dvd_left.mp hm') (Int.ofNat_dvd_left.mp hn'))
  exact Prod.ext (lift _ _ (congrArg Prod.fst hm) (congrArg Prod.fst hn))
    (lift _ _ (congrArg Prod.snd hm) (congrArg Prod.snd hn))

/-- Simultaneous complete returns combine at the lcm of their moduli. -/
theorem return_lcm {m n j : Nat} (hm : MatrixReturn (m:Int) j)
    (hn : MatrixReturn (n:Int) j) : MatrixReturn (Nat.lcm m n:Int) j := by
  obtain ⟨hm1,hm2⟩ := hm
  obtain ⟨hn1,hn2⟩ := hn
  rw [walk_red] at hm1 hm2 hn1 hn2
  constructor
  · rw [walk_red]
    exact red_lcm hm1 hn1
  · rw [walk_red]
    exact red_lcm hm2 hn2

theorem return_at_multiple {m : Int} {j k : Nat}
    (h : MatrixReturn m j) (hd : j∣k) : MatrixReturn m k := by
  obtain ⟨t,rfl⟩ := hd
  exact matrix_return_mul h t

/-- A genuine lift beyond the base #3634 modulus 29², using the generic
    theorem rather than a new binary evaluation at the larger modulus. -/
theorem order29_cubed_upper : MatrixReturn ((29:Int)^3) (870*29) := by
  apply return_lift (p:=29) (r:=2) (by decide)
  exact PellBinary3557.matrix_return_of_coeff (fuel:=10) (by decide) (by decide)

/-- Keeping 870 unchanged really fails at the next native digit. -/
theorem unchanged29_period_fails : ¬ MatrixReturn ((29:Int)^3) 870 := by
  intro h
  have h0 := PellPeriodLocks.height_residue_of_index_congr (s:=0) (i:=0) (j:=870) h (by decide)
  have hread := PellBinary3557.height_read (m:=(29:Int)^3) (n:=870) (s:=0)
    (fuel:=10) (a:=1) (b:=15138) (by decide) (by decide)
  rw [hread] at h0
  change (16894:Int)=74 at h0
  exact (by decide : (16894:Int)≠74) h0

end PellPrimePower

#print axioms PellPrimePower.return_iff_matrix
#print axioms PellPrimePower.return_lift
#print axioms PellPrimePower.return_lift_iter
#print axioms PellPrimePower.return_lcm
#print axioms PellPrimePower.order29_cubed_upper

#print axioms PellPrimePower.unchanged29_period_fails
