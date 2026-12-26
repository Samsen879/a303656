module

public import A303656lean.Criterion

/-! Keep the true suprema of the traces, including when the adaptive history
contains events from primes outside the subpanel. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

def Phi (M : Grid) (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ) (k : M.Ix) :=
  phi (onGrid M δ) (roundAt IP.grid V k.val) (fun p => M.coords p.grid k)
    (fun p => fracAt k (pulled M IP.grid (fibres c z) p)) (fun p => p.weight c)

theorem second_le_Phi {M : Grid} {V : Panel} (hf : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {B : M.Ix → M.States → Prop} (hb : Adapted B) (k : M.Ix) :
    E B (onGrid M δ) (past k) (fun x => alpha (rounds M c V z) k x ^ 2) ≤
      Phi M c V z δ k := by
  refine second_le_phi hb hd (past k) _ _ _ _ _ (fun _ _ => coords_subset ..) ?_
    (fun _ _ x => frac_nonneg _ _ x) ?_ (alpha_nonneg _ k) (frac_union k _ _)
  · intro p hp
    obtain ⟨hv,ht⟩ := mem_round.mp hp
    have f := ambient_minimal.mp hf p hv
    rw [pulled_eq f]
    exact f.trace_dep k ht _
  · intro p hp
    have f := ambient_minimal.mp hf p (mem_round.mp hp).1
    rw [avg_frac, pulled_eq f, Fits.event_avg]
    exact p.omega_le c (z p)

theorem Phi_le_Psi {M : Grid} {V : Panel} (hf : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {W : IP → ℝ} (hw : ∀ p ∈ V, p.weight c ≤ W p) (k : M.Ix) :
    Phi M c V z δ k ≤ Psi IP.grid V δ W k.val := by
  have hfit := ambient_minimal.mp hf
  rw [← psi_onGrid hfit]
  refine phi_le_psi hd _ _ _ _ _ _ _ (fun _ _ x => frac_nonneg _ _ x) ?_ ?_ ?_
  · intro p hp
    have ho : 0 ≤ p.omega c (z p) := avg_nonneg fun _ => bit_nonneg _
    exact ⟨ho.trans (p.omega_le c _), hw p (mem_round.mp hp).1⟩
  · intro p hp
    have f := hfit p (mem_round.mp hp).1
    rw [pulled_eq f]
    exact f.trace_le k (p.fibre_matching c _)
  · intro p hp q hq _
    have hp' := (mem_round.mp hp).1
    have hq' := (mem_round.mp hq).1
    rw [pulled_eq (hfit p hp'), pulled_eq (hfit q hq')]
    exact pair_le (hfit p hp') (hfit q hq') k (p.fibre_matching c _) (q.fibre_matching c _)
      ((p.omega_le c _).trans (hw p hp')) ((q.omega_le c _).trans (hw q hq'))

theorem dcrit_phi (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ))
    (h : (∑ k : (ambient V).Ix,
      Phi (ambient V) c V z δ k / (4 * δ k.val * (1 - δ k.val))) < 1) :
    Avoids c V z := by
  have hf := fits_self (ambient V)
  have hb := rounds_adapted hf c z
  have he := exists_uncovered hb hd (lt_of_le_of_lt (sum_le_sum fun k _ =>
    div_le_div_of_nonneg_right (second_le_Phi hf c z hd hb k)
      (cost_pos (hd k).1 (hd k).2).le) h)
  obtain ⟨x,hx⟩ := he
  exact avoids_of_state hf (x := x) (c := c) (z := z) hx

end AC
