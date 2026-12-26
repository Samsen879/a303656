module

public import A303656lean.PeriodOrder

/-! Linearizing the difference of two norm forms by a translation. A bound on a fibre of the resulting homomorphism suffices for the second moment. -/

@[expose] public noncomputable section

namespace AC.Quad

open Function
open scoped Classical

open Finset Local Grid Limit

abbrev Plane (q : ℕ+) := ZMod q.val × ZMod q.val

variable {q : ℕ+}

def normForm (u : Plane q) := u.1^2 + u.2^2

def form (a : Plane q) : Plane q →+ ZMod q.val where
  toFun x := 2 * (a.1*x.1 + a.2*x.2)
  map_zero' := by simp
  map_add' x y := by simp only [Prod.fst_add,Prod.snd_add]; ring

def content (a : Plane q) := Nat.gcd q.val (Nat.gcd a.1.val a.2.val)

theorem content_pos (a : Plane q) : 0 < content a := Nat.gcd_pos_of_pos_left _ q.property

theorem content_dvd (a : Plane q) : content a ∣ q.val := Nat.gcd_dvd_left _ _

theorem translate (a x : Plane q) :
    normForm (a+x) - normForm x = normForm a + form a x := by
  simp only [normForm,form,AddMonoidHom.coe_mk,ZeroHom.coe_mk,Prod.fst_add,Prod.snd_add]
  ring

theorem twice_gcd_mem (A : AddSubgroup (ZMod q.val)) {x y : ℕ}
    (hx : 2*(x:ZMod q.val) ∈ A) (hy : 2*(y:ZMod q.val) ∈ A) :
    2 * ((Nat.gcd x y:ℕ):ZMod q.val) ∈ A := by
  have h := A.add_mem (A.zsmul_mem hx (Nat.gcdA x y)) (A.zsmul_mem hy (Nat.gcdB x y))
  have he := congrArg (fun n : ℤ => (n:ZMod q.val)) (Nat.gcd_eq_gcd_ab x y)
  simp only [Int.cast_add,Int.cast_mul,Int.cast_natCast] at he
  rw [he]
  simp only [zsmul_eq_mul] at h
  convert h using 1
  ring

theorem twice_content_mem (a : Plane q) :
    2 * ((content a:ℕ):ZMod q.val) ∈ (form a).range := by
  apply twice_gcd_mem (q := q)
  · rw [ZMod.natCast_self,mul_zero]
    exact AddSubgroup.zero_mem _
  apply twice_gcd_mem (q := q)
  · refine ⟨(1,0),?_⟩
    simp [form]
  refine ⟨(0,1),?_⟩
  simp [form]

theorem card_subgroup (A : AddSubgroup (ZMod q.val)) [Fintype A] {k : ℕ} (hk : 0 < k)
    (hm : (k:ZMod q.val) ∈ A) : q.val ≤ Fintype.card A * k := by
  let f (p : A × Fin k) : ZMod q.val := p.1.val + p.2.val
  have hf : Surjective f := by
    intro z
    let w := (z.val / k) • (k:ZMod q.val)
    have hw : w ∈ A := A.nsmul_mem hm (z.val / k)
    refine ⟨(⟨w,hw⟩,⟨z.val % k,Nat.mod_lt _ hk⟩),?_⟩
    change w + ((z.val % k:ℕ):ZMod q.val) = z
    unfold w
    rw [nsmul_eq_mul,mul_comm,← Nat.cast_mul,← Nat.cast_add,Nat.div_add_mod,ZMod.natCast_zmod_val]
  simpa only [Fintype.card_prod,ZMod.card,Fintype.card_fin] using Fintype.card_le_of_surjective f hf

theorem linear_atom (a : Plane q) (b : ZMod q.val) :
    q.val * avg (fun x => bit (form a x = b)) ≤ 2 * (content a:ℝ) := by
  by_cases hb : b ∈ (form a).range
  · let A := (form a).range
    let : Fintype A := Fintype.ofFinite _
    have ht := quotient_atom (form a).rangeRestrict (form a).rangeRestrict_surjective ⟨b,hb⟩
    have he (x : Plane q) : (form a).rangeRestrict x = (⟨b,hb⟩ : A) ↔ form a x = b :=
      Subtype.ext_iff
    simp only [he] at ht
    have hm : ((2*content a:ℕ):ZMod q.val) ∈ A := by
      rw [Nat.cast_mul,Nat.cast_ofNat]; exact twice_content_mem _
    have hc : (q.val:ℝ) ≤ (Fintype.card A:ℝ) * (2 * (content a:ℝ)) := by
      exact_mod_cast card_subgroup (q := q) A (Nat.mul_pos (by decide : 0 < 2) (content_pos a)) hm
    have hp : 0 ≤ avg (fun x => bit (form a x = b)) := avg_nonneg fun _ => bit_nonneg _
    refine (mul_le_mul_of_nonneg_right hc hp).trans_eq ?_
    rw [mul_right_comm,ht,one_mul]
  have he (x : Plane q) : form a x ≠ b := fun h => hb ⟨x,h⟩
  simp only [bit,ite_eq_right (he _),avg_zero,mul_zero]
  positivity

end AC.Quad
