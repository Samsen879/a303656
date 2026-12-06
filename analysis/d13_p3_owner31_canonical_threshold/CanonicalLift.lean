import Std

namespace CanonicalLift

/-- Two compatible congruences describe one class modulo the lcm.
    The difference is an integer, so either ordering of the lifts works. -/
theorem crt_class {m d x r : Int} :
    (x%m = r%m ∧ x%d = r%d) ↔ x%(↑(m.lcm d) : Int) = r%(↑(m.lcm d) : Int) := by
  constructor
  · rintro ⟨hm,hd⟩
    have dm := Int.dvd_iff_emod_eq_zero.mpr (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hm)
    have dd := Int.dvd_iff_emod_eq_zero.mpr (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hd)
    have dn := Int.lcm_dvd (Int.dvd_natAbs.mpr dm) (Int.dvd_natAbs.mpr dd)
    have dl := Int.dvd_natAbs.mp (Int.ofNat_dvd.mpr dn)
    exact Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp dl)
  · intro h
    have dl := Int.dvd_iff_emod_eq_zero.mpr (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h)
    exact ⟨Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
              (Int.dvd_iff_emod_eq_zero.mp (Int.dvd_trans (Int.dvd_lcm_left m d) dl)),
            Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
              (Int.dvd_iff_emod_eq_zero.mp (Int.dvd_trans (Int.dvd_lcm_right m d) dl))⟩

/-- A strict physical-cap test, sharper than assuming a second positive lift
    can occur. Below one full period only the canonical representative fits. -/
theorem canonical_threshold {U y D : Nat} (hy : 0 < y) (hD : 0 < D) :
    U/y < D ↔ U/D < y := by
  rw [Nat.div_lt_iff_lt_mul hy,Nat.div_lt_iff_lt_mul hD,Nat.mul_comm D y]

/-- The exact admission threshold for a fixed prefix and compatible CRT
    residue, when the original upper box lies below a full period. -/
theorem cap_entry {y D U V L P r : Nat}
    (hy : 0 < y) (hcanonical : U < y*D) (hcap : V ≤ U) (hr : r < D) :
    (∃ b : Nat, P ≤ b ∧ L ≤ y*b ∧ y*b ≤ V ∧ b%D = r) ↔
      P ≤ r ∧ L ≤ y*r ∧ y*r ≤ V := by
  constructor
  · rintro ⟨b,hP,hL,hV,hb⟩
    have hprod : y*b < y*D := Nat.lt_of_le_of_lt (Nat.le_trans hV hcap) hcanonical
    have hsmall : b < D := (Nat.mul_lt_mul_left hy).mp hprod
    rw [Nat.mod_eq_of_lt hsmall] at hb
    exact ⟨hb ▸ hP,hb ▸ hL,hb ▸ hV⟩
  · rintro ⟨hP,hL,hV⟩
    exact ⟨r,hP,hL,hV,Nat.mod_eq_of_lt hr⟩

/-- Keep both physical cuts explicitly. Here w is E times the fixed
    prefix, and the quotient cut is cross-multiplied against literal N. -/
theorem cap_entry_both_heights {w D N eL eU kL kU P r : Nat}
    (hw : 0 < w) (hcanonical : eU < w*D) (hr : r < D) :
    (∃ b : Nat, P ≤ b ∧ eL ≤ w*b ∧ w*b ≤ eU ∧
      kL*(w*b) ≤ N ∧ N ≤ kU*(w*b) ∧ b%D = r) ↔
      P ≤ r ∧ eL ≤ w*r ∧ w*r ≤ eU ∧ kL*(w*r) ≤ N ∧ N ≤ kU*(w*r) := by
  constructor
  · rintro ⟨b,hP,hL,hU,hkL,hkU,hb⟩
    have hsmall : b < D := (Nat.mul_lt_mul_left hw).mp (Nat.lt_of_le_of_lt hU hcanonical)
    rw [Nat.mod_eq_of_lt hsmall] at hb
    exact ⟨hb ▸ hP,hb ▸ hL,hb ▸ hU,hb ▸ hkL,hb ▸ hkU⟩
  · rintro ⟨hP,hL,hU,hkL,hkU⟩
    exact ⟨r,hP,hL,hU,hkL,hkU,Nat.mod_eq_of_lt hr⟩

/-- Any valid owner-31 lift in this actual row is below the CRT period,
    even before imposing the lower physical cut. -/
theorem native_prefix_threshold {y : Nat} (hy : 115587405389943142307137 ≤ y) :
    35200344087427676155627978470177721/y < 12013134522912 := by
  apply (canonical_threshold (by omega : 0 < y) (by decide)).mpr
  change 2930154825145091716229 < y
  omega

/-- For the literal chosen prefix, reducing the upper endpoint has an
    exact entry breakpoint. This is a projected, stock-free statement. -/
theorem native_entry {V : Nat} (hV : V ≤ 35200344087427676155627978470177721) :
    (∃ b : Nat, 296728554689 ≤ b ∧
      34459251112766155524949642419976512 ≤ 116288527705560960606721*b ∧
      116288527705560960606721*b ≤ V ∧ b%12013134522912 = 298441545137) ↔
      34705327890154446470815804227065777 ≤ V := by
  have he := cap_entry
    (y := 116288527705560960606721) (D := 12013134522912)
    (L := 34459251112766155524949642419976512) (P := 296728554689)
    (r := 298441545137) (by decide) (by decide) hV (by decide)
  exact he.trans ⟨fun h => h.2.2,fun h => ⟨by decide,by decide,h⟩⟩

end CanonicalLift

#print axioms CanonicalLift.crt_class
#print axioms CanonicalLift.canonical_threshold
#print axioms CanonicalLift.cap_entry
#print axioms CanonicalLift.cap_entry_both_heights
#print axioms CanonicalLift.native_prefix_threshold
#print axioms CanonicalLift.native_entry
