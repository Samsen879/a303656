import Std

namespace EvenNorm

/-- The canonical nonnegative representation of a sum of two squares. -/
structure Pair where
  a : Nat
  b : Nat
  ordered : a ≤ b
  deriving Repr, DecidableEq

theorem Pair.ext {p q : Pair} (ha : p.a = q.a) (hb : p.b = q.b) : p = q := by
  cases p
  cases q
  cases ha
  cases hb
  rfl

def Pair.norm (p : Pair) : Nat := p.a*p.a + p.b*p.b

def Pair.double (p : Pair) : Pair := ⟨p.b-p.a,p.b+p.a,by omega⟩

/-- Integer division gives the intended inverse on the even-norm subdomain. -/
def Pair.half (p : Pair) : Pair := ⟨(p.b-p.a)/2,(p.b+p.a)/2,by omega⟩

theorem Pair.double_norm (p : Pair) : p.double.norm = 2*p.norm := by
  obtain ⟨a,b,ordered⟩ := p
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le ordered
  change ((a+d)-a)*((a+d)-a) + ((a+d)+a)*((a+d)+a) = 2*(a*a + (a+d)*(a+d))
  have diff : a+d-a = d := by omega
  rw [diff]
  simp only [Nat.add_mul,Nat.mul_add,Nat.mul_comm d a]
  omega

private theorem square_mod_two (n : Nat) : n*n % 2 = n % 2 := by
  rw [Nat.mul_mod n n 2]
  have cases : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases cases with h | h <;> simp [h]

theorem Pair.even_norm_iff (p : Pair) : 2 ∣ p.norm ↔ p.a % 2 = p.b % 2 := by
  rw [Nat.dvd_iff_mod_eq_zero,Pair.norm,Nat.add_mod,square_mod_two,square_mod_two]
  omega

theorem Pair.even_numerators (p : Pair) (even : 2 ∣ p.norm) :
    2 ∣ p.b-p.a ∧ 2 ∣ p.b+p.a := by
  have ordered := p.ordered
  have parity := p.even_norm_iff.mp even
  simp only [Nat.dvd_iff_mod_eq_zero]
  omega

theorem Pair.half_double (p : Pair) : p.double.half = p := by
  have ordered := p.ordered
  apply Pair.ext <;> simp only [Pair.half,Pair.double] <;> omega

theorem Pair.double_half (p : Pair) (even : 2 ∣ p.norm) : p.half.double = p := by
  have ordered := p.ordered
  have parity := p.even_norm_iff.mp even
  apply Pair.ext <;> simp only [Pair.half,Pair.double] <;> omega

theorem Pair.twice_half_norm (p : Pair) (even : 2 ∣ p.norm) : 2*p.half.norm = p.norm := by
  have h := p.half.double_norm
  rw [p.double_half even] at h
  exact h.symm

theorem Pair.half_norm (p : Pair) (even : 2 ∣ p.norm) : p.half.norm = p.norm/2 := by
  have h := p.twice_half_norm even
  omega

def zeroPair : Pair := ⟨0,0,by decide⟩

theorem Pair.norm_zero_iff (p : Pair) : p.norm = 0 ↔ p = zeroPair := by
  constructor
  · intro h
    have ⟨hA,hB⟩ := Nat.add_eq_zero_iff.mp h
    exact Pair.ext ((Nat.mul_eq_zero.mp hA).elim id id) ((Nat.mul_eq_zero.mp hB).elim id id)
  · rintro rfl
    rfl

theorem Pair.double_zero_iff (p : Pair) : p.double.norm = 0 ↔ p.norm = 0 := by
  rw [p.double_norm]
  omega

theorem zero_fixed : zeroPair.double = zeroPair ∧ zeroPair.half = zeroPair := ⟨rfl,rfl⟩

abbrev Fiber (k : Nat) := {p : Pair // p.norm = k}

def up {k : Nat} (x : Fiber k) : Fiber (2*k) :=
  ⟨x.val.double,x.val.double_norm.trans (congrArg (2*·) x.property)⟩

def down {k : Nat} (y : Fiber (2*k)) : Fiber k := by
  have even : 2 ∣ y.val.norm := ⟨k,y.property⟩
  refine ⟨y.val.half,?_⟩
  rw [Pair.half_norm _ even,y.property]
  omega

theorem down_up {k : Nat} (x : Fiber k) : down (up x) = x :=
  Subtype.ext (x.val.half_double)

theorem up_down {k : Nat} (y : Fiber (2*k)) : up (down y) = y :=
  Subtype.ext (y.val.double_half ⟨k,y.property⟩)

end EvenNorm
