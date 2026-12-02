import Norm11Descent
import Upgrade31

namespace MovingOffset

theorem Oriented31.d_pos {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    0 < h91D a b := by
  rw [h.d_power]
  exact Int.pow_pos (by decide)

/-- The literal oriented upgrade of #2605, with primitivity, d=31^(2j),
and a=8b modulo 31 carried by Oriented31. -/
theorem Oriented31.integerOffset_iff_twoSquares {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    (∃ w y : Int, h91IntegerValue a b w=y^2) ↔ TwoSquares (h91V (h91D a b) b) := by
  constructor
  · exact integerOffset_implies_twoSquares a b h.d_ne
  · intro hs
    obtain ⟨w,y,hy⟩ := (h91_iff_twoSquares a b h.d_ne).mpr hs
    obtain ⟨x,z,hz⟩ := Norm11.integralOfRational (h91_forward a b hy)
    exact h.upgradeFromIntegralNorm (x,z) hz

theorem Oriented31.rationalOffset_iff_integerOffset {a b : Int} {j : Nat}
    (h : Oriented31 a b j) :
    (∃ w y : Rat, Ordinate (h91 a b) w y) ↔ (∃ w y : Int, h91IntegerValue a b w=y^2) :=
  (h91_iff_twoSquares a b h.d_ne).trans h.integerOffset_iff_twoSquares.symm

theorem Oriented31.integerOrdinate_iff_twoSquares {a b : Int} {j : Nat}
    (h : Oriented31 a b j) :
    (∃ w y : Int, Ordinate (h91 a b) (w : Rat) (y : Rat)) ↔
      TwoSquares (h91V (h91D a b) b) := by
  refine Iff.trans ?_ h.integerOffset_iff_twoSquares
  constructor
  · rintro ⟨w,y,hy⟩
    have hEq : ((h91IntegerValue a b w : Int) : Rat) = ((y : Int) : Rat)^2 := by
      rw [h91IntegerValue_cast]
      exact hy.symm
    exact ⟨w,y,by exact_mod_cast hEq⟩
  · rintro ⟨w,y,hy⟩
    have hEq : ((h91IntegerValue a b w : Int) : Rat) = ((y : Int) : Rat)^2 := by exact_mod_cast hy
    rw [h91IntegerValue_cast] at hEq
    exact ⟨w,y,hEq.symm⟩

end MovingOffset
