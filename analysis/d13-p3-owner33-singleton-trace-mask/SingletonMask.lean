import Std

namespace SingletonMask

/-- A unit factor can be cancelled in a divisibility assertion. -/
theorem cancel_unit {m e x i : Int} (hi : m ∣ i*e-1) (hx : m ∣ e*x) :
    m ∣ x := by
  have h : m ∣ i*(e*x)-(i*e-1)*x := Int.dvd_sub (Int.dvd_mul_of_dvd_right hx)
    (Int.dvd_mul_of_dvd_left hi : m ∣ (i*e-1)*x)
  have hid : i*(e*x)-(i*e-1)*x = x := by grind
  rwa [hid] at h

/-- The residue of a product pulls back to its singleton when the
    complementary product is one modulo the same modulus. -/
theorem singleton_residue {m p v : Int} (hv : m ∣ v-1) :
    (p*v)%m = p%m := by
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  apply Int.dvd_iff_emod_eq_zero.mp
  rw [show p*v-p = p*(v-1) by grind]
  exact Int.dvd_mul_of_dvd_right hv

/-- The literal quotient removes the inverse term when m divides g*N.
    The coefficient and companion hypotheses then pull the lower square
    back to a square test on the singleton. -/
theorem lower_from_quotient
    {m N e E p v k g h i b c x : Int}
    (he : e = E*(p*v)) (hq : N = e*k) (hi : m ∣ i*e-1)
    (hg : m ∣ g*N) (hb : m ∣ h*E-b) (hv : m ∣ v-1)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) :
    (x*x)%m = (c-(b*p)*(b*p))%m := by
  have hk : m ∣ g*k := by
    apply cancel_unit hi
    rw [show e*(g*k) = g*N by rw [hq]; ac_rfl]
    exact hg
  have hid : (g*k-h*e) - (-(b*p)) =
      (g*k-(h*E-b)*p)-(h*E*p)*(v-1) := by
    rw [he]
    grind
  have ht : (g*k-h*e)%m = (-(b*p))%m := by
    apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    apply Int.dvd_iff_emod_eq_zero.mp
    rw [hid]
    exact Int.dvd_sub (Int.dvd_sub hk (Int.dvd_mul_of_dvd_left hb))
      (Int.dvd_mul_of_dvd_right hv)
  rw [hx, Int.sub_emod c, Int.mul_emod (g*k-h*e), ht, ← Int.mul_emod]
  rw [show (-(b*p))*(-(b*p)) = (b*p)*(b*p) by grind, ← Int.sub_emod]

/-- The actual companion floors are preserved by multiplication. -/
theorem singleton_height {p a b A B U : Nat} (hA : 0 < A) (hB : 0 < B)
    (ha : A ≤ a) (hb : B ≤ b) (hU : p*(a*b) ≤ U) :
    p ≤ U/(A*B) :=
  (Nat.le_div_iff_mul_le (Nat.mul_pos hA hB)).mpr
    (Nat.le_trans (Nat.mul_le_mul_left p (Nat.mul_le_mul ha hb)) hU)

/-- A projected factor covered by the folded product contradicts a unit gcd. -/
theorem stock_reject {p stock value : Nat} (hp : 1 < p)
    (hs : p ∣ stock) (hv : p ∣ value) (hg : Nat.gcd value stock = 1) : False := by
  have h := Nat.dvd_gcd hv hs
  rw [hg] at h
  have one := Nat.dvd_one.mp h
  omega

/-- The exact product can be represented by its modular fold. -/
theorem stock_reject_mod {p stock value : Nat} (hp : 1 < p)
    (hs : p ∣ stock) (hv : p ∣ value) (hg : Nat.gcd (value%stock) stock = 1) : False := by
  apply stock_reject hp hs hv
  rw [Nat.gcd_comm value stock, Nat.gcd_rec stock value]
  exact hg

def mask1 : List Int := [1,3,5,8,9,12,14,16]
def mask3 : List Int := [1,3,4,6,11,13,14,16]

private theorem residue17 (x : Int) : ∃ r : Fin 17, (r.val : Int) = x % 17 := by
  have hn := Int.emod_nonneg x (by decide : (17 : Int) ≠ 0)
  have hl := Int.emod_lt_of_pos x (by decide : (0 : Int) < 17)
  exact ⟨⟨(x%17).toNat, by omega⟩, Int.toNat_of_nonneg hn⟩

private theorem finite_mask {b : Int} {mask : List Int}
    (hf : ∀ p x : Fin 17, (p.val : Int) ≠ 0 →
      ((x.val : Int)*x.val)%17 = (9-(b*p.val)*(b*p.val))%17 →
      (p.val : Int) ∈ mask)
    {p x : Int} (hp : p%17 ≠ 0)
    (hx : (x*x)%17 = (9-(b*p)*(b*p))%17) :
    p%17 ∈ mask := by
  obtain ⟨r,hr⟩ := residue17 p
  obtain ⟨s,hs⟩ := residue17 x
  have hb : (b*(p%17))%17 = (b*p)%17 := by
    rw [Int.mul_emod b (p%17), Int.emod_emod, ← Int.mul_emod]
  rw [← hr]
  apply hf r s
  · simpa [hr] using hp
  · rw [hr, hs, ← Int.mul_emod, Int.sub_emod 9,
        Int.mul_emod (b*(p%17)), hb, ← Int.mul_emod, ← Int.sub_emod]
    exact hx

theorem native_mask1 {p x : Int} (hp : p%17 ≠ 0)
    (hx : (x*x)%17 = (9-p*p)%17) : p%17 ∈ mask1 := by
  exact finite_mask (b := 1) (x := x) (mask := mask1)
    (by decide) hp (by simpa using hx)

theorem native_mask3 {p x : Int} (hp : p%17 ≠ 0)
    (hx : (x*x)%17 = (9-(3*p)*(3*p))%17) : p%17 ∈ mask3 :=
  finite_mask (by decide) hp hx

/-- Connect the original lower radicand to either native mask. -/
theorem native_from_quotient
    {N e E p v k g h i b c x : Int}
    (he : e = E*(p*v)) (hq : N = e*k) (hi : 17 ∣ i*e-1)
    (hg : 17 ∣ g*N) (hb : 17 ∣ h*E-b) (hv : 17 ∣ v-1)
    (hc : c%17 = 9) (hp : p%17 ≠ 0) (hcase : b = 1 ∨ b = 3)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) :
    (b = 1 ∧ p%17 ∈ mask1) ∨ (b = 3 ∧ p%17 ∈ mask3) := by
  have hq' := lower_from_quotient he hq hi hg hb hv hx
  have hmask : (x*x)%17 = (9-(b*p)*(b*p))%17 := by
    rw [hq', Int.sub_emod c, hc]
    exact (Int.sub_emod 9 ((b*p)*(b*p)) 17).symm
  rcases hcase with h1 | h3
  · exact Or.inl ⟨h1, native_mask1 hp (by simpa [h1] using hmask)⟩
  · exact Or.inr ⟨h3, native_mask3 hp (by simpa [h3] using hmask)⟩

example : (5 : Int) ∈ mask1 ∧ (5 : Int) ∉ mask3 := by decide
example : (4 : Int) ∉ mask1 ∧ (4 : Int) ∈ mask3 := by decide
-- Missing companion premise: the product 2*9 is 1 mod 17, yet 2 is rejected.
example : (2*9 : Int)%17 = 1 ∧ (2 : Int) ∉ mask1
    ∧ (5*5 : Int)%17 = (9-(2*9)*(2*9))%17 := by decide

end SingletonMask

#print axioms SingletonMask.singleton_residue
#print axioms SingletonMask.lower_from_quotient
#print axioms SingletonMask.singleton_height
#print axioms SingletonMask.stock_reject_mod
#print axioms SingletonMask.native_mask1
#print axioms SingletonMask.native_mask3
#print axioms SingletonMask.native_from_quotient
