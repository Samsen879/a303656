import Std

namespace D13GcdAllocation

/-- An exact split of a fixed coprime block, with multiplicities. -/
theorem gcd_split_of_coprime_product {x y block remainder : Nat}
    (product : x*y = block*remainder) (coprime : block.Coprime remainder) :
    x.gcd block * y.gcd block = block := by
  apply Nat.dvd_antisymm
  · have hSquared : x.gcd block * y.gcd block ∣ block*block :=
      Nat.mul_dvd_mul (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_right _ _)
    have hTotal : x.gcd block * y.gcd block ∣ x*y :=
      Nat.mul_dvd_mul (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)
    have h := Nat.dvd_gcd hSquared hTotal
    rwa [product, Nat.gcd_mul_left, coprime.gcd_eq_one, Nat.mul_one] at h
  · have h : block ∣ x*y := ⟨remainder,product⟩
    simpa only [Nat.gcd_comm block x,Nat.gcd_comm block y] using
      (Nat.dvd_gcd_mul_gcd_iff_dvd_mul.mpr h)

theorem right_gcd_of_split {x y block : Nat}
    (blockPos : 0 < block) (split : x.gcd block * y.gcd block = block) :
    y.gcd block = block/(x.gcd block) := by
  have hGcd := Nat.gcd_pos_of_pos_right x blockPos
  exact (Nat.div_eq_of_eq_mul_right hGcd split.symm).symm

/-- A prescribed divisor of the block can be checked on the other side
using only the first side's gcd with the block. -/
theorem right_allocation_test {x y block requested : Nat}
    (blockPos : 0 < block) (split : x.gcd block * y.gcd block = block)
    (part : requested ∣ block) :
    requested ∣ y ↔ requested ∣ block/(x.gcd block) := by
  rw [←right_gcd_of_split blockPos split]
  exact ⟨fun h => Nat.dvd_gcd h part,fun h => Nat.dvd_trans h (Nat.gcd_dvd_left _ _)⟩

/-- A requested subblock leaves a precise amount available to the first side. -/
theorem right_allocation_deficit_test {x y block requested : Nat}
    (blockPos : 0 < block) (split : x.gcd block * y.gcd block = block)
    (part : requested ∣ block) :
    requested ∣ y ↔ x.gcd block ∣ block/requested := by
  calc
    requested ∣ y ↔ requested ∣ block/(x.gcd block) :=
      right_allocation_test blockPos split part
    _ ↔ (x.gcd block)*requested ∣ block :=
      Nat.dvd_div_iff_mul_dvd (Nat.gcd_dvd_right _ _)
    _ ↔ requested*(x.gcd block) ∣ block := by rw [Nat.mul_comm (x.gcd block) requested]
    _ ↔ x.gcd block ∣ block/requested := (Nat.dvd_div_iff_mul_dvd part).symm

theorem whole_allocation_test {x y block : Nat}
    (blockPos : 0 < block) (split : x.gcd block * y.gcd block = block) :
    block ∣ y ↔ x.Coprime block := by
  change block ∣ y ↔ x.gcd block = 1
  constructor
  · intro h
    have hGcd := Nat.gcd_eq_right h
    rw [hGcd] at split
    exact Nat.eq_of_mul_eq_mul_right blockPos (split.trans (Nat.one_mul _).symm)
  · intro h
    rw [h,Nat.one_mul] at split
    exact Nat.gcd_eq_right_iff_dvd.mp split

theorem shared_prime_power_control :
    6*10 = 12*5 ∧ Nat.Coprime 12 5 ∧ Nat.gcd 6 12=6 ∧ Nat.gcd 10 12=2 ∧
    2 ∣ 12/Nat.gcd 6 12 ∧ ¬ 4 ∣ 12/Nat.gcd 6 12 ∧ ¬ Nat.Coprime 6 2 := by
  decide +kernel

theorem shared_remainder_failure :
    6*2=6*2 ∧ ¬ Nat.Coprime 6 2 ∧ Nat.gcd 6 6 * Nat.gcd 2 6 ≠ 6 := by
  decide +kernel

end D13GcdAllocation
