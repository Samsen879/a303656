module

public import A303656lean.ProfileProduct
public import A303656lean.ProfileAverage
public import A303656lean.SmallPrimes

/-! Exact kernel calculation for the independent q=120 test in ACP. -/

@[expose] public noncomputable section

namespace AC.Small

open Local Finset

theorem axis120 (b : ℕ) :
    axis 120 b = Nat.lcm (termPeriod 2 3 b)
      (Nat.lcm (termPeriod 3 1 b) (termPeriod 5 1 b)) := by
  rw [show 120 = 2^3 * (3^1 * 5^1) by decide,axis_mul (by decide) (by decide) (by decide),
    axis_mul (by decide) (by decide) (by decide),axis_pow (by decide) (by decide),
    axis_pow (by decide) (by decide),axis_pow (by decide) (by decide)]

theorem periods120 : axis 120 3 = 4 ∧ axis 120 5 = 2 := by
  have a : orderOf ((3:ℕ) : ZMod (2^3)) = 2 :=
    (hasOrder_iff.mp (by decide : HasOrder 8 3 2)).2
  have b : orderOf ((3:ℕ) : ZMod (5^1)) = 4 :=
    (hasOrder_iff.mp (by decide : HasOrder 5 3 4)).2
  have c : orderOf ((5:ℕ) : ZMod (2^3)) = 2 :=
    (hasOrder_iff.mp (by decide : HasOrder 8 5 2)).2
  have d : orderOf ((5:ℕ) : ZMod (3^1)) = 2 :=
    (hasOrder_iff.mp (by decide : HasOrder 3 5 2)).2
  rw [axis120,axis120]
  simp only [termPeriod,ite_eq_right (by decide : ¬2 ∣ 3),ite_eq_right (by decide : ¬2 ∣ 5),
    ite_eq_left (dvd_refl 3),ite_eq_left (dvd_refl 5),ite_eq_right (by decide : ¬3 ∣ 5),
    ite_eq_right (by decide : ¬5 ∣ 3),a,b,c,d]
  decide

def normCount3 (z : ZMod 3) : ℕ := if z = 0 then 1 else 4
def normCount5 (z : ZMod 5) : ℕ := if z = 0 then 9 else 4

theorem normCount3_eq (z : ZMod 3) : beta z = (normCount3 z : ℝ) / 3 := by
  rw [beta_number,table_entries.2.2.1]
  simp [normCount3]

theorem normCount5_eq (z : ZMod 5) : beta z = (normCount5 z : ℝ) / 5 := by
  rw [beta_number,(by decide : ∀ u : ZMod 5, number u = normCount5 u) z]
  norm_num

def tab120 (A : ℤ) (x y : ℕ) : ℕ :=
  table8 (A - 3^x - 5^y) * normCount3 (A - 5^y) * normCount5 (A - 3^x)

def num120 (A : ℤ) : ℕ := ∑ x : ZMod 4, ∑ y : ZMod 2, tab120 A x.val y.val

theorem tab120_eq (A : ℤ) (x y : ℕ) :
    summand 120 A x y = (tab120 A x y : ℝ) / 15 := by
  rw [show 120 = 2^3 * (3^1 * 5^1) by decide,summand_mul (by decide) (by decide) (by decide),
    summand_mul (by decide) (by decide) (by decide),summand_pow (by decide),
    summand_pow (by decide),summand_pow (by decide),factor_two,factor_three]
  have e : factor 5 1 A x y = beta ((A:ZMod 5) - 3^x) := by
    simp only [factor,term,ite_eq_left (dvd_refl 5),ite_eq_right (by decide : ¬5 ∣ 3),
      Nat.cast_ofNat,sub_zero]
  rw [e]
  change beta ((A:ZMod 8) - 3^x - 5^y) *
    (beta ((A:ZMod 3) - 5^y) * beta ((A:ZMod 5) - 3^x)) = _
  rw [beta8,normCount3_eq,normCount5_eq,tab120,Nat.cast_mul,Nat.cast_mul]
  ring

theorem F120 (A : ℤ) : F 120 A = (num120 A:ℝ) / 120 := by
  rw [F_over periods120.1.dvd periods120.2.dvd]
  simp only [tab120_eq,avg,ZMod.card,num120,Nat.cast_sum,← sum_div_by]
  push_cast
  ring

theorem check50 : num120 50 = 56 := by
  decide

end AC.Small
