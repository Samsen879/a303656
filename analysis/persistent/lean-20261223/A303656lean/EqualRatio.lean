module

public import A303656lean.RatioKernel
public import A303656lean.Diagonal

/-! ENERGY (E6), by restricting the exact shape kernel to (1,1). -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def rests (M q : ℕ) := (lows M q).filter (fun r => largest r < q)
def exps (M q r : ℕ) := (upto M).filter (fun j => q^j*r ≤ M)

def Acoef (M q : ℕ) (C : Shape → ℕ → ℝ) (r : ℕ) :=
  ∑ j ∈ exps M q r, C flat (q^j*r) / (q:ℝ)^j

theorem largest_mem {n : ℕ} (h : 1 < n) : largest n ∈ n.primeFactors := by
  have hn : n.primeFactors.Nonempty := by
    rw [← ne_empty_iff_nonempty,ne_eq,Nat.primeFactors_eq_empty]
    omega
  obtain ⟨p,hp,e⟩ := exists_mem_eq_sup _ hn id
  rw [largest,e]
  exact hp

theorem largest_pow_mul {q r j : ℕ} (hq : q.Prime) (hr : 0 < r) (hj : 0 < j) :
    largest (q^j*r) = max q (largest r) := by
  rw [largest,Nat.primeFactors_mul (pow_ne_zero j hq.ne_zero) hr.ne',
    Nat.primeFactors_prime_pow hj.ne' hq,sup_union,sup_singleton]
  rfl

theorem flat_exps {M q r j : ℕ} (hq : q.Prime) (hr : r ∈ lows M q) :
    j ∈ js flat M q r ↔ r ∈ rests M q ∧ j ∈ exps M q r := by
  have hp := odd_pos (mem_lows.mp hr).1
  have hd := (mem_lows.mp hr).2.2
  have hne (h : 1 < r) (he : largest r = q) : False :=
    hd (he ▸ (Nat.mem_primeFactors.mp (largest_mem h)).2.1)
  rw [mem_js hq hp,rests,mem_filter,exps,mem_filter,mem_upto]
  change 1 < 1*1*q^j*r ∧ 1*1*q^j*r ≤ M ∧ largest (1*1*q^j*r) = q ↔ _
  rw [one_mul,one_mul,and_iff_right hr]
  constructor
  · rintro ⟨h,hm,ht⟩
    have hj : 0 < j := by
      by_contra! hn
      have := Nat.eq_zero_of_le_zero hn
      subst j
      simp only [pow_zero,one_mul] at h ht
      exact hne h ht
    rw [largest_pow_mul hq hp hj,max_eq_left_iff] at ht
    have hlt : largest r < q := by
      by_cases h1 : 1 < r
      · exact lt_of_le_of_ne ht (hne h1)
      have h2 : r = 1 := by omega
      simpa [h2,largest] using hq.pos
    have hl : j ≤ M := ((Nat.lt_pow_self (n := j) hq.one_lt).le.trans
      (Nat.le_of_dvd (Nat.mul_pos (pow_pos hq.pos j) hp) (dvd_mul_right ..))).trans hm
    exact ⟨hlt,⟨hj,hl⟩,hm⟩
  · rintro ⟨hr',⟨hj,_⟩,hm⟩
    exact ⟨(Nat.one_lt_pow hj.ne' hq.one_lt).trans_le (Nat.le_of_dvd
      (Nat.mul_pos (pow_pos hq.pos j) hp) (dvd_mul_right ..)),hm,
      (largest_pow_mul hq hp hj).trans (max_eq_left hr'.le)⟩

theorem W_flat {M q r : ℕ} (hq : q.Prime) (hr : r ∈ rests M q)
    (C : Shape → ℕ → ℝ) : W M q C flat r = I r / r * Acoef M q C r := by
  have he : js flat M q r = exps M q r := by
    ext j
    rw [flat_exps hq (mem_filter.mp hr).1,and_iff_right hr]
  have ha : flat.alpha q = 1 := by simp [Shape.alpha,flat]
  have hb : flat.beta q = 1 := by simp [Shape.beta,flat]
  rw [W,Acoef,he,ha,hb,one_mul,one_mul,show flat.t = 1 by rfl,Nat.cast_one,mul_sum,mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem W_flat_zero {M q r : ℕ} (hq : q.Prime) (hr : r ∈ lows M q)
    (hn : r ∉ rests M q) (C : Shape → ℕ → ℝ) : W M q C flat r = 0 := by
  have he : js flat M q r = ∅ := eq_empty_iff_forall_notMem.mpr
    fun _ h => hn ((flat_exps hq hr).mp h).1
  rw [W,he,sum_empty,mul_zero]

theorem Gamma_flat (q r s : ℕ) :
    Gamma flat flat q r s = (r.gcd s : ℝ) / I (r.gcd s) := by
  simp [Gamma,minGcd,leftCoef,rightCoef,Shape.ablow,Shape.alpha,Shape.beta,Shape.t,flat]

theorem E6_kernel {M q r s : ℕ} (hq : q.Prime) (hr : r ∈ rests M q)
    (hs : s ∈ rests M q) (C : Shape → ℕ → ℝ) :
    Gamma flat flat q r s * W M q C flat r * W M q C flat s =
      I (r.lcm s) / (r.lcm s : ℝ) * Acoef M q C r * Acoef M q C s := by
  have hp := odd_pos (mem_lows.mp (mem_filter.mp hr).1).1
  have ht := odd_pos (mem_lows.mp (mem_filter.mp hs).1).1
  have hd : 0 < (r.gcd s : ℝ) := Nat.cast_pos.mpr (Nat.gcd_pos_of_pos_left _ hp)
  have he : (r.lcm s : ℝ) = (r:ℝ)*s / (r.gcd s : ℝ) := by
    rw [eq_div_iff hd.ne',mul_comm]
    exact_mod_cast Nat.gcd_mul_lcm r s
  rw [W_flat hq hr,W_flat hq hs,Gamma_flat,I_lcm hp.ne' ht.ne',he,div_div_eq_mul_div]
  ring

def scalar (M : ℕ) (C : Shape → ℕ → ℝ) :=
  ∑ q ∈ heads M, κ (schedC q) * ∑ r ∈ rests M q, ∑ s ∈ rests M q,
    I (r.lcm s) / (r.lcm s : ℝ) * Acoef M q C r * Acoef M q C s

theorem scalar_pair {M q : ℕ} (hq : q.Prime) (C : Shape → ℕ → ℝ) :
    pairCost M q C flat flat = ∑ r ∈ rests M q, ∑ s ∈ rests M q,
      I (r.lcm s) / (r.lcm s : ℝ) * Acoef M q C r * Acoef M q C s := by
  rw [pairCost]
  have hh : rests M q ⊆ lows M q := filter_subset ..
  rw [← sum_subset hh (fun r hr hn => by simp [W_flat_zero hq hr hn])]
  refine sum_congr rfl fun r hr => ?_
  rw [← sum_subset hh (fun s hs hn => by simp [W_flat_zero hq hs hn])]
  exact sum_congr rfl fun s hs => E6_kernel hq hr hs C

def squareCells (M : ℕ) := (cells M).filter (fun A => A.h = A.g)

theorem shape_flat_iff (A : Grid) : A.shape = flat ↔ A.h = A.g := by
  constructor
  · intro h
    rw [← shape_mul_h,← shape_mul_g,h]
    rfl
  · intro h
    exact (A.shape_unique (s := flat) (n := A.g) flat_reduced.2.2
      (by simpa [flat]) (by simp [flat])).1

theorem E6_finite (M : ℕ) (c : Grid → ℝ) :
    scalar M (count c) = cellBill (squareCells M) c := by
  rw [scalar,cellBill_rows (show squareCells M ⊆ cells M from filter_subset ..)]
  apply sum_congr rfl
  intro q hq
  have he : band M q flat = row (squareCells M) q := by
    ext A
    simp only [mem_band,mem_row,squareCells,mem_filter,shape_flat_iff]
    tauto
  rw [← scalar_pair (mem_heads.mp hq).1,pairCost_eq flat_reduced flat_reduced hq,he]

theorem E6_panel {V : Panel} {M : ℕ} (hv : ∀ p ∈ V, p.grid.D ≤ M)
    (hs : ∀ p ∈ V, p.h = p.g) :
    scalar M (count (multiplicity V)) = tailBill V := by
  rw [E6_finite,tailBill_pairs]
  have h : ∀ p ∈ V, p.grid ∈ squareCells M := fun p hp =>
    mem_filter.mpr ⟨mem_cells.mpr ⟨p.valid,hv p hp⟩,hs p hp⟩
  exact (group_pairs h Grid.edge).symm

theorem E6 {L : ℕ} {b : ℝ} (ht : TailBound L b) (M : ℕ) :
    scalar M (count (E1 L)) < b := by
  rw [E6_finite]
  exact ht.cells_lt (fun _ ha => (mem_cells.mp (mem_filter.mp ha).1).1)

end AC.Ratio
