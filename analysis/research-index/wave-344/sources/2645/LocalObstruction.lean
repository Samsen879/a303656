import MovingOffset

namespace MovingOffset

private theorem mul_den (r : Rat) : r * (r.den : Rat) = (r.num : Rat) := by
  have h : (r.den : Rat) ≠ 0 := Rat.ne_of_gt (Rat.natCast_pos.mpr r.den_pos)
  calc
    r * (r.den : Rat) = ((r.num : Rat) / (r.den : Rat)) * (r.den : Rat) := by
      congr 1
      simpa only [Rat.divInt_eq_div, Rat.intCast_natCast] using (Rat.num_divInt_den r).symm
    _ = _ := Rat.div_mul_cancel h

/-- Clearing denominators preserves the norm equation and produces a positive denominator. -/
theorem clearDenominators (A N : Int) {x y : Rat} (h : Norm A N x y) :
    ∃ (X Y : Int) (Z : Nat), 0 < Z ∧ X^2 - A*Y^2 = N*(Z : Int)^2 := by
  let X := x.num * (y.den : Int)
  let Y := y.num * (x.den : Int)
  let Z := x.den * y.den
  have hz : 0 < Z := Nat.mul_pos x.den_pos y.den_pos
  have hx : (X : Rat) = x * (Z : Rat) := by
    simp only [X, Z, Rat.intCast_mul, Rat.natCast_mul, Rat.intCast_natCast]
    have he := mul_den x
    grind only
  have hy : (Y : Rat) = y * (Z : Rat) := by
    simp only [Y, Z, Rat.intCast_mul, Rat.natCast_mul, Rat.intCast_natCast]
    have he := mul_den y
    grind only
  refine ⟨X, Y, Z, hz, ?_⟩
  have he : ((X : Rat)^2 - (A : Rat)*(Y : Rat)^2) = (N : Rat)*(Z : Rat)^2 := by
    unfold Norm at h
    rw [hx, hy]
    calc
      (x * (Z : Rat))^2 - (A : Rat)*(y*(Z : Rat))^2 =
          (x^2 - (A : Rat)*y^2)*(Z : Rat)^2 := by grind only
      _ = _ := by rw [h]
  exact_mod_cast he

/-- A local proof that every homogeneous solution has a common divisor. -/
def LocalStep (p : Nat) (A N : Int) : Prop :=
  ∀ X Y Z : Int, X^2 - A*Y^2 = N*Z^2 → (p : Int) ∣ X ∧ (p : Int) ∣ Y ∧ (p : Int) ∣ Z

private theorem noHomogeneous (p : Nat) (hp : 1 < p) (A N : Int)
    (step : LocalStep p A N) (Z : Nat) (hz : 0 < Z) (X Y : Int)
    (eq : X^2 - A*Y^2 = N*(Z : Int)^2) : False := by
  obtain ⟨⟨x, rfl⟩, ⟨y, rfl⟩, hZ⟩ := step X Y Z eq
  obtain ⟨z, hzEq⟩ := Int.natCast_dvd_natCast.mp hZ
  have hpos : 0 < z := by
    cases z with
    | zero => simp at hzEq; omega
    | succ n => omega
  have hlt : z < Z := by
    rw [hzEq]
    have h := Nat.mul_lt_mul_of_pos_right hp hpos
    simpa using h
  have hp0 : (p : Int)^2 ≠ 0 := by
    have hp' : (p : Int) ≠ 0 := by omega
    simpa [Int.pow_succ] using Int.mul_ne_zero hp' hp'
  rw [hzEq, Int.natCast_mul] at eq
  have eq' : (p : Int)^2 * (x^2 - A*y^2) = (p : Int)^2 * (N*(z : Int)^2) := by
    calc
      _ = ((p : Int)*x)^2 - A*((p : Int)*y)^2 := by grind only
      _ = _ := by rw [eq]; grind only
  exact noHomogeneous p hp A N step z hpos x y ((Int.mul_eq_mul_left_iff hp0).mp eq')
termination_by Z

theorem rejectOfLocal (p : Nat) (hp : 1 < p) (A N : Int) (step : LocalStep p A N) :
    ¬ ∃ x y, Norm (A : Rat) (N : Rat) x y := by
  rintro ⟨x, y, h⟩
  obtain ⟨X, Y, Z, hpos, eq⟩ := clearDenominators A N h
  exact noHomogeneous p hp A N step Z hpos X Y eq

/-- An inert modulus supplies anisotropy and prime divisibility as separate hypotheses.
The exact-one test is p ∣ N and p² ∤ N. -/
theorem inertStep (p : Nat) (hp : 1 < p) (A N : Int)
    (primeDvd : ∀ x y : Int, (p : Int) ∣ x*y → (p : Int) ∣ x ∨ (p : Int) ∣ y)
    (anisotropic : ∀ x y : Int, (p : Int) ∣ x^2 - A*y^2 → (p : Int) ∣ x ∧ (p : Int) ∣ y)
    (hN : (p : Int) ∣ N) (hExact : ¬(p : Int)^2 ∣ N) : LocalStep p A N := by
  intro X Y Z eq
  have hp0 : (p : Int) ≠ 0 := by omega
  obtain ⟨n, hn⟩ := hN
  have hxy : (p : Int) ∣ X^2 - A*Y^2 := by
    rw [eq, hn, Int.mul_assoc]
    exact Int.dvd_mul_right _ _
  obtain ⟨hX, hY⟩ := anisotropic X Y hxy
  refine ⟨hX, hY, ?_⟩
  obtain ⟨x, rfl⟩ := hX
  obtain ⟨y, rfl⟩ := hY
  have hcancel : (p : Int) * ((p : Int)*(x^2-A*y^2)) = (p : Int) * (n*Z^2) := by
    calc
      _ = ((p : Int)*x)^2-A*((p : Int)*y)^2 := by grind only
      _ = _ := by rw [eq, hn]; grind only
  have he : (p : Int) * (x^2-A*y^2) = n*Z^2 := (Int.mul_eq_mul_left_iff hp0).mp hcancel
  have hdiv : (p : Int) ∣ n*Z^2 := he ▸ Int.dvd_mul_right _ _
  have hnon : ¬ (p : Int) ∣ n := by
    rintro ⟨k, rfl⟩
    apply hExact
    exact ⟨k, by rw [hn]; grind only⟩
  have hz2 := (primeDvd n (Z^2) hdiv).resolve_left hnon
  rw [show Z^2 = Z*Z by grind only] at hz2
  exact (primeDvd Z Z hz2).elim id id

private theorem fin11 (x : Int) : ∃ a : Fin 11, (a.val : Int) = x % 11 := by
  have h0 := Int.emod_nonneg x (by decide : (11 : Int) ≠ 0)
  have h1 := Int.emod_lt_of_pos x (by decide : (0 : Int) < 11)
  exact ⟨⟨(x % 11).toNat, by omega⟩, Int.toNat_of_nonneg h0⟩

private theorem square_zero_11 (x : Int) (h : x^2 % 11 = 0) : (11 : Int) ∣ x := by
  obtain ⟨a, ha⟩ := fin11 x
  have hr : ((a.val : Int)^2) % 11 = 0 := by
    rw [ha, show (x % 11)^2 % 11 = x^2 % 11 by simp [Int.pow_succ, Int.mul_emod]]
    exact h
  have hf : ∀ a : Fin 11, ((a.val : Int)^2) % 11 = 0 → a.val = 0 := by decide
  exact Int.dvd_of_emod_eq_zero (by simpa [hf a hr] using ha.symm)

private theorem ramified_pair_11 (y z : Int) (h : (y^2 + 5*z^2) % 11 = 0) :
    (11 : Int) ∣ y ∧ (11 : Int) ∣ z := by
  obtain ⟨a, ha⟩ := fin11 y
  obtain ⟨b, hb⟩ := fin11 z
  have hf : ∀ a b : Fin 11, ((a.val : Int)^2 + 5*(b.val : Int)^2) % 11 = 0 →
      a.val = 0 ∧ b.val = 0 := by decide
  have hr : ((a.val : Int)^2 + 5*(b.val : Int)^2) % 11 = 0 := by
    rw [ha, hb]
    simpa [Int.pow_succ, Int.add_emod, Int.mul_emod] using h
  obtain ⟨hya, hzb⟩ := hf a b hr
  exact ⟨Int.dvd_of_emod_eq_zero (by simpa [hya] using ha.symm),
      Int.dvd_of_emod_eq_zero (by simpa [hzb] using hb.symm)⟩

/-- Valid for every integer target in the residue class used by the H91 fixture. -/
theorem ramified11Step (N : Int) (hN : N % 121 = 55) : LocalStep 11 11 N := by
  intro X Y Z he
  obtain ⟨n, hn⟩ : ∃ n : Int, N = 55 + 121*n := ⟨N/121, by omega⟩
  have hx2 : X^2 = 11*(Y^2+(5+11*n)*Z^2) := by rw [hn] at he; grind only
  have hx := square_zero_11 X (by rw [hx2]; simp)
  refine ⟨hx, ?_⟩
  obtain ⟨x, rfl⟩ := hx
  have eq : Y^2+5*Z^2 = 11*(x^2-n*Z^2) := by
    have hh : (11 : Int) * (11*x^2) = 11*(Y^2+(5+11*n)*Z^2) := by
      calc
        _ = (11*x)^2 := by grind only
        _ = _ := hx2
    grind only
  exact ramified_pair_11 Y Z (by rw [eq]; simp)

theorem rejectRamified11 (N : Int) (hN : N % 121 = 55) :
    ¬ ∃ x y, Norm 11 (N : Rat) x y :=
  rejectOfLocal 11 (by decide) 11 N (ramified11Step N hN)

end MovingOffset
