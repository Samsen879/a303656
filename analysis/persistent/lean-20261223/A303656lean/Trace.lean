module

public import A303656lean.Primary

/-! Actual slices, not arbitrary sections of the reduction map. -/

@[expose] public noncomputable section

namespace AC.Grid

open Finset Function
open scoped Classical

variable {A B M : Grid}

def Fits.event (h : A.Fits M) (F : A.Torus → Prop) (x : M.States) : Prop :=
  F (h.read x)

def Fits.tau (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) : M.States → ℝ :=
  fracAt k (h.event F)

theorem Fits.event_avg (h : A.Fits M) (F : A.Torus → Prop) :
    avg (fun x => bit (h.event F x)) = avg (fun t => bit (F t)) :=
  avg_quotient h.read h.read_surj (fun t => bit (F t))

theorem Fits.trace_avg (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) :
    avg (h.tau k F) = avg (fun t => bit (F t)) :=
  (avg_frac k (h.event F)).trans (h.event_avg F)

theorem Fits.trace_eq (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) (x : M.States) :
    h.tau k F x = bMean (A.low_fits k.val).proj F ((A.low_fits k.val).proj (h.read x)) := by
  refine one_sample (G := M.block) k h.read (A.low_fits k.val).proj (A.low_fits k.val).proj_surj
    (fun _ _ e => h.low_agree e) ?_ F x
  intro t ht
  obtain ⟨y, rfl⟩ := h.read_surj t
  exact ⟨y k, h.replace (k := k) 0 y (by rw [map_zero, map_zero, ht])⟩

/-- Formula (1) with the count in the original, possibly smaller, torus. -/
theorem Fits.trace_count (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) (x : M.States) :
    h.tau k F x = (hits (A.low_fits k.val).proj F ((A.low_fits k.val).proj (h.read x)) : ℝ)
      / (A.primary k.val).size := by
  rw [h.trace_eq, low_fraction]

theorem Fits.trace_le (h : A.Fits M) (k : M.Ix) {F : A.Torus → Prop}
    (hf : Matching F) (x : M.States) :
    h.tau k F x ≤ 1 / ((A.primary k.val).H : ℝ) := by
  rw [h.trace_eq, ← quotientH_low]
  exact grid_bMean_le _ hf _

def lower (A : Grid) (k : ℕ) : Finset ℕ := A.primes.filter (· < k)

def coords (M A : Grid) (k : M.Ix) : Finset M.Ix :=
  univ.filter (fun j => j.val ∈ A.lower k.val)

@[simp] theorem mem_coords {k j : M.Ix} :
    j ∈ M.coords A k ↔ j.val ∈ A.primes ∧ j.val < k.val := by simp [coords, lower]

theorem coords_subset (M A : Grid) (k : M.Ix) : M.coords A k ⊆ past k :=
  fun _ h => mem_past.mpr (mem_coords.mp h).2

theorem Fits.event_dep (h : A.Fits M) (k : M.Ix) (ht : A.top = k.val) (F : A.Torus → Prop) :
    DependsOn (h.event F) {i | i ≤ k} := by
  intro x y he
  apply congrArg F
  apply h.read_agree
  intro j hj
  exact he j (show j.val ≤ k.val from (le_top hj).trans_eq ht)

theorem Fits.trace_dep (h : A.Fits M) (k : M.Ix) (ht : A.top = k.val) (F : A.Torus → Prop) :
    DependsOn (h.tau k F) (↑(M.coords A k) : Set M.Ix) := by
  intro x y he
  rw [h.trace_eq, h.trace_eq, Fits.proj_read, Fits.proj_read]
  apply congrArg (bMean _ F)
  apply Fits.read_agree
  intro j hj
  have hm := (A.low_fits k.val).primes_subset hj
  have hn : j.val ≠ k.val := fun e => A.low_not_mem (index_prime k) (e ▸ hj)
  exact he j (mem_coords.mpr ⟨hm, lt_of_le_of_ne ((le_top hm).trans_eq ht) hn⟩)

/-- The two gcd moduli in (7). -/
def shared (A B : Grid) (k : ℕ) := (A.low k).common (B.low k)

theorem shared_left (A B : Grid) (k : ℕ) : (A.shared B k).Fits A :=
  ((A.low k).common_left (B.low k)).trans (A.low_fits k)

theorem shared_right (A B : Grid) (k : ℕ) : (A.shared B k).Fits B :=
  ((A.low k).common_right (B.low k)).trans (B.low_fits k)

theorem shared_agree (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) {x y : M.States}
    (he : AgreeOff k x y) :
    (A.shared_left B k.val).proj (ha.read x) =
      (A.shared_right B k.val).proj (hb.read y) := by
  rw [Fits.proj_read, Fits.proj_read]
  apply Fits.read_agree
  intro j hj
  have hj' := ((A.low k.val).common_left (B.low k.val)).primes_subset hj
  exact he j (fun e => A.low_not_mem (index_prime k) (e ▸ hj'))

theorem shared_lift (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) (s : A.Torus) (t : B.Torus)
    (he : (A.shared_left B k.val).proj s = (A.shared_right B k.val).proj t) :
    ∃ x y : M.States, AgreeOff k x y ∧ ha.read x = s ∧ hb.read y = t := by
  let a := A.low_fits k.val
  let b := B.low_fits k.val
  have hcommon : ((A.low k.val).common_left (B.low k.val)).proj (a.proj s) =
      ((A.low k.val).common_right (B.low k.val)).proj (b.proj t) := by
    rw [Fits.proj_comp, Fits.proj_comp]
    exact he
  obtain ⟨z, hz, hz'⟩ := lift_pair (a.trans ha) (b.trans hb) (a.proj s) (b.proj t) hcommon
  obtain ⟨u, rfl⟩ := ha.read_surj s
  obtain ⟨v, rfl⟩ := hb.read_surj t
  refine ⟨update (M.crt z) k (u k), update (M.crt z) k (v k), ?_, ?_, ?_⟩
  · intro j hj
    rw [update_of_ne hj, update_of_ne hj]
  · apply ha.replace
    rw [Fits.proj_read, Fits.read_crt]
    exact hz
  · apply hb.replace
    rw [Fits.proj_read, Fits.read_crt]
    exact hz'

theorem pair_mean (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix)
    (F : A.Torus → Prop) (F' : B.Torus → Prop) :
    avg (fun x => ha.tau k F x * hb.tau k F' x) =
      avg (fun u => bMean (A.shared_left B k.val).proj F u *
        bMean (A.shared_right B k.val).proj F' u) := by
  exact pair_samples (G := M.block) k ha.read hb.read _ _
    (A.shared_left B k.val).proj_surj (fun _ _ e => shared_agree ha hb k e)
    (shared_lift ha hb k) F F'

/-- D-CRIT (7). The two averages are over a common old state and the gcd torus,
respectively. No matching assumption is necessary for this equality. -/
theorem pair_identity (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix)
    (F : A.Torus → Prop) (F' : B.Torus → Prop) :
    avg (fun x => ha.tau k F x * hb.tau k F' x) =
      (1 / ((A.shared B k.val).size : ℝ)) * ∑ u, bMean (A.shared_left B k.val).proj F u *
        bMean (A.shared_right B k.val).proj F' u ∧
    avg (fun x => ha.tau k F x * hb.tau k F' x) =
      ((A.shared B k.val).size : ℝ) / ((A.size : ℝ) * B.size) *
        ∑ u, (hits (A.shared_left B k.val).proj F u : ℝ) *
          hits (A.shared_right B k.val).proj F' u := by
  rw [pair_mean ha hb, one_div_mul_eq_div]
  constructor
  · rw [avg, card_torus]
  · have e := pair_count (A.shared_left B k.val).proj (A.shared_right B k.val).proj F F'
    rw [card_torus, card_torus, card_torus] at e
    exact e

def C (A B : Grid) (k : ℕ) (w w' : ℝ) : ℝ :=
  pairCap (A.shared B k).size (A.quotientH (A.shared B k)) (B.quotientH (A.shared B k)) w w'

/-- D-CRIT (8). The inputs w and w' need only bound the two target masses. -/
theorem pair_le (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix)
    {F : A.Torus → Prop} {F' : B.Torus → Prop} (hf : Matching F) (hf' : Matching F')
    {w w' : ℝ} (hw : avg (fun x => bit (F x)) ≤ w)
    (hw' : avg (fun x => bit (F' x)) ≤ w') :
    avg (fun x => ha.tau k F x * hb.tau k F' x) ≤ A.C B k.val w w' := by
  rw [pair_mean ha hb, C, ← card_torus (A.shared B k.val)]
  exact bMean_pair_bound _ _ _ _ (Nat.cast_nonneg _) (Nat.cast_nonneg _) hw hw'
    (grid_bMean_le (A.shared_left B k.val) hf)
    (grid_bMean_le (A.shared_right B k.val) hf')

end AC.Grid
