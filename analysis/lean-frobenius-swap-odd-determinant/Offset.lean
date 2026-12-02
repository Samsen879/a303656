import Swap
import Physical

namespace FrobSwap

def scaleTop (g : R4) (m : M4) : M4 := ⟨g*m.a,g*m.b,m.c,m.d⟩

private theorem odd_scale : ∀ g x : R4, parity g=1 →
    parity (g*x)=parity x ∧ square8 (g*x)=square8 x := by decide +kernel

theorem scaleTop_frob8 (g : R4) (m : M4) (hg : parity g=1) :
    frob8 (scaleTop g m)=frob8 m := by
  simp only [frob8,scaleTop,(odd_scale g _ hg).2]

theorem scaleTop_good (g : R4) (m : M4) (t : Pattern) (hg : parity g=1) :
    Good t (scaleTop g m) ↔ Good t m := by
  cases t <;> simp only [Good,scaleTop,(odd_scale g _ hg).1]

def residueInt4 (x : Int) : R4 := ⟨(x%4).toNat,by omega⟩

def intMatrix4 (m : Mod3Twist.Matrix) : M4 :=
  ⟨residueInt4 m.a,residueInt4 m.b,residueInt4 m.c,residueInt4 m.d⟩

private theorem square_translate (r z : Int) :
    (r+4*z)*(r+4*z)=r*r+8*(r*z+2*z*z) := by grind

theorem square8_int (x : Int) : (square8 (residueInt4 x) : Int)=x*x%8 := by
  have cast : ((x%4).toNat : Int)=x%4 := by omega
  simp only [square8,residueInt4,Int.natCast_emod,Int.natCast_mul,Int.cast_ofNat_Int,cast]
  calc
    ((x%4)*(x%4))%8 = ((x%4+4*(x/4))*(x%4+4*(x/4)))%8 := by
      rw [square_translate]
      omega
    _ = x*x%8 := by rw [Int.emod_add_mul_ediv]

theorem frob8_int (m : Mod3Twist.Matrix) : (frob8 (intMatrix4 m) : Int)=m.frob%8 := by
  simp only [frob8,intMatrix4,Mod3Twist.Matrix.frob,Int.natCast_emod,Int.natCast_add,
    Int.cast_ofNat_Int,square8_int]
  omega

def offset4 (H : Int) (m : M4) : Int := ((frob8 m : Int)/2-H)%4

theorem read_offset {H : Int} (odd : H%2=1) (s : Int) (p : Mod3Twist.Gap H) :
    offset4 H (intMatrix4 (Mod3Twist.forward odd p).val)=
      (Mod3Twist.point s p-Mod3Twist.lowerShift s H)%4 := by
  unfold offset4
  rw [frob8_int]
  have exactFrob := Mod3Twist.frob_excess odd s p
  omega

theorem flip_offsets (t : Pattern) (m : M4) (good : Good t m) (H : Int) (odd : H%2=1) :
    (offset4 H m=0 ∨ offset4 H m=2) ∧
      offset4 H (flip t m)=(offset4 H m+2)%4 := by
  unfold offset4
  rw [flip_frob8 t m good]
  rcases frob_supported t m good with h | h <;> rw [h] <;> omega

end FrobSwap
