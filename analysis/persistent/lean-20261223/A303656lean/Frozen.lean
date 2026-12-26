module

public import A303656lean.Rough

/-! After fixing all low-prime data, a collision determines a residue
of the base-5 exponent modulo the large-prime part of its period. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

open Function

theorem crt_avg {m r q : ℕ} [NeZero q] [NeZero m] [NeZero r] (hm : m ∣ q) (hr : r ∣ q)
    (hc : m.Coprime r) (g : ZMod m → ZMod r → ℝ) :
    avg (fun x : ZMod q => g (red hm x) (red hr x)) =
      avg (fun a => avg (fun b => g a b)) := by
  let p := (red hm).prod (red hr)
  have hs : Surjective p := by
    rintro ⟨a,b⟩
    have : Subsingleton (ZMod (Nat.gcd m r)) := by rw [hc.gcd_eq_one]; infer_instance
    obtain ⟨z,ha,hb⟩ := lift_axis hm hr a b (Subsingleton.elim ..)
    exact ⟨z,Prod.ext ha hb⟩
  exact (avg_quotient p hs (uncurry g)).trans (avg_prod _)

theorem crt_atom {m r q : ℕ} [NeZero q] [NeZero m] [NeZero r] (hm : m ∣ q) (hr : r ∣ q)
    (hc : m.Coprime r) (w : ZMod m → ℝ) (a : ZMod r) :
    avg (fun x : ZMod q => w (red hm x) * bit (red hr x = a)) =
      avg (fun x : ZMod q => w (red hm x)) / r := by
  rw [crt_avg hm hr hc (fun u v => w u * bit (v = a)),avg_quotient (red hm) (red_surj hm) w]
  have ht : avg (fun x : ZMod r => bit (x = a)) = 1/(r:ℝ) := by
    have hu : (univ.filter fun x : ZMod r => x=a) = {a} := by ext; simp
    rw [avg_bit,ZMod.card,hu,card_singleton,Nat.cast_one]
  simp_rw [avg_mul,ht,mul_one_div]
  exact avg_div ..

variable {m d q : ℕ+} {n : ℕ}

theorem frozen_atom (hs : Smooth n m.val) (hm : m.val ∣ q.val) (hd : d.val ∣ q.val)
    (w : ZMod (axis m.val 5) → ℝ) (hw : ∀ i, 0 ≤ w i)
    (a : ZMod d.val) :
    let h := axis_dvd_axis hm 5
    avg (fun j : ZMod (axis q.val 5) => w (red h j) * bit (powerAt d 5 j.val = a)) ≤
    avg (fun j : ZMod (axis q.val 5) => w (red h j)) / orderTail n d.val := by
  dsimp only
  let h := axis_dvd_axis hm 5
  have hv : orderTail n d.val ∣ axis d.val 5 := large_dvd _ (NeZero.ne _)
  have hr := hv.trans (axis_dvd_axis hd 5)
  have hc := smooth_coprime (NeZero.ne _) (NeZero.ne (orderTail n d.val))
    (smooth_axis m.property.ne' hs 5) (rough_part n (axis d.val 5))
  by_cases he : ∃ j : ZMod (axis q.val 5), powerAt d 5 j.val = a
  · obtain ⟨i,rfl⟩ := he
    rw [← crt_atom h hr hc w (red hr i)]
    apply avg_mono
    intro j
    apply mul_le_mul_of_nonneg_left _ (hw _)
    by_cases hj : powerAt d 5 j.val = powerAt d 5 i.val
    · have hu : red hr j = red hr i := by
        rw [red_val,red_val,ZMod.natCast_eq_natCast_iff]
        exact ((period_iff d 5 _ _).mp hj).of_dvd hv
      rw [bit_of hj,bit_of hu]
    rw [bit_not_of hj]
    exact bit_nonneg _
  push Not at he
  simp only [fun j => bit_not_of (he j),mul_zero,avg_zero]
  exact div_nonneg (avg_nonneg fun _ => hw _) (Nat.cast_nonneg _)

end AC.Tail
