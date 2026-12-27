module

public import A303656lean.ScheduleC
public import A303656lean.Grouping

/-! D-CRIT §10. All rounds use the same ambient grid, targets and schedule.
The subpanel price uses no primes from the complementary panel. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

theorem alpha_split (M : Grid) (c : Parity) (O V : Panel) (z : Targets)
    (k : M.Ix) (x : M.States) :
    alpha (rounds M c (O ∪ V) z) k x ≤
      alpha (rounds M c O z) k x + alpha (rounds M c V z) k x := by
  unfold alpha
  rw [← avg_add]
  apply avg_mono
  intro y
  let t := Function.update x k y
  by_cases ht : rounds M c (O ∪ V) z k t
  · rw [bit_of ht]
    obtain ⟨p,hp,he⟩ := ht
    obtain ⟨hu,htop⟩ := mem_round.mp hp
    rcases mem_union.mp hu with ho|hv
    · have hh : rounds M c O z k t := ⟨p,mem_round.mpr ⟨ho,htop⟩,he⟩
      rw [bit_of hh]
      exact le_add_of_nonneg_right (bit_nonneg _)
    · have hh : rounds M c V z k t := ⟨p,mem_round.mpr ⟨hv,htop⟩,he⟩
      rw [bit_of hh]
      exact le_add_of_nonneg_left (bit_nonneg _)
  · rw [bit_not_of ht]
    exact add_nonneg (bit_nonneg _) (bit_nonneg _)

variable {M : Grid} {δ : ℕ → ℝ} {O V : Panel}

theorem subpanel_period {B : M.Ix → M.States → Prop} (hb : Adapted B)
    (hd : Schedule (onGrid M δ)) (h : (ambient V).Fits M) (c : Parity) (z : Targets) :
    secondBill B (onGrid M δ) (alpha (rounds M c V z)) ≤ bill V δ periodWeight :=
  subpanel_bound h c z hd (fun p _ => p.weight_bound c) hb

/-- (12) holds for certified bounds on the two subfamilies under the full history. -/
theorem extension12 (c : Parity) (z : Targets) (O V : Panel)
    (hd : Schedule (onGrid M δ)) {u v : ℝ}
    (ho : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c O z)) ≤ u)
    (hn : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c V z)) ≤ v) :
    secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c (O ∪ V) z)) ≤
      (√u + √v)^2 := by
  exact grouped_second hd (alpha_split M c O V z) ho hn

theorem extension12_period (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) :
    secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c (O ∪ V) z)) ≤
      (√(bill O δ periodWeight) + √(bill V δ periodWeight))^2 := by
  have hb := rounds_adapted h c z
  exact extension12 c z O V hd
    (subpanel_period hb hd ((ambient_mono subset_union_left).trans h) c z)
    (subpanel_period hb hd ((ambient_mono subset_union_right).trans h) c z)

def oldCharge (M : Grid) (c : Parity) (z : Targets) (O V : Panel) (δ : ℕ → ℝ) (l : ℝ) :=
  reserve (rounds M c (O ∪ V) z) (onGrid M δ) l (alpha (rounds M c O z))

theorem oldCharge_bound (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) {l : ℝ} (hl : 0 < l) :
    oldCharge M c z O V δ l ≤ bill O δ periodWeight / l := by
  have hb := rounds_adapted h c z
  exact (reserve_le _ hd hl _).trans (div_le_div_of_nonneg_right
    (subpanel_period hb hd ((ambient_mono subset_union_left).trans h) c z) hl.le)

/-- (14) with an arbitrary certified upper bound for the new second moment. -/
theorem extension14 (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) {l K v : ℝ} (hl : l < 1)
    (ho : oldCharge M c z O V δ l ≤ K)
    (hn : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c V z)) ≤ v) :
    let B := rounds M c (O ∪ V) z
    ∑ k, mass B (onGrid M δ) (through k) (B k) ≤ K + v / (1-l) := by
  exact grouped_mass (rounds_adapted h c z) hd hl (alpha_split M c O V z) ho hn

theorem extension_avoid (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) {l K : ℝ} (hl : l < 1)
    (ho : oldCharge M c z O V δ l ≤ K)
    (hcost : K + bill V δ periodWeight / (1-l) < 1) :
    Avoids c (O ∪ V) z := by
  have hb := rounds_adapted h c z
  have hv := subpanel_period hb hd ((ambient_mono subset_union_right).trans h) c z
  obtain ⟨x,hx⟩ := exists_of_mass hb hd ((extension14 c z h hd hl ho hv).trans_lt hcost)
  exact avoids_of_state h (c := c) (z := z) (x := x) hx

/-- The finite implication behind the last conditional of §10, with the
numerical inputs made explicit. -/
theorem extension44 (c : Parity) (z : Targets) (O V : Panel)
    (ho : oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000)
    (hn : tailBill V < 44/1000) : Avoids c (O ∪ V) z := by
  refine extension_avoid c z (fits_self _) (valid_on validC _) (by norm_num) ho ?_
  change 798137/1000000 + tailBill V / (1-78/100) < 1
  exact (add_lt_add_right (div_lt_div_of_pos_right hn
    (by norm_num : (0 : ℝ) < 1 - 78/100)) _).trans (by norm_num)

def afterCut (L : ℕ) (U : Panel) := U.filter fun p => L < p.val

theorem beyond_cut (L : ℕ) (U : Panel) : Beyond L (afterCut L U) :=
  fun _ hp => (mem_filter.mp hp).2

theorem extend_cut (L : ℕ) (U : Panel) : U ⊆ initial L ∪ afterCut L U := by
  intro p hp
  exact mem_union.mpr ((le_or_gt p.val L).imp mem_initial.mpr
    (fun h => mem_filter.mpr ⟨hp,h⟩))

/-- Quantification over any requested family of finite panels. The old certificate
is required for all full histories encountered in that family. -/
theorem from_tail (L : ℕ) (family : Panel → Prop)
    (old : ∀ U, family U → ∀ c z, let O := initial L; let V := afterCut L U
      oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000)
    (tail : ∀ U, family U → tailBill (afterCut L U) < 44/1000) :
    ∀ c U z, family U → Avoids c U z := by
  intro c U z hu
  exact (extension44 c z _ _ (old U hu c z) (tail U hu)).restrict (extend_cut L U)

def OldCertificate : Prop :=
  ∀ V, Beyond (10^7) V → ∀ c z, let O := initial (10^7)
    oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000

theorem tail_implies_N (old : OldCertificate) (tail : TailCondition) : NoCover := by
  intro c U z
  exact from_tail (10^7) (fun _ => True)
    (fun S _ => old _ (beyond_cut _ S)) (fun S _ => tail _ (beyond_cut _ S)) c U z trivial

end AC
