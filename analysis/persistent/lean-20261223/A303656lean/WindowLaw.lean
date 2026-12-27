module

public import A303656lean.Rectangles

/-! Empirical laws of powers on the inner rectangles, including the
preperiod at primes dividing a base. Products are proved by finite sums,
so the same convergence applies to two independent exponent pairs. -/

@[expose] public noncomputable section

namespace AC.Window

open Filter Topology Finset Limit Local Quad
open scoped Classical

variable {α β γ δ U V : Type*}

def mean (s : Finset α) (f : α → ℝ) : ℝ := (∑ x ∈ s, f x)/s.card

theorem mean_prod (s : Finset α) (t : Finset β) (f : α × β → ℝ) :
    mean (s ×ˢ t) f = mean s (fun i => mean t (fun j => f (i,j))) := by
  simp only [mean,sum_product,card_product,Nat.cast_mul,← sum_div_by,div_div]
  rw [mul_comm ((t.card):ℝ)]

theorem mix [Fintype U] (s : Finset α) (u : α → U) (f : U → ℝ) :
    mean s (fun x => f (u x)) =
      ∑ c, mean s (fun x => bit (u x = c)) * f c := by
  simp only [mean,div_mul_eq_mul_div,← sum_div_by,sum_mul]
  rw [sum_comm (s := univ)]
  apply congrArg (· / (s.card:ℝ))
  apply sum_congr rfl
  intro x _
  simp [bit]

def Matches [Fintype β] (s : ℕ → Finset α) (u : α → U) (v : β → U) : Prop :=
  ∀ f : U → ℝ, Tendsto (fun X => mean (s X) (fun a => f (u a))) atTop
    (𝓝 (avg (fun b => f (v b))))

theorem Matches.map [Fintype β] {s : ℕ → Finset α} {u : α → U} {v : β → U}
    (h : Matches s u v) (f : U → V) :
    Matches s (fun a => f (u a)) (fun b => f (v b)) :=
  fun g => h (fun z => g (f z))

theorem Matches.prod [Fintype β] [Fintype δ] [Fintype U]
    {s : ℕ → Finset α} {t : ℕ → Finset γ} {u : α → U} {v : β → U}
    {u' : γ → V} {v' : δ → V} (h : Matches s u v) (k : Matches t u' v') :
    Matches (fun X => s X ×ˢ t X) (fun a => (u a.1,u' a.2)) (fun b : β × δ => (v b.1,v' b.2)) := by
  intro f
  have ht := tendsto_finsetSum (univ : Finset U) (fun c _ =>
    (h (fun z => bit (z=c))).mul (k (fun z => f (c,z))))
  rw [avg_prod]
  change Tendsto _ _ (𝓝 (mean univ (fun b => avg (fun d => f (v b,v' d)))))
  rw [mix univ v (fun c => avg (fun d => f (c,v' d)))]
  refine ht.congr fun X => ?_
  rw [mean_prod]
  exact (mix (s X) u (fun c => mean (t X) (fun d => f (c,u' d)))).symm

theorem periodic_mean (q : ℕ+) (g : ZMod q.val → ℝ) (f : ℕ → ℝ)
    (N : ℕ) (he : ∀ n ≥ N, f n = g n) :
    Tendsto (fun n => mean (range n) f) atTop (𝓝 (avg g)) := by
  let d := ∑ k ∈ range N, (f k - g k)
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨M,hM⟩ := exists_nat_gt ((|d| + bound q g)/ε)
  refine ⟨M+N+1,fun n hn => ?_⟩
  have hv : ∑ k ∈ range n, (f k - g k) = d := by
    rw [← sum_range_add_sum_Ico (fun k : ℕ => f k - g k) (by omega : N ≤ n)]
    rw [sum_eq_zero (s := Ico N n) (fun k hk => sub_eq_zero.mpr (he _ (mem_Ico.mp hk).1)),
      add_zero]
  have hb : |(∑ k ∈ range n, f k) - n*avg g| ≤ |d| + bound q g := by
    rw [sum_sub_distrib] at hv
    rw [show (∑ k ∈ range n, f k) - n*avg g = d + deviation q g n by
      rw [← hv,deviation]; ring]
    exact (abs_add_le ..).trans (add_le_add le_rfl (dev_le q g n))
  have hp : 0 < (n:ℝ) := Nat.cast_pos.mpr (by omega)
  rw [Real.dist_eq,mean,card_range,div_sub' hp.ne',abs_div,abs_of_pos hp,div_lt_iff₀ hp]
  have hu := (div_lt_iff₀ hε).mp (hM.trans_le (Nat.cast_le.mpr (by omega : M ≤ n)))
  exact hb.trans_lt (by linarith)

theorem powers (q : ℕ+) {b : ℕ} (hb : 1 < b) :
    Matches (fun X => range (width b X)) (fun i => (b:ZMod q.val)^i)
      (fun i : ZMod (axis q.val b) => powerAt q b i.val) := by
  intro f
  refine (periodic_mean (period q b) (fun i => f (powerAt q b i.val))
    (fun i => f ((b:ZMod q.val)^i)) q.val ?_).comp (width_top hb)
  intro i hi
  rw [← powerAt_eventual _ _ _ hi]
  apply congrArg f
  apply powerAt_congr
  exact (ZMod.natCast_eq_natCast_iff ..).mp (ZMod.natCast_zmod_val _).symm

theorem shifts (q : ℕ+) :
    Matches box (fun t => (shift t : ZMod q.val)) (shiftAt q) := by
  have h := Matches.map (Matches.prod (powers q (by decide : 1 < 3)) (powers q (by decide : 1 < 5)))
    (fun z => z.1 + z.2)
  simp only [shift,Nat.cast_add,Nat.cast_pow,Nat.cast_ofNat] at h ⊢
  exact h

theorem first_box (q : ℕ+) (a : ZMod q.val) :
    Tendsto (fun X => mean (box X) (fun t =>
      Real.pi * beta (a - (shift t:ZMod q.val)) / q.val)) atTop (𝓝 (residue q a/q.val)) := by
  have h := shifts q (fun z => Real.pi * beta (a-z) / q.val)
  rw [avg_div,avg_mul,← f_shift] at h
  exact h

theorem kernel_box (q : ℕ+) :
    Tendsto (fun X => mean (box X ×ˢ box X) (fun t =>
      Real.pi^2 * kernel q (shift t.1) (shift t.2))) atTop (𝓝 (second q)) := by
  have h := (Matches.prod (shifts q) (shifts q)) (fun z => Real.pi^2 * kernel q z.1 z.2)
  rw [avg_mul,avg_prod,← V16] at h
  exact h

end AC.Window
