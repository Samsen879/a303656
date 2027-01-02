module

public import A303656lean.PrimitiveClass

/-! A lower bound for the local kernel from any disjoint list of
admissible parity classes at a given content. -/

@[expose] public noncomputable section

namespace AC.Quad

open Finset Real
open scoped Classical

variable {q : ℕ+}

def avoid (q : ℕ+) (r : ℕ) := (q.val/r).primeFactors.erase 2

def portion (q : ℕ+) (m r : ℕ) (a : Plane q) :=
  bit (content a = r) * (π^2 * (q.val * entry a (m:ZMod q.val)))

def price (q : ℕ+) (m r : ℕ) := avg (portion q m r)

theorem portion_nn (q : ℕ+) (m r : ℕ) (a : Plane q) : 0 ≤ portion q m r a :=
  mul_nonneg (bit_nonneg _) (mul_nonneg (sq_nonneg _)
    (mul_nonneg (Nat.cast_nonneg _) (entry_nn ..)))

theorem cell_content {r : ℕ} {u v : Bool} {a : Plane q} (hq : 2*r ∣ q.val)
    (hn : (u,v) ≠ (false,false)) (h : cell (avoid q r) r u v a) : content a = r := by
  have hr := (dvd_mul_left r 2).trans hq
  have hd : r ∣ content a := Nat.dvd_gcd hr (Nat.dvd_gcd h.1.1 h.2.1.1)
  obtain ⟨n,he⟩ := hd
  by_cases h₁ : n = 1
  · rw [he,h₁,mul_one]
  obtain ⟨p,hp,hnp⟩ := Nat.exists_prime_and_dvd h₁
  have hc : r*p ∣ content a := he.symm ▸ (Nat.mul_dvd_mul_left r hnp)
  have hx := hc.trans (content_first a)
  have hy := hc.trans (content_second a)
  by_cases h₂ : p = 2
  · subst p
    rw [mul_comm r 2] at hx hy
    exact (hn (Prod.ext (h.1.2.mp hx) (h.2.1.2.mp hy))).elim
  have hm : p ∈ avoid q r := mem_erase.mpr ⟨h₂,Nat.mem_primeFactors.mpr
    ⟨hp,Nat.dvd_div_of_mul_dvd (hc.trans (content_dvd a)),
      (Nat.div_pos (Nat.le_of_dvd q.property hr) (Nat.pos_of_dvd_of_pos hr q.property)).ne'⟩⟩
  exact (h.2.2 p hm ⟨hx,hy⟩).elim

theorem avoid_data {r : ℕ} (hq : 2*r ∣ q.val) :
    ∀ p ∈ avoid q r, p.Prime ∧ p ≠ 2 ∧ r*p ∣ q.val := by
  intro p hp
  obtain ⟨h₂,hp'⟩ := mem_erase.mp hp
  exact ⟨Nat.prime_of_mem_primeFactors hp',h₂,
    (Nat.dvd_div_iff_mul_dvd ((dvd_mul_left r 2).trans hq)).mp (Nat.dvd_of_mem_primeFactors hp')⟩

theorem cell_value {r : ℕ} (hq : 2*r ∣ q.val) (w : Bool × Bool) :
    4/(r:ℝ) ≤ avg (fun a : Plane q =>
      π^2 * (2 * (r:ℝ)) * bit (cell (avoid q r) r w.1 w.2 a)) := by
  have h := avoid_data (q := q) hq
  have hl := primitive_lower (avoid q r) (fun p hp => (h p hp).1) (fun he => (h 2 he).2.1 rfl)
  have hr : 0 < (r:ℝ) := Nat.cast_pos.mpr
    (Nat.pos_of_dvd_of_pos ((dvd_mul_left r 2).trans hq) q.property)
  rw [avg_mul,cell_avg hq _ _ _ h]
  field_simp
  linarith

theorem unique_sum {I : Type*} (s : Finset I) (f : I → ℝ) {b : ℝ} (hb : 0 ≤ b)
    (hu : ∀ i ∈ s, ∀ j ∈ s, f i ≠ 0 → f j ≠ 0 → i = j)
    (hf : ∀ i ∈ s, f i ≤ b) : ∑ i ∈ s, f i ≤ b := by
  by_cases h : ∃ i ∈ s, f i ≠ 0
  · obtain ⟨i,hi,hne⟩ := h
    rw [sum_eq_single_of_mem i hi (fun j hj he => by_contra fun h' =>
      he (hu j hj i hi h' hne))]
    exact hf i hi
  push Not at h
  rwa [sum_eq_zero h]

theorem tag_unique {r x : ℕ} {u v : Bool} (hu : tag r u x) (hv : tag r v x) : u = v := by
  have he := hu.2.symm.trans hv.2
  cases u <;> cases v <;> simp_all

def allowed (q : ℕ+) (m r : ℕ) (w : Bool × Bool) : Prop :=
  w ≠ (false,false) ∧ ∀ a : Plane q, cell (avoid q r) r w.1 w.2 a →
    m ≡ a.1.val^2 + a.2.val^2 [MOD 2*r]

theorem price_lower {m r : ℕ} (hq : 2*r ∣ q.val) (s : Finset (Bool × Bool))
    (hs : ∀ w ∈ s, allowed q m r w) :
    (s.card:ℝ) * (4 / r) ≤ price q m r := by
  let f (w : Bool × Bool) (a : Plane q) :=
    π^2 * (2 * (r:ℝ)) * bit (cell (avoid q r) r w.1 w.2 a)
  have h : (s.card:ℝ) * (4 / r) ≤ ∑ w ∈ s, avg (f w) := by
    simpa only [sum_const,nsmul_eq_mul] using
      sum_le_sum (s := s) (fun w _ => cell_value hq w)
  rw [← avg_sum] at h
  refine h.trans (avg_mono fun a => unique_sum s (fun w => f w a) (portion_nn ..) ?_ ?_)
  · intro w _ z _ hw hz
    have hc (b : Bool × Bool) (h : f b a ≠ 0) : cell (avoid q r) r b.1 b.2 a :=
      by_contra fun hn => h (by simp [f,hn])
    exact Prod.ext (tag_unique (hc w hw).1 (hc z hz).1)
      (tag_unique (hc w hw).2.1 (hc z hz).2.1)
  intro w hw
  by_cases h₁ : cell (avoid q r) r w.1 w.2 a
  · have hc := cell_content hq (hs w hw).1 h₁
    have he := entry_lower a hc hq ((hs w hw).2 a h₁)
    simp only [f,portion,bit_of h₁,bit_of hc,mul_one,one_mul]
    exact mul_le_mul_of_nonneg_left he (sq_nonneg _)
  simpa only [f,bit_not_of h₁,mul_zero] using portion_nn q m r a

theorem sum_price (q : ℕ+) (m : ℕ) (s : Finset ℕ) {x y : ZMod q.val}
    (he : y - x = (m:ZMod q.val)) :
    ∑ r ∈ s, price q m r ≤ π^2 * kernel q x y := by
  rw [kernel_identity,he,← avg_mul,← avg_mul]
  unfold price
  rw [← avg_sum]
  apply avg_mono
  intro a
  have hb := mul_nonneg (sq_nonneg π) (mul_nonneg (Nat.cast_nonneg q.val)
    (entry_nn a (m:ZMod q.val)))
  apply unique_sum _ _ hb
  · intro r _ t _ hr ht
    have h (i : ℕ) (hi : portion q m i a ≠ 0) : content a = i :=
      by_contra fun hn => hi (by simp [portion,hn])
    exact (h r hr).symm.trans (h t ht)
  exact fun _ _ => mul_le_of_le_one_left hb (bit_le _)

end AC.Quad
