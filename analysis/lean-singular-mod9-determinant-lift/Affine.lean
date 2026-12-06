import Std

namespace SingularLift

/-- Equality of the least residues is a congruence for the needed operations. -/
theorem add_modEq {m a b c d : Int} (h : a%m=b%m) (k : c%m=d%m) :
    (a+c)%m=(b+d)%m := by
  rw [Int.add_emod a c m,Int.add_emod b d m,h,k]

theorem sub_modEq {m a b c d : Int} (h : a%m=b%m) (k : c%m=d%m) :
    (a-c)%m=(b-d)%m := by
  rw [Int.sub_emod a c m,Int.sub_emod b d m,h,k]

theorem mul_modEq {m a b c d : Int} (h : a%m=b%m) (k : c%m=d%m) :
    (a*c)%m=(b*d)%m := by
  rw [Int.mul_emod a c m,Int.mul_emod b d m,h,k]

def affineSolution (m c kInv target : Int) : Int := (kInv*(target-c))%m

/-- With a modular inverse for k, a single affine equation fixes x modulo m. -/
theorem affine_iff (m c k kInv target x : Int) (unit : (k*kInv)%m=1%m) :
    (c+k*x)%m=target%m ↔ x%m=affineSolution m c kInv target := by
  constructor
  · intro h
    have shifted := sub_modEq h (rfl : c%m=c%m)
    have cancel : c+k*x-c=k*x := by omega
    rw [cancel] at shifted
    have h₂ := mul_modEq (rfl : kInv%m=kInv%m) shifted
    rw [← Int.mul_assoc kInv k x,Int.mul_comm kInv k] at h₂
    have h₃ := mul_modEq unit (rfl : x%m=x%m)
    rw [Int.one_mul] at h₃
    exact h₃.symm.trans h₂
  · intro h
    have hx : x%m=(kInv*(target-c))%m := h
    have h₂ := mul_modEq (rfl : k%m=k%m) hx
    rw [← Int.mul_assoc k kInv (target-c)] at h₂
    have h₃ := mul_modEq unit (rfl : (target-c)%m=(target-c)%m)
    rw [Int.one_mul] at h₃
    have back := add_modEq (rfl : c%m=c%m) (h₂.trans h₃)
    have cancel : c+(target-c)=target := by omega
    simpa only [cancel] using back

theorem affineSolution_bounds (m c kInv target : Int) (positive : 0<m) :
    0≤affineSolution m c kInv target ∧ affineSolution m c kInv target<m :=
  ⟨Int.emod_nonneg _ (by omega),Int.emod_lt_of_pos _ positive⟩

theorem affine_unique (m c k kInv target x : Int) (unit : (k*kInv)%m=1%m)
    (bounds : 0≤x ∧ x<m) :
    (c+k*x)%m=target%m ↔ x=affineSolution m c kInv target := by
  rw [affine_iff m c k kInv target x unit, Int.emod_eq_of_lt bounds.1 bounds.2]

theorem mod3_self_inverse (x : Int) (unit : x%3≠0) : (x*x)%3=1%3 := by
  have hx : x%3=1 ∨ x%3=2 := by omega
  rw [Int.mul_emod x x 3]
  rcases hx with hx | hx <;> rw [hx] <;> decide

end SingularLift
