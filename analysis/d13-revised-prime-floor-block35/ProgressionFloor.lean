import FactorRoute

namespace D13PrimeFloor

open RouteKernel ReceiptFold

def segment (m a step lo len : Nat) : Nat :=
  exactProduct ((List.range' lo len).map (fun i => a+step*i)) %m

/-- Modulus-sized reductions between segments, with full exact products inside them. -/
def segmentedProduct (m a step : Nat) : Nat → List Nat → Nat
  | _, [] => 1%m
  | lo, len::rest =>
    (segment m a step lo len * segmentedProduct m a step (lo+len) rest)%m

def checkInterval (m a step n : Nat) (lengths : List Nat) (inverse : Nat) : Bool :=
  decide (1 < m ∧ inverse < m) && (lengths.sum == n) &&
    (segmentedProduct m a step 0 lengths*inverse)%m == 1

private theorem divisor_in_segment {m a step lo len k d : Nat}
    (hM : d∣m) (hLo : lo ≤ k) (hHi : k < lo+len) (hTerm : d∣a+step*k) :
    d∣segment m a step lo len := by
  exact (Nat.dvd_mod_iff hM).mpr
    (dvd_exactProduct_of_mem (List.mem_map_of_mem (List.mem_range'_1.mpr ⟨hLo,hHi⟩)) hTerm)

private theorem divisor_in_partition {m a step lo k d : Nat} {lengths : List Nat}
    (hM : d∣m) (hLo : lo ≤ k) (hHi : k < lo+lengths.sum) (hTerm : d∣a+step*k) :
    d∣segmentedProduct m a step lo lengths := by
  induction lengths generalizing lo with
  | nil => simp only [List.sum_nil, Nat.add_zero] at hHi; omega
  | cons len rest ih =>
    apply (Nat.dvd_mod_iff hM).mpr
    by_cases h : k < lo+len
    · exact Nat.dvd_mul_right_of_dvd (divisor_in_segment hM hLo h hTerm) _
    · simp only [List.sum_cons] at hHi
      exact Nat.dvd_mul_left_of_dvd (ih (lo := lo+len) (by omega) (by omega)) _

/-- No common divisor above one occurs anywhere in the checked index interval. -/
theorem interval_sound {m a step n k d inverse : Nat} {lengths : List Nat}
    (ok : checkInterval m a step n lengths inverse = true) (hk : k < n)
    (hM : d∣m) (hTerm : d∣a+step*k) : d=1 := by
  simp only [checkInterval,Bool.and_eq_true_iff,decide_eq_true_eq,beq_iff_eq] at ok
  have hLen := ok.1.2
  have hD : d∣segmentedProduct m a step 0 lengths :=
    divisor_in_partition hM (Nat.zero_le k) (by simpa only [Nat.zero_add,hLen] using hk) hTerm
  have hOne := (Nat.dvd_mod_iff hM).mpr (Nat.dvd_mul_right_of_dvd hD inverse)
  rw [ok.2] at hOne
  exact Nat.dvd_one.mp hOne

/-- Convert exact values in the residue class into indices in a checked interval. -/
theorem index_of_residue {lo hi step p n : Nat}
    (hm : 1 < step) (hLo : lo ≤ p) (hHi : p ≤ hi)
    (hRes : p%step=1%step) (hEnd : hi < orderFloor lo step+step*n) :
    ∃ k<n, p=orderFloor lo step+step*k := by
  have hFloor := D13FactorRoute.orderFloor_le_of_residue hm hLo hRes
  have hFloorRes : orderFloor lo step%step=1%step := by
    exact Nat.add_mul_mod_self_left 1 step _
  have hDiv := Nat.dvd_of_mod_eq_zero
    (Nat.sub_mod_eq_zero_of_mod_eq (hRes.trans hFloorRes.symm))
  obtain ⟨k,hk⟩ := hDiv
  have hp : p=orderFloor lo step+step*k := by
    calc
      p = orderFloor lo step+(p-orderFloor lo step) := (Nat.add_sub_of_le hFloor).symm
      _ = _ := by rw [hk]
  refine ⟨k,?_,hp⟩
  by_cases h : k<n
  · exact h
  · have hMul := Nat.mul_le_mul_left step (Nat.le_of_not_gt h)
    omega

theorem exclude_residue_interval {m lo hi step p n inverse : Nat} {lengths : List Nat}
    (hm : 1 < step) (hLo : lo ≤ p) (hHi : p ≤ hi)
    (hRes : p%step = 1%step) (hEnd : hi < orderFloor lo step+step*n)
    (hCert : checkInterval m (orderFloor lo step) step n lengths inverse = true)
    (hDiv : p∣m) : p=1 := by
  obtain ⟨k,hk,hValue⟩ := index_of_residue hm hLo hHi hRes hEnd
  exact interval_sound hCert hk hDiv (hValue ▸ Nat.dvd_refl p)

/-- Each chunk starts at the previous exact endpoint. Keeping its unit proof
separate bounds kernel memory without changing the certified interval. -/
inductive UnitCover (m a step : Nat) : Nat → Nat → Prop
  | done (lo : Nat) : UnitCover m a step lo lo
  | chunk {lo len stop inverse : Nat}
      (ok : checkInterval m (a+step*lo) step len [len] inverse = true)
      (tail : UnitCover m a step (lo+len) stop) : UnitCover m a step lo stop

theorem unitCover_sound {m a step lo stop k d : Nat}
    (cover : UnitCover m a step lo stop) (hLo : lo ≤ k) (hHi : k < stop)
    (hM : d∣m) (hTerm : d∣a+step*k) : d=1 := by
  induction cover with
  | done lo => omega
  | @chunk lo len stop inverse ok tail ih =>
    by_cases hk : k < lo+len
    · have hOffset : k-lo < len := by omega
      have hValue : a+step*lo+step*(k-lo) = a+step*k := by
        rw [Nat.add_assoc, ← Nat.mul_add, Nat.add_sub_of_le hLo]
      exact interval_sound ok hOffset hM (by rwa [hValue])
    · exact ih (Nat.le_of_not_gt hk) hHi

theorem exclude_covered_residue {m lo hi step p n : Nat}
    (hm : 1 < step) (hLo : lo ≤ p) (hHi : p ≤ hi)
    (hRes : p%step = 1%step) (hEnd : hi < orderFloor lo step+step*n)
    (cover : UnitCover m (orderFloor lo step) step 0 n) (hDiv : p∣m) : p=1 := by
  obtain ⟨k,hk,hValue⟩ := index_of_residue hm hLo hHi hRes hEnd
  exact unitCover_sound cover (Nat.zero_le _) hk hDiv (hValue ▸ Nat.dvd_refl p)

end D13PrimeFloor
