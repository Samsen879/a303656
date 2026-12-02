import Mod31
import TwoSquareDescent

open MovingOffset.ClockLift

namespace MovingOffset.Norm11

private def cellLo (i : Fin 15) (m : Int) : Int :=
  if m ≤ 0 then (i.val : Int)-30*m else 30*m-((i.val : Int)+1)

private def cellHi (i : Fin 15) (m : Int) : Int :=
  if m ≤ 0 then (i.val : Int)+1-30*m else 30*m-(i.val : Int)

private def shiftAt (k : Fin 8) : Int × Int :=
  match k.val with
  | 0 => (-5,2)
  | 1 => (-4,-1)
  | 2 => (-2,1)
  | 3 => (-1,0)
  | 4 => (0,0)
  | 5 => (1,0)
  | 6 => (2,0)
  | _ => (2,1)

set_option maxRecDepth 6000 in
set_option maxHeartbeats 0 in
private theorem boxCover (i j : Fin 15) :
    ∃ k : Fin 8,
      -900 < (cellLo i (shiftAt k).1)^2-11*(cellHi j (shiftAt k).2)^2 ∧
      (cellHi i (shiftAt k).1)^2-11*(cellLo j (shiftAt k).2)^2 < 900 := by
  have verified : ∀ i j : Fin 15, ∃ k : Fin 8,
      -900 < (cellLo i (shiftAt k).1)^2-11*(cellHi j (shiftAt k).2)^2 ∧
      (cellHi i (shiftAt k).1)^2-11*(cellLo j (shiftAt k).2)^2 < 900 := by decide +kernel
  exact verified i j

private theorem inCell (a z : Int) (hz : 0 < z) (ha : 0≤a) (haZ : 2*a≤z) :
    ∃ i : Fin 15, (i.val : Int)*z≤30*a ∧ 30*a≤((i.val : Int)+1)*z := by
  let q := (30*a)/z
  have hq0 : 0≤q := Int.ediv_nonneg (by omega) (by omega)
  have hq1 : q≤15 := Int.ediv_le_of_le_mul hz (by omega)
  have hlo : q*z≤30*a := Int.ediv_mul_le _ (by omega)
  have hhi : 30*a<(q+1)*z := (Int.ediv_lt_iff_lt_mul hz).mp (by change q<q+1; omega)
  by_cases hq14 : q<15
  · let i : Fin 15 := ⟨q.toNat,by omega⟩
    have he : (i.val : Int)=q := Int.toNat_of_nonneg hq0
    exact ⟨i,by rw [he]; exact hlo,by rw [he]; omega⟩
  · have h14 : (14 : Int)*z≤q*z := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    refine ⟨⟨14,by decide⟩,?_⟩
    change 14*z≤30*a ∧ 30*a≤(14+1)*z
    exact ⟨Int.le_trans h14 hlo,by omega⟩

private theorem sqBounds (a z : Int) (i : Fin 15) (m : Int) (hz : 0 < z)
    (h : (i.val : Int)*z≤30*a ∧ 30*a≤((i.val : Int)+1)*z) :
    (cellLo i m)^2*z^2 ≤ (30*(a-m*z))^2 ∧
      (30*(a-m*z))^2 ≤ (cellHi i m)^2*z^2 := by
  let lo := cellLo i m
  let hi := cellHi i m
  let W := 30*(a-m*z)
  have hi0 : 0≤(i.val : Int) := by omega
  have hi15 : (i.val : Int)<15 := by omega
  have hr : (i.val : Int)*z - 30*m*z ≤ W ∧ W ≤ ((i.val : Int)+1)*z-30*m*z := by
    dsimp [W]
    rw [show (30 : Int)*(a-m*z)=30*a-30*m*z by grind only]
    omega
  have hAbs : ∃ w : Int, w^2=W^2 ∧ 0≤lo ∧ lo*z≤w ∧ w≤hi*z := by
    by_cases hm : m≤0
    · refine ⟨W,rfl,?_,?_,?_⟩
      · simp [lo,cellLo,hm]; omega
      · simp only [lo,cellLo,if_pos hm]
        rw [Int.sub_mul]
        exact hr.1
      · simp only [hi,cellHi,if_pos hm]
        rw [Int.sub_mul]
        exact hr.2
    · refine ⟨-W,by grind only,?_,?_,?_⟩
      · simp [lo,cellLo,hm]; omega
      · simp only [lo,cellLo,if_neg hm]
        rw [Int.sub_mul]
        omega
      · simp only [hi,cellHi,if_neg hm]
        rw [Int.sub_mul]
        omega
  obtain ⟨w,hw,hlo,hloW,hhiW⟩ := hAbs
  have hprod : 0≤lo*z := Int.mul_nonneg hlo (by omega)
  have hw0 : 0≤w := Int.le_trans hprod hloW
  have hl := Int.mul_self_le_mul_self hprod hloW
  have hh := Int.mul_self_le_mul_self hw0 hhiW
  rw [show (lo*z)*(lo*z)=lo^2*z^2 by grind only,show w*w=w^2 by grind only,hw] at hl
  rw [show (hi*z)*(hi*z)=hi^2*z^2 by grind only,show w*w=w^2 by grind only,hw] at hh
  exact ⟨hl,hh⟩

private theorem gridApprox (a b z : Int) (hz : 0 < z)
    (ha : 0≤a) (haZ : 2*a≤z) (hb : 0≤b) (hbZ : 2*b≤z) :
    ∃ m n : Int, -(z^2)<(a-m*z)^2-11*(b-n*z)^2 ∧
      (a-m*z)^2-11*(b-n*z)^2<z^2 := by
  obtain ⟨i,hi⟩ := inCell a z hz ha haZ
  obtain ⟨j,hj⟩ := inCell b z hz hb hbZ
  obtain ⟨k,hlo,hhi⟩ := boxCover i j
  let m := (shiftAt k).1
  let n := (shiftAt k).2
  have haBounds := sqBounds a z i m hz hi
  have hbBounds := sqBounds b z j n hz hj
  have hz2 : 0<z^2 := by rw [show z^2=z*z by grind only]; exact Int.mul_pos hz hz
  have hl := Int.mul_lt_mul_of_pos_right hlo hz2
  have hh := Int.mul_lt_mul_of_pos_right hhi hz2
  change -900*z^2<((cellLo i m)^2-11*(cellHi j n)^2)*z^2 at hl
  change ((cellHi i m)^2-11*(cellLo j n)^2)*z^2<900*z^2 at hh
  rw [Int.sub_mul,Int.mul_assoc] at hl hh
  have scale : (30*(a-m*z))^2-11*(30*(b-n*z))^2 =
      900*((a-m*z)^2-11*(b-n*z)^2) := by grind only
  refine ⟨m,n,?_⟩
  omega

/-- An exact norm-Euclidean remainder bound in Z[√11].
The only finite computation is the checked cover of the 15 by 15 boxes. -/
theorem euclideanRemainders (x y z : Int) (Z : Nat) (hz : 0 < Z) (hzEq : z = (Z : Int)) :
    ∃ a b : Int, Congruent z x a ∧ Congruent z y b ∧
      -(z^2)<a^2-11*b^2 ∧ a^2-11*b^2<z^2 := by
  let a₀ := x.bmod Z
  let b₀ := y.bmod Z
  let sa : Int := if a₀<0 then -1 else 1
  let sb : Int := if b₀<0 then -1 else 1
  have hza : 0<z := by rw [hzEq]; omega
  have hab : -z ≤ 2*a₀ ∧ 2*a₀≤z := by rw [hzEq]; exact centered_bound x hz
  have hbb : -z ≤ 2*b₀ ∧ 2*b₀≤z := by rw [hzEq]; exact centered_bound y hz
  have ha : 0≤sa*a₀ ∧ 2*(sa*a₀)≤z := by unfold sa; split <;> simp <;> omega
  have hb : 0≤sb*b₀ ∧ 2*(sb*b₀)≤z := by unfold sb; split <;> simp <;> omega
  obtain ⟨m,n,hnorm⟩ := gridApprox (sa*a₀) (sb*b₀) z hza ha.1 ha.2 hb.1 hb.2
  let A := a₀-sa*m*z
  let B := b₀-sb*n*z
  have hA : A^2=(sa*a₀-m*z)^2 := by
    dsimp only [A,sa]
    split <;> grind only
  have hB : B^2=(sb*b₀-n*z)^2 := by
    dsimp only [B,sb]
    split <;> grind only
  have hxc : Congruent z x a₀ := by rw [hzEq]; exact Int.dvd_self_sub_bmod
  have hyc : Congruent z y b₀ := by rw [hzEq]; exact Int.dvd_self_sub_bmod
  refine ⟨A,B,hxc.trans ⟨sa*m,by dsimp [A]; grind only⟩,
    hyc.trans ⟨sb*n,by dsimp [B]; grind only⟩,?_⟩
  rw [hA,hB]
  exact hnorm

end MovingOffset.Norm11
