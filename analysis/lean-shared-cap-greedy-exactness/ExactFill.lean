import GreedyFill

namespace SharedCap

theorem threshold_profile_congr {xs ys : List Row} (h : profile xs = profile ys) (Q t : Rat) :
    thresholdBound xs Q t = thresholdBound ys Q t := by
  have he := congrArg (fun ps : List (Rat × Rat) =>
    (ps.map (fun p => max (p.1 - t) 0 * p.2)).sum) h
  simp only [profile, List.map_map] at he
  exact congrArg (fun x => t * Q + x) he

/-- The allocation and threshold returned by greedy filling make the bound exact. -/
theorem greedy_tight (rows : List Row) (Q : Rat) (h : ProfileValid rows)
    (hs : rows.Pairwise (fun a b => b.loss ≤ a.loss)) (hQ : 0 ≤ Q) :
    totalLoss (greedy rows Q).rows = thresholdBound rows Q (greedy rows Q).threshold := by
  induction rows generalizing Q with
  | nil =>
    change (0 : Rat) = 0 * Q + 0
    rw [Rat.zero_mul, Rat.zero_add]
  | cons r rs ih =>
    have hr := h r List.mem_cons_self
    have ht : ProfileValid rs := fun a ha => h a (List.mem_cons_of_mem r ha)
    obtain ⟨hroot, hsorted⟩ := List.pairwise_cons.mp hs
    by_cases hc : Q ≤ r.cap
    · have hz : totalExcess (r :: rs) r.loss = 0 := by
        apply total_excess_zero
        intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact Rat.le_refl
        · exact hroot a ha
      rw [greedy, if_pos hc]
      change r.loss * Q + totalLoss (zeroMasses rs) = r.loss * Q + totalExcess (r :: rs) r.loss
      rw [(zero_mass_totals rs).2, hz]
    · have hrem : 0 ≤ Q - r.cap := by grind
      let t := (greedy rs (Q - r.cap)).threshold
      have hhead : t ≤ r.loss := by
        rcases threshold_origin rs (Q - r.cap) with hz | ⟨a, ha, he⟩
        · change t = 0 at hz
          rw [hz]
          exact hr.1
        · change t = a.loss at he
          rw [he]
          exact hroot a ha
      rw [greedy, if_neg hc]
      change r.loss * r.cap + totalLoss (greedy rs (Q - r.cap)).rows = thresholdBound (r :: rs) Q t
      rw [ih (Q - r.cap) ht hsorted hrem]
      change r.loss * r.cap + (t * (Q - r.cap) + totalExcess rs t) =
        t * Q + (r.excess t + totalExcess rs t)
      rw [excess_at_or_above r t hhead]
      grind

theorem greedy_optimal (rows : List Row) (Q : Rat) (h : ProfileValid rows)
    (hs : rows.Pairwise (fun a b => b.loss ≤ a.loss)) (hQ : 0 ≤ Q)
    (other : List Row) (hp : profile other = profile rows) (hv : Valid other) (hm : totalMass other ≤ Q) :
    totalLoss other ≤ totalLoss (greedy rows Q).rows := by
  let t := (greedy rows Q).threshold
  calc
    totalLoss other ≤ thresholdBound other Q t :=
      shared_cap_bound other Q t hv hm (threshold_nonnegative rows Q h)
    _ = thresholdBound rows Q t := threshold_profile_congr hp Q t
    _ = totalLoss (greedy rows Q).rows := (greedy_tight rows Q h hs hQ).symm

theorem greedy_threshold_optimal (rows : List Row) (Q : Rat) (h : ProfileValid rows)
    (hs : rows.Pairwise (fun a b => b.loss ≤ a.loss)) (hQ : 0 ≤ Q) (t : Rat) (ht : 0 ≤ t) :
    thresholdBound rows Q (greedy rows Q).threshold ≤ thresholdBound rows Q t := by
  let f := greedy rows Q
  calc
    thresholdBound rows Q f.threshold = totalLoss f.rows := (greedy_tight rows Q h hs hQ).symm
    _ ≤ thresholdBound f.rows Q t := shared_cap_bound f.rows Q t (greedy_valid rows Q h hQ)
      (greedy_under_cap rows Q h hQ) ht
    _ = thresholdBound rows Q t := threshold_profile_congr (greedy_profile rows Q) Q t

end SharedCap
