module

public import A303656lean.PowerLevels
public import A303656lean.BoundedPS

/-! Fixed base 5. Split the smooth orders at x^(1/4).
For the small orders use the product bound of the correction, line 29.
For larger orders take the first log moment of smooth divisors of p−1. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Local Real Romanoff Sieve

def orderCut (x : ℝ) := ⌊x^(1/4:ℝ)⌋₊

theorem mem_ps_real {x y : ℝ} {p : ℕ} (hx : 0 ≤ x) :
    p ∈ psPrimes x y ↔ p.Prime ∧ (p:ℝ) ≤ x ∧ ¬p ∣ 5 ∧
      ∀ l ∈ (axis p 5).primeFactors, (l:ℝ) ≤ y := by
  rw [psPrimes,mem_filter,Nat.mem_primesLE,Nat.le_floor_iff hx]
  constructor
  · rintro ⟨⟨hl,hp⟩,h,hs⟩
    exact ⟨hp,hl,h,by rwa [axis_prime hp h]⟩
  rintro ⟨hp,hl,h,hs⟩
  exact ⟨⟨hl,hp⟩,h,by rwa [axis_prime hp h] at hs⟩

theorem small_orders {x y : ℝ} (hx : 0 ≤ x) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p ∈ psPrimes x y ∧ axis p 5 ≤ orderCut x) :
    (s.card:ℝ) ≤ 3*√x := by
  let T := orderCut x
  have hc := prime_count_product (aux_pos T) (aux_upper T) s (by
    intro p hp
    obtain ⟨ha,hb⟩ := hs p hp
    obtain ⟨h,_,hn,_⟩ := (mem_ps_real hx).mp ha
    have hd := (h.coprime_iff_not_dvd.mpr hn).pow_right p
      |>.dvd_of_dvd_mul_left (axis_dvd h.ne_zero)
    have ht : axis p 5 ∈ Icc 1 T := mem_Icc.mpr ⟨NeZero.pos (axis p 5),hb⟩
    exact ⟨h,hd.trans (dvd_prod_of_mem (fun i => 5^i-1 : ℕ → ℕ) ht)⟩)
  rw [Nat.cast_pow] at hc
  refine hc.trans (mul_le_mul_of_nonneg_left ?_ (by norm_num))
  refine (pow_le_pow_left₀ (Nat.cast_nonneg T) (Nat.floor_le (rpow_nonneg hx _)) 2).trans_eq ?_
  rw [← rpow_mul_natCast hx,sqrt_eq_rpow]
  norm_num

theorem small_charge {x y : ℝ} (hx : 1 < x) (hy : 2 ≤ y) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p ∈ psPrimes x y ∧ axis p 5 ≤ orderCut x) :
    (s.card:ℝ) * (log x)^2 ≤ 96*x*log y := by
  have hn := (zero_lt_one.trans hx).le
  have h := log_le_rpow_div hn (by norm_num : 0 < (1/4:ℝ))
  have hu : (log x)^2 ≤ 16 * √x := by
    refine (pow_le_pow_left₀ (log_pos hx).le h 2).trans_eq ?_
    rw [div_pow,← rpow_mul_natCast hn,sqrt_eq_rpow]
    norm_num
    ring
  have hl : 1/2 ≤ log y := by
    linarith [log_two_gt_d9,log_le_log (by norm_num : (0:ℝ) < 2) hy]
  refine (mul_le_mul (small_orders hn s hs) hu (sq_nonneg _) (by positivity)).trans ?_
  nlinarith [sq_sqrt hn,mul_le_mul_of_nonneg_left hl hn]

theorem large_charge {x y : ℝ} (hx : 1 < x) (hy : 2 ≤ y) (hm : y ≤ √x) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p ∈ psPrimes x y ∧ orderCut x < axis p 5) :
    (s.card:ℝ) * (log x)^2 ≤ 12672*x*log y := by
  have hn := zero_lt_one.trans hx
  have ht : 0 < ⌊y⌋₊ := (Nat.one_le_floor_iff y).mpr (by linarith)
  have hr := Nat.floor_le (by linarith : 0 ≤ y)
  have h := log_moment hx (hr.trans hm) ht s (fun p => axis p 5) (by
    intro p hp
    obtain ⟨pr,hpx,hnd,hsmooth⟩ := (mem_ps_real hn.le).mp (hs p hp).1
    refine ⟨pr,hpx,NeZero.pos _,?_,fun l hl => Nat.le_floor (hsmooth l hl)⟩
    have : Fact p.Prime := ⟨pr⟩
    rw [axis_prime pr hnd]
    apply ZMod.orderOf_dvd_card_sub_one
    rw [← Nat.cast_ofNat (n := 5)]
    exact fun he => hnd ((ZMod.natCast_eq_zero_iff ..).mp he))
  have h' : (s.card:ℝ) * (1/4 * log x) ≤ 3168 * x / log x * log y := by
    rw [← nsmul_eq_mul,← sum_const]
    refine le_trans (sum_le_sum ?_) (h.trans (mul_le_mul_of_nonneg_left
      (log_le_log (Nat.cast_pos.mpr ht) hr) (by have := log_pos hx; positivity)))
    intro p hp
    rw [← log_rpow hn]
    exact log_le_log (rpow_pos_of_pos hn _) (Nat.lt_of_floor_lt (hs p hp).2).le
  rw [div_mul_eq_mul_div _ (log x),le_div_iff₀ (log_pos hx)] at h'
  linarith

theorem weak_count {x y : ℝ} (hy : 2 ≤ y) (hxy : y ≤ x) :
    ((psPrimes x y).card:ℝ) ≤ 12800 * x * log y / (log x)^2 := by
  have hx : 1 < x := by linarith
  have hn := zero_lt_one.trans hx
  have hl := log_pos hx
  have hv := log_pos (show 1 < y by linarith)
  rw [le_div_iff₀ (pow_pos hl 2)]
  by_cases hm : y ≤ √x
  · rw [← card_filter_add_card_filter_not (s := psPrimes x y) (fun p => axis p 5 ≤ orderCut x),
      Nat.cast_add,add_mul]
    have h := small_charge hx hy ((psPrimes x y).filter fun p => axis p 5 ≤ orderCut x)
      (fun p hp => mem_filter.mp hp)
    have h' := large_charge hx hy hm ((psPrimes x y).filter fun p => ¬axis p 5 ≤ orderCut x)
      (fun p hp => ⟨(mem_filter.mp hp).1,lt_of_not_ge (mem_filter.mp hp).2⟩)
    exact (add_le_add h h').trans (by linarith [mul_nonneg hn.le hv.le])
  have he := log_le_log (sqrt_pos.mpr hn) (le_of_not_ge hm)
  rw [log_sqrt hn.le] at he
  have hp := (Nat.cast_le.mpr (ps_trivial x y)).trans (pi_upper hx)
  rw [le_div_iff₀ hl] at hp
  linarith [mul_le_mul_of_nonneg_right hp hl.le,mul_le_mul_of_nonneg_left he hn.le,
    mul_nonneg hn.le hv.le]

end AC.Tail
