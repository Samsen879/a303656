module

public import A303656lean.WeakPS

/-! Corrected (PS) in the finite range of A2 Lemma 8. We use unit
intervals in log x, so the very last right endpoint may cost one extra
unit. Every invocation of PSBound is checked at that endpoint. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Local Real
open scoped Classical

theorem log_square {L : ℝ} (hL : exp 10 ≤ L) : 27 * (log L)^2 ≤ L := by
  have hl := (exp_pos _).trans_le hL
  have h := (le_log_iff_exp_le hl).mpr hL
  have ht : 2700 ≤ exp 10 := by
    rw [show (10:ℝ) = (10:ℕ) * 1 by norm_num,exp_natCast_mul]
    exact le_trans (by norm_num : (2700:ℝ) ≤ (5/2)^10)
      (pow_le_pow_left₀ (by norm_num) (by linarith [exp_one_gt_d9]) 10)
  have hu : log L / 10 ≤ exp ((log L-10)/2) := by
    linarith [add_one_le_exp ((log L-10)/2)]
  have he : exp 10 * (exp ((log L-10)/2))^2 = L := by
    rw [sq,← exp_add,← exp_add,show 10+((log L-10)/2+(log L-10)/2) = log L by ring,
      exp_log hl]
  calc
    _ = 2700 * (log L / 10)^2 := by ring
    _ ≤ exp 10 * (exp ((log L-10)/2))^2 :=
      mul_le_mul ht (pow_le_pow_left₀ (by linarith) hu 2) (sq_nonneg _) (exp_pos _).le
    _ = _ := he

theorem ps_range {L z : ℝ} (hL : exp 10 ≤ L) (hl : L ≤ z)
    (hu : z ≤ 8 * L * log L + 1) :
    exp (√(log (exp z) * log (log (exp z)))) ≤ exp L := by
  have ha : 10 ≤ L := by linarith [add_one_le_exp 10]
  have hb := (le_log_iff_exp_le (by linarith : 0 < L)).mpr hL
  have hc : z ≤ 9 * L * log L := by nlinarith
  have hd : z ≤ L^3 := by
    have he := log_le_sub_one_of_pos (by linarith : 0 < L)
    exact hc.trans (by nlinarith [mul_nonneg (show 0 ≤ L-9 by linarith) (sq_nonneg L)])
  have hh : log z ≤ 3 * log L := by
    have h := log_le_log (by linarith : 0 < z) hd
    rw [log_pow] at h
    norm_num at h
    exact h
  rw [log_exp,exp_le_exp,sqrt_le_iff]
  refine ⟨by linarith,?_⟩
  calc
    _ ≤ z * (3 * log L) := mul_le_mul_of_nonneg_left hh (by linarith)
    _ ≤ (9 * L * log L) * (3 * log L) := mul_le_mul_of_nonneg_right hc (by linarith)
    _ = L * (27 * (log L)^2) := by ring
    _ ≤ L^2 := by rw [sq L]; exact mul_le_mul_of_nonneg_left (log_square hL) (by linarith)

def shell (L : ℝ) (p : ℕ) := ⌊log p - L⌋₊

def gap (L : ℝ) (k : ℕ) : ℝ := L/(L+k) - L/(L+(↑(k+1:ℕ):ℝ))

theorem gap_ge {L : ℝ} (hl : 0 < L) (k : ℕ) :
    L/(L+k+1)^2 ≤ gap L k := by
  rw [gap,Nat.cast_add,Nat.cast_one,← add_assoc]
  have ht : 0 < L + k := by positivity
  field_simp
  linarith

theorem gap_sum {L : ℝ} (hl : 0 < L) (s : Finset ℕ) : ∑ k ∈ s, gap L k ≤ 1 := by
  let N := s.sup id + 1
  have hs : s ⊆ range N := fun k hk =>
    mem_range.mpr (Nat.lt_succ_of_le (le_sup (f := id) hk))
  refine (sum_le_sum_of_subset_of_nonneg hs (fun k _ _ =>
    le_trans (by positivity) (gap_ge hl k))).trans ?_
  rw [show (∑ k ∈ range N, gap L k) = L/(L+((0:ℕ):ℝ)) - L/(L+N) from
    sum_range_sub' (fun k => L/(L+k)) N]
  rw [Nat.cast_zero,add_zero,div_self hl.ne']
  exact sub_le_self _ (by positivity)

/-- Arithmetic condition on a prime in the harmonic tail (A2, (9)). -/
def goodPrime (n p : ℕ) := p.Prime ∧ n+5 < p ∧ Smooth n (axis p 5)

theorem good_not_dvd {n p : ℕ} (h : goodPrime n p) : ¬p ∣ 5 := by
  intro hd
  have := Nat.le_of_dvd (by decide : 0 < 5) hd
  have := h.2.1
  omega

theorem band_charge {A L : ℝ} (ha : 0 ≤ A) (hl : 0 < L) (k : ℕ) (s : Finset ℕ)
    (hp : ∀ p ∈ s, exp (L+k) ≤ p)
    (hc : (s.card:ℝ) ≤ A * (256 * exp (L+k+1) * L / (L+k+1)^2)) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A * gap L k := by
  calc
    _ ≤ ∑ _p ∈ s, 1 / exp (L+k) := sum_le_sum fun p he =>
      one_div_le_one_div_of_le (exp_pos _) (hp p he)
    _ = (s.card:ℝ) / exp (L+k) := by rw [sum_const,nsmul_eq_mul,mul_one_div]
    _ ≤ A * (256 * exp (L+k+1) * L / (L+k+1)^2) / exp (L+k) :=
      div_le_div_of_nonneg_right hc (exp_pos _).le
    _ = 256 * exp 1 * A * (L/(L+k+1)^2) := by
      rw [exp_add]
      field_simp
    _ ≤ 768 * A * gap L k :=
      mul_le_mul (mul_le_mul_of_nonneg_right (by linarith [exp_one_lt_three]) ha)
        (gap_ge hl k) (by positivity) (by positivity)

theorem shell_bounds {L : ℝ} {n p k : ℕ} (hn : exp L = ↑(n+5:ℕ)) (hp : goodPrime n p)
    (hk : shell L p = k) : L+k ≤ log p ∧ log p < L+k+1 := by
  have h : L ≤ log p := by
    rw [le_log_iff_exp_le (Nat.cast_pos.mpr hp.1.pos),hn]
    exact Nat.cast_le.mpr hp.2.1.le
  rw [← hk,shell]
  constructor
  · linarith [Nat.floor_le (sub_nonneg.mpr h)]
  linarith [Nat.lt_floor_add_one (log p - L)]

theorem band_of_count {A L : ℝ} {n k : ℕ} (ha : 0 ≤ A) (hl : 0 < L)
    (hn : exp L = ↑(n+5:ℕ)) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ shell L p = k)
    (hc : s.Nonempty → ((psPrimes (exp (L+k+1)) (exp L)).card:ℝ) ≤
      A * (256 * exp (L+k+1) * L / (L+k+1)^2)) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A * gap L k := by
  apply band_charge ha hl
  · intro p hp
    obtain ⟨hg,he⟩ := hs p hp
    rw [← le_log_iff_exp_le (Nat.cast_pos.mpr hg.1.pos)]
    exact (shell_bounds hn hg he).1
  rcases s.eq_empty_or_nonempty with he|he
  · rw [he,card_empty,Nat.cast_zero]
    positivity
  have hsub : s ⊆ psPrimes (exp (L+k+1)) (exp L) := by
    intro p hp
    obtain ⟨hg,he⟩ := hs p hp
    rw [hn,mem_ps (exp_pos _).le]
    exact ⟨hg.1,(log_le_iff_le_exp (Nat.cast_pos.mpr hg.1.pos)).mp
      (shell_bounds hn hg he).2.le,good_not_dvd hg,hg.2.2⟩
  exact (Nat.cast_le.mpr (card_le_card hsub)).trans (hc he)

theorem weak_band {A x₀ L : ℝ} {n k : ℕ} (ha : 0 < A) (hps : WeakBound A x₀)
    (hL : exp 10 ≤ L) (hn : exp L = ↑(n+5:ℕ)) (hx : x₀ ≤ exp L)
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ log p ≤ 8*L*log L ∧ shell L p = k) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A * gap L k := by
  refine band_of_count ha.le ((exp_pos _).trans_le hL) hn s
    (fun p hp => ⟨(hs p hp).1,(hs p hp).2.2⟩) ?_
  rintro ⟨p,hp⟩
  obtain ⟨hg,hu,he⟩ := hs p hp
  have hy : 2 ≤ exp L := by rw [hn]; push_cast; linarith
  have hr : L ≤ L+k+1 := by linarith [Nat.cast_nonneg (α := ℝ) k]
  have ht := exp_le_exp.mpr hr
  have hv := hps _ (hx.trans ht) _ hy
    (ps_range hL hr (by linarith [(shell_bounds hn hg he).1])) ht
  rwa [log_exp,log_exp] at hv

theorem ps_band {A x₀ L : ℝ} {n k : ℕ} (ha : 0 < A) (hps : PSBound A x₀)
    (hL : exp 10 ≤ L) (hn : exp L = ↑(n+5:ℕ)) (hx : x₀ ≤ exp L)
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ log p ≤ 8*L*log L ∧ shell L p = k) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A * gap L k := by
  exact weak_band ha (weak_of_bound ha hps) hL hn hx s hs

theorem weak_near {A x₀ L : ℝ} {n : ℕ} (ha : 0 < A) (hps : WeakBound A x₀)
    (hL : exp 10 ≤ L) (hn : exp L = ↑(n+5:ℕ)) (hx : x₀ ≤ exp L)
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ log p ≤ 8*L*log L) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A := by
  rw [← sum_fiberwise_of_maps_to (fun p hp => mem_image_of_mem (shell L) hp)]
  refine le_trans ?_ (mul_le_of_le_one_right (by positivity)
    (gap_sum ((exp_pos _).trans_le hL) (s.image (shell L))))
  rw [mul_sum]
  apply sum_le_sum
  intro k _
  apply weak_band ha hps hL hn hx
  intro p hp
  obtain ⟨hu,he⟩ := mem_filter.mp hp
  exact ⟨(hs p hu).1,(hs p hu).2,he⟩

theorem ps_near {A x₀ L : ℝ} {n : ℕ} (ha : 0 < A) (hps : PSBound A x₀)
    (hL : exp 10 ≤ L) (hn : exp L = ↑(n+5:ℕ)) (hx : x₀ ≤ exp L)
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ log p ≤ 8*L*log L) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A := by
  exact weak_near ha (weak_of_bound ha hps) hL hn hx s hs

end AC.Tail
