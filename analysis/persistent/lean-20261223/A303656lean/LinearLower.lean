module

public import A303656lean.QuadKernel

/-! Lower bound on a nonempty linear fibre when twice the content still
divides the modulus. A quotient coordinate counts its range exactly. -/

@[expose] public noncomputable section

namespace AC.Quad

open Function Finset Local Grid Limit
open scoped Classical

variable {q : ℕ+}

theorem divides_form (a : Plane q) (hq : 2 * content a ∣ q.val) (x : Plane q) :
    2 * content a ∣ (form a x).val := by
  let n := a.1.val * x.1.val + a.2.val * x.2.val
  have hn : content a ∣ n := dvd_add (dvd_mul_of_dvd_left (content_first a) _)
    (dvd_mul_of_dvd_left (content_second a) _)
  have he : form a x = (↑(2*n:ℕ) : ZMod q.val) := by
    simp [form,n]
  rw [he,ZMod.val_natCast,Nat.dvd_mod_iff hq]
  exact Nat.mul_dvd_mul_left _ hn

theorem multiple_card (A : AddSubgroup (ZMod q.val)) [Fintype A]
    {k : ℕ} (hk : 0 < k) (hq : k ∣ q.val) (ha : ∀ y : A, k ∣ y.val.val) :
    Fintype.card A * k ≤ q.val := by
  let f (y : A) : Fin (q.val/k) := ⟨y.val.val / k,by
    rw [Nat.div_lt_iff_lt_mul hk,Nat.div_mul_cancel hq]
    exact y.val.val_lt⟩
  have hf : Injective f := by
    intro u v huv
    have he : u.val.val / k = v.val.val / k := congrArg Fin.val huv
    have h := congrArg (· * k) he
    rw [Nat.div_mul_cancel (ha u),Nat.div_mul_cancel (ha v)] at h
    apply Subtype.ext
    simpa only [ZMod.natCast_zmod_val] using congrArg (fun n : ℕ => (n:ZMod q.val)) h
  have hh := Fintype.card_le_of_injective f hf
  rw [Fintype.card_fin] at hh
  exact (Nat.mul_le_mul_right k hh).trans_eq (Nat.div_mul_cancel hq)

theorem linear_lower (a : Plane q) (hq : 2 * content a ∣ q.val)
    {b : ZMod q.val} (hb : 2 * content a ∣ b.val) :
    2 * (content a:ℝ) ≤ q.val * avg (fun x => bit (form a x = b)) := by
  let A := (form a).range
  let : Fintype A := Fintype.ofFinite _
  have hm : ((2 * content a:ℕ):ZMod q.val) ∈ A := by
    rw [Nat.cast_mul,Nat.cast_ofNat]
    exact twice_content_mem a
  have hr : b ∈ A := by
    have h := A.nsmul_mem hm (b.val / (2 * content a))
    rwa [nsmul_eq_mul,← Nat.cast_mul,Nat.div_mul_cancel hb,ZMod.natCast_zmod_val] at h
  have ht := quotient_atom (form a).rangeRestrict (form a).rangeRestrict_surjective ⟨b,hr⟩
  have he (x : Plane q) : (form a).rangeRestrict x = (⟨b,hr⟩ : A) ↔ form a x = b :=
    Subtype.ext_iff
  simp only [he] at ht
  have ha (y : A) : 2 * content a ∣ y.val.val := by
    obtain ⟨x,hx⟩ := y.property
    rw [← hx]
    exact divides_form a hq x
  have hc : (Fintype.card A:ℝ) * (2 * (content a:ℝ)) ≤ q.val := by
    exact_mod_cast multiple_card (q := q) A (Nat.mul_pos (by decide : 0 < 2) (content_pos a)) hq ha
  have hp : 0 ≤ avg (fun x => bit (form a x = b)) := avg_nonneg fun _ => bit_nonneg _
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hc hp)
  rw [mul_right_comm,ht,one_mul]

theorem entry_lower (a : Plane q) {m r : ℕ} (hr : content a = r)
    (hq : 2*r ∣ q.val) (hm : m ≡ a.1.val^2 + a.2.val^2 [MOD 2*r]) :
    2 * (r:ℝ) ≤ q.val * entry a (m:ZMod q.val) := by
  subst r
  rw [entry_linear]
  apply linear_lower a hq
  rw [div_iff_zero hq,map_sub,red_nat,sub_eq_zero]
  have he := (ZMod.natCast_eq_natCast_iff ..).mpr hm
  rw [he,Nat.cast_add,Nat.cast_pow,Nat.cast_pow,normForm,map_add,red_pow,red_pow,
    red_val,red_val]

theorem entry_nn (a : Plane q) (t : ZMod q.val) : 0 ≤ entry a t :=
  avg_nonneg (fun _ => bit_nonneg _)

theorem kernel_nn (q : ℕ+) (s t : ZMod q.val) : 0 ≤ kernel q s t := by
  rw [kernel_identity]
  exact mul_nonneg (Nat.cast_nonneg _) (avg_nonneg fun a => entry_nn a _)

theorem kernel_symm (q : ℕ+) (s t : ZMod q.val) : kernel q s t = kernel q t s :=
  avg_congr (fun _ => mul_comm ..)

end AC.Quad
