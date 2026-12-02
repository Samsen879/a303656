import ClockLift

namespace MovingOffset.ClockLift

def PairCongruent (m : Int) (x y : Int × Int) : Prop :=
  Congruent m x.1 y.1 ∧ Congruent m x.2 y.2

private theorem pairMul_assoc (D : Int) (x y z : Int × Int) :
    pairMul D (pairMul D x y) z = pairMul D x (pairMul D y z) := by
  apply Prod.ext <;> simp only [pairMul] <;> grind only

private theorem pairMul_one (D : Int) (x : Int × Int) :
    pairMul D x (1,0) = x := by
  apply Prod.ext <;> simp [pairMul]

theorem pair_congr_mul (D : Int) {m : Int} {x u y v : Int × Int}
    (hx : PairCongruent m x u) (hy : PairCongruent m y v) :
    PairCongruent m (pairMul D x y) (pairMul D u v) := by
  refine ⟨(hx.1.mul hy.1).add (((Congruent.refl m D).mul hx.2).mul hy.2),
    (hx.1.mul hy.2).add (hx.2.mul hy.1)⟩

private theorem state_add (D : Int) (base step : Int × Int) (e f : Nat) :
    state D base step (e+f) = state D (state D base step e) step f := by
  induction f with
  | zero => rfl
  | succ f ih =>
    change pairMul D (state D base step (e+f)) step =
      pairMul D (state D (state D base step e) step f) step
    rw [ih]

def power (D : Int) (base : Int × Int) (e : Nat) : Int × Int :=
  state D (1,0) base e

theorem state_eq_mul (D : Int) (base step : Int × Int) (e : Nat) :
    state D base step e = pairMul D base (power D step e) := by
  induction e with
  | zero => exact (pairMul_one D base).symm
  | succ e ih => simp only [state, power, ih, pairMul_assoc]

theorem power_add (D : Int) (base : Int × Int) (e f : Nat) :
    power D base (e+f) = pairMul D (power D base e) (power D base f) := by
  calc
    _ = state D (power D base e) base f := state_add D (1,0) base e f
    _ = _ := state_eq_mul D _ _ _

theorem power_one (D : Int) (base : Int × Int) :
    power D base 1 = base := by
  apply Prod.ext <;> simp [power, state, pairMul]

theorem state_congr (D : Int) {m : Int} {x y u v : Int × Int}
    (hx : PairCongruent m x y) (hu : PairCongruent m u v) (e : Nat) :
    PairCongruent m (state D x u e) (state D y v e) := by
  induction e with
  | zero => exact hx
  | succ e ih => exact pair_congr_mul D ih hu

def reducePair (m : Int) (x : Int × Int) : Int × Int := (x.1 % m,x.2 % m)

theorem pair_congr_reduce (m : Int) (x : Int × Int) :
    PairCongruent m x (reducePair m x) :=
  ⟨Int.dvd_self_sub_emod,Int.dvd_self_sub_emod⟩

theorem pair_congr_trans {m : Int} {x y z : Int × Int} (h₁ : PairCongruent m x y)
    (h₂ : PairCongruent m y z) : PairCongruent m x z :=
  ⟨h₁.1.trans h₂.1,h₁.2.trans h₂.2⟩

/-- Binary modular powering with an explicit fuel bound. -/
def powerMod (D m : Int) (base : Int × Int) (e : Nat) : Nat → Int × Int
  | 0 => (1,0)
  | fuel+1 =>
    let half := powerMod D m base (e/2) fuel
    let square := pairMul D half half
    reducePair m (if e%2=0 then square else pairMul D square base)

theorem powerMod_correct (D m : Int) (base : Int × Int) (e fuel : Nat) (h : e < 2^fuel) :
    PairCongruent m (power D base e) (powerMod D m base e fuel) := by
  induction fuel generalizing e with
  | zero =>
    have he : e = 0 := by simp at h; omega
    subst e
    exact ⟨Congruent.refl _ _,Congruent.refl _ _⟩
  | succ fuel ih =>
    have hhalf : e/2 < 2^fuel := by rw [Nat.pow_succ] at h; omega
    have hh := ih (e/2) hhalf
    have hsq := pair_congr_mul D hh hh
    by_cases he : e%2 = 0
    · have heq : e = e/2+e/2 := by omega
      have heven := (power_add D base (e/2) (e/2)).symm
      rw [← heq] at heven
      rw [← heven]
      simp only [powerMod, he, if_true]
      exact pair_congr_trans hsq (pair_congr_reduce _ _)
    · have heq : e = e/2+e/2+1 := by omega
      have hodd : pairMul D
          (pairMul D (power D base (e/2)) (power D base (e/2))) base =
          power D base e := by
        calc
          _ = pairMul D (power D base (e/2+e/2)) (power D base 1) := by
            rw [power_add D base (e/2) (e/2), power_one D base]
          _ = power D base (e/2+e/2+1) := (power_add D base (e/2+e/2) 1).symm
          _ = _ := congrArg (power D base) heq.symm
      rw [← hodd]
      simp only [powerMod, he, if_false]
      have hbase : PairCongruent m base base := ⟨Congruent.refl _ _,Congruent.refl _ _⟩
      exact pair_congr_trans (pair_congr_mul D hsq hbase) (pair_congr_reduce _ _)

def pairNorm (D : Int) (x : Int × Int) : Int := x.1^2-D*x.2^2

theorem pairNorm_mul (D : Int) (x y : Int × Int) :
    pairNorm D (pairMul D x y) = pairNorm D x * pairNorm D y := by
  simp only [pairNorm, pairMul]
  grind only

theorem power_norm (D : Int) (base : Int × Int) (e : Nat) :
    pairNorm D (power D base e) = (pairNorm D base)^e := by
  induction e with
  | zero =>
    change pairNorm D (1,0) = _
    simp [pairNorm]
  | succ e ih =>
    change pairNorm D (pairMul D (power D base e) base) = _
    rw [pairNorm_mul, ih, Int.pow_succ]

end MovingOffset.ClockLift
