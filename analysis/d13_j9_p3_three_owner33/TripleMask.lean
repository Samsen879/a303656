import OrderedTrace
import SingletonMask

namespace TripleMask

def clear (c a b u : Int) : Int :=
  c*(u*u)-(a-b*(u*u))*(a-b*(u*u))

/-- Multiply a square at a reciprocal trace by the square of the product. -/
theorem clear_square {m u t x c a b : Int}
    (hx : (x*x)%m = (c-t*t)%m) (ht : m ∣ u*t-(a-b*(u*u))) :
    ((u*x)*(u*x))%m = (clear c a b u)%m := by
  have ht' := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp ht)
  calc
    ((u*x)*(u*x))%m = ((u*u)*(x*x))%m := by congr 1 <;> ac_rfl
    _ = ((u*u)*(c-t*t))%m := by
      rw [Int.mul_emod (u*u) (x*x),Int.mul_emod (u*u) (c-t*t),hx]
    _ = (c*(u*u)-(u*t)*(u*t))%m := by congr 1 <;> grind
    _ = (clear c a b u)%m := by
      unfold clear
      rw [Int.sub_emod (c*(u*u)), Int.mul_emod (u*t) (u*t), ht',
        ← Int.mul_emod, ← Int.sub_emod]

private theorem residue17 (x : Int) : ∃ r : Fin 17, (r.val : Int) = x % 17 := by
  have hn := Int.emod_nonneg x (by decide : (17 : Int) ≠ 0)
  have hl := Int.emod_lt_of_pos x (by decide : (0 : Int) < 17)
  exact ⟨⟨(x%17).toNat, by omega⟩, Int.toNat_of_nonneg hn⟩

private theorem square_dvd17 {x : Int} (hx : 17 ∣ x*x) : 17 ∣ x := by
  obtain ⟨r,hr⟩ := residue17 x
  have all_r : ∀ r : Fin 17, ((r.val : Int)*r.val)%17 = 0 → r.val = 0 := by decide
  have r_zero : ((r.val : Int)*r.val)%17 = 0 := by
    rw [hr, ← Int.mul_emod]
    exact Int.dvd_iff_emod_eq_zero.mp hx
  apply Int.dvd_iff_emod_eq_zero.mpr
  rw [← hr, all_r r r_zero]
  decide

/-- A marked upper square at depth three gives a normalized square at
    the first digit after removing the common square 17². -/
theorem marked_upper_clear17 {u t x c a b i : Int}
    (hi : 17 ∣ i*u-1) (ht : 289 ∣ u*t-17*(a-b*(u*u)))
    (hc : 4913 ∣ c-289) (hx : x*x = c-t*t) :
    ∃ y : Int, (y*y)%17 = (clear 1 a b u)%17 := by
  obtain ⟨d,hd⟩ := ht
  obtain ⟨k,hk⟩ := hc
  have hut : 17 ∣ u*t := ⟨17*d+(a-b*(u*u)), by grind⟩
  obtain ⟨t0,ht0⟩ := SingletonMask.cancel_unit hi hut
  have hx17 : 17 ∣ x*x := ⟨17*(1+17*k-t0*t0), by
    rw [hx,ht0]
    grind⟩
  obtain ⟨x0,hx0⟩ := square_dvd17 hx17
  have hnorm : 17 ∣ u*t0-(a-b*(u*u)) := by
    refine ⟨d, ?_⟩
    apply Int.eq_of_mul_eq_mul_left (by decide : (17 : Int) ≠ 0)
    rw [ht0] at hd
    grind
  have hratio : x0*x0-(1-t0*t0) = 17*k := by
    apply Int.eq_of_mul_eq_mul_left (by decide : (289 : Int) ≠ 0)
    rw [hx0,ht0] at hx
    grind
  have hs : (x0*x0)%17 = (1-t0*t0)%17 :=
    Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
      (Int.dvd_iff_emod_eq_zero.mp ⟨k,hratio⟩)
  exact ⟨u*x0, clear_square hs hnorm⟩

def reciprocalMask : List Int := [1,3,5,8,9,12,14,16]
def markedMask : List Int := [1,2,4,6,8,9,11,13,15,16]

private theorem clear_congr {c a b u v : Int} (h : u%17 = v%17) :
    (clear c a b u)%17 = (clear c a b v)%17 := by
  have hsq : (u*u)%17 = (v*v)%17 := by
    rw [Int.mul_emod u u, Int.mul_emod v v, h]
  have hlin : (a-b*(u*u))%17 = (a-b*(v*v))%17 := by
    rw [Int.sub_emod a (b*(u*u)), Int.sub_emod a (b*(v*v)),
      Int.mul_emod b (u*u), Int.mul_emod b (v*v), hsq]
  unfold clear
  rw [Int.sub_emod (c*(u*u)), Int.sub_emod (c*(v*v)),
    Int.mul_emod c (u*u), Int.mul_emod c (v*v), hsq,
    Int.mul_emod (a-b*(u*u)), Int.mul_emod (a-b*(v*v)), hlin]

private theorem finite_mask {c a b : Int} {mask : List Int}
    (hf : ∀ r s : Fin 17, r.val ≠ 0 →
      ((s.val : Int)*s.val)%17 = (clear c a b r.val)%17 →
      (r.val : Int) ∈ mask)
    {u y : Int} (hu : u%17 ≠ 0)
    (hy : (y*y)%17 = (clear c a b u)%17) : u%17 ∈ mask := by
  obtain ⟨r,hr⟩ := residue17 u
  obtain ⟨s,hs⟩ := residue17 y
  have hr0 : r.val ≠ 0 := by
    intro h
    rw [h] at hr
    exact hu hr.symm
  have hru : (r.val : Int)%17 = u%17 := by rw [hr,Int.emod_emod]
  have htest : ((s.val : Int)*s.val)%17 = (clear c a b r.val)%17 := by
    rw [hs, ← Int.mul_emod, hy, clear_congr hru]
  rw [← hr]
  exact hf r s hr0 htest

/-- Exact original quotient, reciprocal coefficient 9, and lower square. -/
theorem reciprocal_from_exact {u E0 N0 N e k g h i c x : Int}
    (he : e = 289*(E0*u)) (hN : N = 289*N0) (hq : N = e*k)
    (hi : 17 ∣ i*E0-1) (ha : 17 ∣ 9-i*(g*N0))
    (hc : c%17 = 9) (hu : u%17 ≠ 0)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) : u%17 ∈ reciprocalMask := by
  have hb : (17 : Int) ∣ 0-h*(289*E0) := ⟨-17*h*E0, by grind⟩
  have ht := OrderedTrace.trace_from_quotient (by decide : (289 : Int) ≠ 0) he hN hq hi ha hb
  have ht' : 17 ∣ u*(g*k-h*e)-(9-0*(u*u)) := by simpa using ht
  have hs := clear_square (congrArg (· % 17) hx) ht'
  apply finite_mask (c := 9) (a := 9) (b := 0) (y := u*x) (by decide) hu
  have hc' : c%17 = (9 : Int)%17 := by simpa using hc
  unfold clear at hs ⊢
  rw [hs, Int.sub_emod (c*(u*u)), Int.sub_emod (9*(u*u)),
    Int.mul_emod c (u*u), Int.mul_emod 9 (u*u), hc']

/-- Exact original quotient, divided coefficients 9 and 13, and upper square. -/
theorem marked_from_exact {u E0 N0 N e k g h i j c x : Int}
    (he : e = 17*(E0*u)) (hN : N = 17*N0) (hq : N = e*k)
    (hi : 289 ∣ i*E0-1) (ha : 289 ∣ 153-i*(g*N0)) (hb : 289 ∣ 221-h*(17*E0))
    (hj : 17 ∣ j*u-1) (hc : 4913 ∣ c-289) (hu : u%17 ≠ 0)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) : u%17 ∈ markedMask := by
  have ht := OrderedTrace.trace_from_quotient (by decide : (17 : Int) ≠ 0) he hN hq hi ha hb
  have ht' : 289 ∣ u*(g*k-h*e)-17*(9-13*(u*u)) := by
    rw [show 17*(9-13*(u*u)) = (153 : Int)-221*u*u by grind]
    exact ht
  obtain ⟨y,hy⟩ := marked_upper_clear17 hj ht' hc hx
  exact finite_mask (by decide) hu hy

/-- Three repeated occurrences are retained in the endpoint barrier. -/
theorem triple_barrier {m p q z U : Nat} (floor : Nat → Nat) (allowed : Nat → Prop)
    (hm : 0 < m) (hp0 : p%m ≠ 0) (hq0 : q%m ≠ 0) (hz0 : z%m ≠ 0)
    (hp : floor (p%m) ≤ p) (hq : floor (q%m) ≤ q) (hz : floor (z%m) ≤ z)
    (ha : allowed ((p*q*z)%m)) (hU : p*q*z ≤ U)
    (hbar : ∀ r s t, r < m → s < m → t < m → r ≠ 0 → s ≠ 0 → t ≠ 0 →
      allowed ((r*s*t)%m) → U < floor r*floor s*floor t) : False := by
  have e : (p*q*z)%m = ((p%m)*(q%m)*(z%m))%m := by
    calc
      (p*q*z)%m = (((p*q)%m)*(z%m))%m := Nat.mul_mod (p*q) z m
      _ = ((((p%m)*(q%m))%m)*(z%m))%m := by rw [Nat.mul_mod p q m]
      _ = ((p%m)*(q%m)*(z%m))%m := by
        symm
        rw [Nat.mul_mod ((p%m)*(q%m)) (z%m) m,Nat.mod_mod]
  have hrem := hbar (p%m) (q%m) (z%m)
    (Nat.mod_lt _ hm) (Nat.mod_lt _ hm) (Nat.mod_lt _ hm) hp0 hq0 hz0 (e ▸ ha)
  exact Nat.not_lt_of_ge (Nat.le_trans (Nat.mul_le_mul (Nat.mul_le_mul hp hq) hz) hU) hrem

/-- Repetitions in the spared set are included in both mask checks. -/
theorem spared_products {r s t : Int} (hr : r = 3 ∨ r = 14)
    (hs : s = 3 ∨ s = 14) (ht : t = 3 ∨ t = 14) :
    (r*s*t)%17 ∉ reciprocalMask ∧ (r*s*t)%17 ∉ markedMask := by
  rcases hr with hr|hr <;> rcases hs with hs|hs <;> rcases ht with ht|ht <;>
    rw [hr,hs,ht] <;> decide

example : (7 : Int) ∉ reciprocalMask ∧ (7 : Int) ∉ markedMask := by decide
example : (2890 : Int)%289 = 0 ∧ (2890 : Int)%4913 = 2890 := by decide

end TripleMask

#print axioms TripleMask.clear_square
#print axioms TripleMask.marked_upper_clear17
#print axioms TripleMask.reciprocal_from_exact
#print axioms TripleMask.marked_from_exact
#print axioms TripleMask.triple_barrier
#print axioms TripleMask.spared_products
