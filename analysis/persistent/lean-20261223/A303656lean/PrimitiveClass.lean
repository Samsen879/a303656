module

public import A303656lean.OddBasel
public import A303656lean.LinearLower

/-! Primitive residue classes with prescribed parity after dividing by r.
Remove one odd prime at a time. Both coordinates are tested at the same
primes, without any assumption on the distribution of the powers. -/

@[expose] public noncomputable section

namespace AC.Quad

open Finset Real
open scoped Classical

variable {q : ℕ+}

def tag (r : ℕ) (b : Bool) (x : ℕ) : Prop := r ∣ x ∧ (2*r ∣ x ↔ b = false)

def both (r : ℕ) (a : Plane q) : Prop := r ∣ a.1.val ∧ r ∣ a.2.val

def cell (s : Finset ℕ) (r : ℕ) (u v : Bool) (a : Plane q) : Prop :=
  tag r u a.1.val ∧ tag r v a.2.val ∧ ∀ p ∈ s, ¬ both (r*p) a

theorem lift_factor {r p l n : ℕ} (h : r*p ∣ n) (hc : p.Coprime l) :
    r*l ∣ n ↔ r*p*l ∣ n := by
  have hr := (dvd_mul_right r p).trans h
  rw [Nat.mul_assoc,← Nat.dvd_div_iff_mul_dvd hr,← Nat.dvd_div_iff_mul_dvd hr]
  exact ⟨fun hl => hc.mul_dvd_of_dvd_of_dvd (Nat.dvd_div_of_mul_dvd h) hl,
    fun hd => (dvd_mul_left l p).trans hd⟩

theorem lift_two {r p n : ℕ} (h : r*p ∣ n) (hc : p.Coprime 2) :
    2*r ∣ n ↔ 2*(r*p) ∣ n := by
  rw [mul_comm 2 r,mul_comm 2 (r*p)]
  exact lift_factor h hc

theorem tag_lift {r p x : ℕ} (b : Bool) (h : r*p ∣ x) (hc : p.Coprime 2) :
    tag r b x ↔ tag (r*p) b x := by
  have hr := (dvd_mul_right r p).trans h
  simp only [tag,hr,h,true_and,lift_two h hc]

theorem cell_raise {r p : ℕ} {s : Finset ℕ} (hc : p.Coprime 2)
    (hs : ∀ l ∈ s, p.Coprime l) (u v : Bool) {a : Plane q} (h : both (r*p) a) :
    cell s r u v a ↔ cell s (r*p) u v a := by
  have hl (l : ℕ) (h₁ : l ∈ s) : both (r*l) a ↔ both (r*p*l) a :=
    and_congr (lift_factor h.1 (hs l h₁)) (lift_factor h.2 (hs l h₁))
  rw [cell,cell,tag_lift u h.1 hc,tag_lift v h.2 hc]
  exact and_congr_right' (and_congr_right'
    (forall_congr' fun l => forall_congr' fun h₁ => not_congr (hl l h₁)))

theorem cell_bit {r p : ℕ} {s : Finset ℕ} (hc : p.Coprime 2)
    (hs : ∀ l ∈ s, p.Coprime l) (u v : Bool) (a : Plane q) :
    bit (cell (insert p s) r u v a) = bit (cell s r u v a) - bit (cell s (r*p) u v a) := by
  have he : cell (insert p s) r u v a ↔ cell s r u v a ∧ ¬both (r*p) a := by
    simp only [cell,forall_mem_insert]
    tauto
  rw [he]
  by_cases h : both (r*p) a
  · rw [cell_raise hc hs u v h,sub_self,bit_not_of (fun hh => hh.2 h)]
  have hn : ¬cell s (r*p) u v a := fun hh => h ⟨hh.1.1,hh.2.1.1⟩
  simp only [h,not_false_eq_true,and_true,bit_not_of hn,sub_zero]

theorem tag_avg {r : ℕ} (hq : 2*r ∣ q.val) (b : Bool) :
    avg (fun x : ZMod q.val => bit (tag r b x.val)) = 1 / (2 * (r:ℝ)) := by
  have hr := (dvd_mul_left r 2).trans hq
  have h₁ := avg_dvd q (Nat.mem_divisors.mpr ⟨hr,q.property.ne'⟩)
  have h₂ := avg_dvd q (Nat.mem_divisors.mpr ⟨hq,q.property.ne'⟩)
  rw [Nat.cast_mul,Nat.cast_ofNat] at h₂
  cases b with
  | false =>
    refine Eq.trans (avg_congr ?_) h₂
    intro x
    exact congrArg bit (propext ⟨fun h => h.2.mpr rfl,
      fun h => ⟨(dvd_mul_left r 2).trans h,iff_of_true h rfl⟩⟩)
  | true =>
    have he (x : ZMod q.val) : bit (tag r true x.val) =
        bit (r ∣ x.val) - bit (2*r ∣ x.val) := by
      by_cases h : 2*r ∣ x.val
      · simp [tag,h,(dvd_mul_left r 2).trans h]
      simp [tag,h]
    simp_rw [he]
    rw [avg_sub,h₁,h₂]
    ring

theorem cell_avg {r : ℕ} (hq : 2*r ∣ q.val) (u v : Bool) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p.Prime ∧ p ≠ 2 ∧ r*p ∣ q.val) :
    avg (fun a : Plane q => bit (cell s r u v a)) =
      primitiveFactor s / (2 * (r:ℝ))^2 := by
  induction s using Finset.induction_on generalizing r with
  | empty =>
    have he (a : Plane q) : bit (cell ∅ r u v a) =
        bit (tag r u a.1.val) * bit (tag r v a.2.val) := by
      by_cases h : tag r u a.1.val <;> simp [cell,h]
    simp_rw [he]
    rw [avg_prod]
    simp only [avg_mul,avg_mul_right,tag_avg hq,primitiveFactor,prod_empty]
    ring
  | @insert p s hn ih =>
    obtain ⟨hp,h₂,hd⟩ := hs p (mem_insert_self ..)
    have hc := hp.coprime_iff_not_dvd.mpr (fun h =>
      h₂ ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h))
    have ht := fun l (hl : l ∈ s) => hs l (mem_insert_of_mem hl)
    have hl (l : ℕ) (h : l ∈ s) : p.Coprime l :=
      hp.coprime_iff_not_dvd.mpr fun he =>
        hn ((Nat.prime_dvd_prime_iff_eq hp (ht l h).1).mp he ▸ h)
    have hs' (l : ℕ) (h : l ∈ s) : l.Prime ∧ l ≠ 2 ∧ r*p*l ∣ q.val :=
      ⟨(ht l h).1,(ht l h).2.1,(lift_factor hd (hl l h)).mp (ht l h).2.2⟩
    simp_rw [cell_bit hc hl]
    rw [avg_sub,ih hq ht,ih ((lift_two hd hc).mp hq) hs',
      primitiveFactor,primitiveFactor,prod_insert hn,Nat.cast_mul]
    have hp' : 0 < (p:ℝ) := Nat.cast_pos.mpr hp.pos
    have hr' : 0 < (r:ℝ) := Nat.cast_pos.mpr (Nat.pos_of_dvd_of_pos
      ((dvd_mul_left r 2).trans hq) q.property)
    field_simp

end AC.Quad
