import Std

namespace SquareclassTransfer

/-- The weights are natural and the cancellation takes place over the integers. -/
theorem weightedTransfer {a b m : Nat} {n r s t A B u v x y : Int}
    (hm : 0 < m) (hweight : a + b = m)
    (hA : (a : Int) * A = (m : Int) * x^2)
    (hB : (b : Int) * B = (m : Int) * y^2)
    (hshift : (a : Int) * r + (b : Int) * s = (m : Int) * t)
    (hr : n-r = A*u^2) (hs : n-s = B*v^2) :
    n = t + (x*u)^2 + (y*v)^2 := by
  have hw : (a : Int) + (b : Int) = (m : Int) := by exact_mod_cast hweight
  have hleft : (a : Int)*(n-r)+(b : Int)*(n-s) = (m : Int)*(n-t) := by
    calc
      _ = ((a : Int)+(b : Int))*n-((a : Int)*r+(b : Int)*s) := by
        simp only [Int.add_mul, Int.mul_sub]
        omega
      _ = _ := by rw [hw, hshift, Int.mul_sub]
  have hright : (a : Int)*(n-r)+(b : Int)*(n-s) =
      (m : Int)*((x*u)^2+(y*v)^2) := by
    calc
      _ = ((a : Int)*A)*u^2+((b : Int)*B)*v^2 := by
        simp only [hr, hs, Int.mul_assoc]
      _ = _ := by
        rw [hA, hB]
        simp only [Int.mul_assoc, Int.mul_add, Int.mul_pow]
  have hmI : (m : Int) ≠ 0 := Int.ofNat_ne_zero.mpr (Nat.ne_of_gt hm)
  have hcancel := Int.eq_of_mul_eq_mul_left hmI (hleft.symm.trans hright)
  omega

/-- Addition equalities avoid any truncated subtraction at a menu boundary. -/
theorem weightedTransferNat {a b m n r s t A B u v x y : Nat}
    (hm : 0 < m) (hweight : a + b = m)
    (hA : a*A = m*x^2) (hB : b*B = m*y^2)
    (hshift : a*r+b*s = m*t)
    (hr : n = r+A*u^2) (hs : n = s+B*v^2) :
    n = t+(x*u)^2+(y*v)^2 := by
  have hr' : (n : Int) = (r : Int)+(A : Int)*(u : Int)^2 := by exact_mod_cast hr
  have hs' : (n : Int) = (s : Int)+(B : Int)*(v : Int)^2 := by exact_mod_cast hs
  have ret : (n : Int) = (t : Int)+((x : Int)*(u : Int))^2+((y : Int)*(v : Int))^2 :=
    weightedTransfer (r := (r : Int)) (s := (s : Int)) (A := (A : Int)) (B := (B : Int))
      hm hweight (by exact_mod_cast hA) (by exact_mod_cast hB)
      (by exact_mod_cast hshift) (by omega) (by omega)
  exact_mod_cast ret

def shift (c d : Nat) : Nat := 3^c+5^d

def AtLabel (n c d : Nat) : Prop :=
  ∃ p q : Nat, n = shift c d + p^2 + q^2

def TwoSquares (n : Nat) : Prop :=
  ∃ p q : Nat, n = p^2+q^2

theorem squareSumReduction (m x y : Nat) :
    (x^2+y^2)%m = ((x%m)^2+(y%m)^2)%m := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  rw [Nat.add_mod (x*x) (y*y) m,
      Nat.add_mod ((x%m)*(x%m)) ((y%m)*(y%m)) m]
  simp only [Nat.mul_mod_mod, Nat.mod_mul_mod]

theorem noNormAtResidue {m n : Nat} (hm : 0 < m)
    (h : ∀ a b : Fin m, (a.val^2+b.val^2)%m ≠ n%m) : ¬TwoSquares n := by
  intro hnorm
  obtain ⟨a,b,hab⟩ := hnorm
  have ha : a%m<m := Nat.mod_lt a hm
  have hb : b%m<m := Nat.mod_lt b hm
  apply h ⟨a%m,ha⟩ ⟨b%m,hb⟩
  exact (squareSumReduction m a b).symm.trans (congrArg (· % m) hab.symm)

theorem missesLabel {n c d r : Nat}
    (heq : n = r+shift c d) (h : ¬TwoSquares r) : ¬AtLabel n c d := by
  intro hlabel
  obtain ⟨p,q,hpq⟩ := hlabel
  exact h ⟨p,q,by omega⟩

end SquareclassTransfer
