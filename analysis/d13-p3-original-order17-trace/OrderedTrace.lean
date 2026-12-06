import Std

namespace OrderedTrace

/-- A known product class and derivative cancellation force a normalized trace
    to be constant modulo R*D². The unit hypothesis is written as a witness. -/
theorem constant_trace {R D u v a b t s : Int}
    (hu : D ∣ u-v) (hb : R ∣ b) (hc : R*D ∣ a+b*v*v)
    (ht : R*D*D ∣ u*t-(a-b*u*u))
    (hs : R*D*D ∣ v*s-(a-b*v*v))
    (hunit : ∃ w : Int, R*D*D ∣ w*(u*v)-1) :
    R*D*D ∣ t-s := by
  obtain ⟨d, hd⟩ := hu
  obtain ⟨b0, hb0⟩ := hb
  obtain ⟨c, hc0⟩ := hc
  have hfac : a+b*u*v = R*D*(c+b0*d*v) := by
    calc
      a+b*u*v = (a+b*v*v)+b*(u-v)*v := by grind
      _ = R*D*(c+b0*d*v) := by rw [hc0, hb0, hd]; grind
  have hcorr : R*D*D ∣ (u-v)*(a+b*u*v) := by
    refine ⟨d*(c+b0*d*v), ?_⟩
    rw [hd, hfac]
    ac_rfl
  have hid : u*v*(t-s)+(u-v)*(a+b*u*v) =
      v*(u*t-(a-b*u*u))-u*(v*s-(a-b*v*v)) := by grind
  have hsum : R*D*D ∣ u*v*(t-s)+(u-v)*(a+b*u*v) := by
    rw [hid]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_right ht) (Int.dvd_mul_of_dvd_right hs)
  obtain ⟨w, hw⟩ := hunit
  have hprod : R*D*D ∣ u*v*(t-s) := by
    have h := Int.dvd_sub hsum hcorr
    rwa [Int.add_sub_cancel] at h
  have hfinish : w*(u*v*(t-s))-(w*(u*v)-1)*(t-s) = t-s := by grind
  rw [← hfinish]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hprod) (Int.dvd_mul_of_dvd_left hw)

/-- Derive the cleared normalized trace from the literal integer quotient. -/
theorem trace_from_quotient {m c E0 N0 N e k g h u i a b : Int}
    (hc : c ≠ 0) (he : e = c*(E0*u)) (hN : N = c*N0) (hq : N = e*k)
    (hi : m ∣ i*E0-1) (ha : m ∣ a-i*(g*N0)) (hb : m ∣ b-h*(c*E0)) :
    m ∣ u*(g*k-h*e)-(a-b*u*u) := by
  have hk : E0*(u*k) = N0 := by
    apply Int.eq_of_mul_eq_mul_left hc
    calc
      c*(E0*(u*k)) = e*k := by rw [he]; ac_rfl
      _ = N := hq.symm
      _ = c*N0 := hN
  have hlink : i*(g*N0) = i*E0*(u*g*k) := by rw [← hk]; ac_rfl
  have hid : u*(g*k-h*e)-(a-b*u*u) =
      ((b-h*(c*E0))*u*u-(i*E0-1)*(u*g*k))-(a-i*(g*N0)) := by
    rw [he,hlink]
    grind
  rw [hid]
  exact Int.dvd_sub (Int.dvd_sub
    (Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left hb))
    (Int.dvd_mul_of_dvd_left hi)) ha

private theorem unit_at_one17 {u : Int} (hu : 17 ∣ u-1) :
    ∃ w : Int, 4913 ∣ w*u-1 := by
  obtain ⟨d,hd⟩ := hu
  refine ⟨1-(u-1)+(u-1)*(u-1), ⟨d*d*d, ?_⟩⟩
  calc
    (1-(u-1)+(u-1)*(u-1))*u-1 = (u-1)*(u-1)*(u-1) := by grind
    _ = 4913*(d*d*d) := by rw [hd]; grind

/-- The genuine native coefficients give the constant class 4131 at u ≡ 1. -/
theorem native_trace {u t : Int} (hu : 17 ∣ u-1)
    (ht : 4913 ∣ u*t-(476-1258*u*u))
    (hunit : ∃ w : Int, 4913 ∣ w*u-1) : 4913 ∣ t-4131 := by
  exact constant_trace (R := 17) (D := 17) (u := u) (v := 1)
    (a := 476) (b := 1258) (t := t) (s := 4131)
    hu (by decide) (by decide) ht (by decide) (by simpa using hunit)

private theorem residue17 (x : Int) : ∃ r : Fin 17, (r.val : Int) = x % 17 := by
  have hn := Int.emod_nonneg x (by decide : (17 : Int) ≠ 0)
  have hl := Int.emod_lt_of_pos x (by decide : (0 : Int) < 17)
  refine ⟨⟨(x%17).toNat, by omega⟩, ?_⟩
  exact Int.toNat_of_nonneg hn

theorem upper_nonsquare (x : Int) : (x*x)%4913 ≠ 2890 := by
  intro h
  have h17 : x*x%17 = 0 := by
    rw [← Int.emod_emod_of_dvd (x*x) (by decide : (17 : Int) ∣ 4913), h]
    decide
  obtain ⟨r,hr⟩ := residue17 x
  have small_zero : ∀ i : Fin 17,
      ((i.val : Int)*i.val)%17 = 0 → i.val = 0 := by decide
  have hr2 : ((r.val : Int)*r.val)%17 = 0 := by
    rw [hr, ← Int.mul_emod, h17]
  have hx : x%17 = 0 := by
    rw [← hr, small_zero r hr2]
    decide
  obtain ⟨y,hy⟩ := Int.dvd_iff_emod_eq_zero.mpr hx
  have hbig : 4913 ∣ x*x-2890 := by
    apply Int.dvd_iff_emod_eq_zero.mpr
    apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mp
    rw [h]
    decide
  obtain ⟨w,hw⟩ := hbig
  have hy2 : y*y-10 = 17*w := by
    apply Int.eq_of_mul_eq_mul_left (by decide : (289 : Int) ≠ 0)
    rw [hy] at hw
    grind
  have hm : (y*y)%17 = 10 := by
    have hh : (y*y)%17 = (10 : Int)%17 := by
      apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
      exact Int.dvd_iff_emod_eq_zero.mp ⟨w,hy2⟩
    simpa using hh
  obtain ⟨z,hz⟩ := residue17 y
  have small_ten : ∀ i : Fin 17, ((i.val : Int)*i.val)%17 ≠ 10 := by decide
  apply small_ten z
  rw [hz, ← Int.mul_emod, hm]

/-- The upper equation is incompatible with this original product residue. -/
theorem native_upper_reject {u t x : Int} (hu : 17 ∣ u-1)
    (ht : 4913 ∣ u*t-(476-1258*u*u))
    (hunit : ∃ w : Int, 4913 ∣ w*u-1)
    (hx : (x*x)%4913 = (638+4564-t*t)%4913) : False := by
  have hmod : t%4913 = (4131 : Int)%4913 :=
    Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
      (Int.dvd_iff_emod_eq_zero.mp (native_trace hu ht hunit))
  apply upper_nonsquare x
  rw [hx, Int.sub_emod, Int.mul_emod t t, hmod]
  decide

/-- Specialize the quotient bridge to the native coefficient residues. -/
theorem native_reject_from_exact {u E0 N0 N e k g h i c x : Int}
    (hu : 17 ∣ u-1) (he : e = 17*(E0*u)) (hN : N = 17*N0) (hq : N = e*k)
    (hi : 4913 ∣ i*E0-1) (ha : 4913 ∣ 476-i*(g*N0))
    (hb : 4913 ∣ 1258-h*(17*E0)) (hc : 4913 ∣ c-(638+4564))
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) : False := by
  apply native_upper_reject hu
    (trace_from_quotient (by decide : (17 : Int) ≠ 0) he hN hq hi ha hb)
    (unit_at_one17 hu) (x := x)
  have hc' : c%4913 = (638+4564 : Int)%4913 :=
    Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp hc)
  rw [hx, Int.sub_emod c, Int.sub_emod (638+4564), hc']

example : (638 + 4564 - (4131 : Int)^2) % 4913 = 2890 := by decide
example : (734 : Int)^2 % 4913 = 3239 := by decide
example : (133 : Int)^2 % 4913 = 2950 := by decide
example : (51 : Int)^2 % 4913 = 2601 := by decide
example : ¬ (17*17 : Int) ∣ 17+17 := by decide
example : (18*(4335 : Int)-(17-17*18*18)) % 4913 = 0 := by decide
example : (4335 : Int) % 4913 ≠ 0 := by decide

end OrderedTrace

#print axioms OrderedTrace.constant_trace
#print axioms OrderedTrace.trace_from_quotient
#print axioms OrderedTrace.native_trace
#print axioms OrderedTrace.upper_nonsquare
#print axioms OrderedTrace.native_upper_reject
#print axioms OrderedTrace.native_reject_from_exact
