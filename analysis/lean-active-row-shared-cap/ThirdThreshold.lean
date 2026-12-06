import SharedCap

namespace SharedCap

private theorem sum_perm {xs ys : List α} (p : xs.Perm ys) (f : α → Rat) :
    (xs.map f).sum = (ys.map f).sum := by
  induction p with
  | nil => rfl
  | cons a _ ih => simp only [List.map_cons, List.sum_cons, ih]
  | swap a b l => simp only [List.map_cons, List.sum_cons]; grind
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

def descending (a b : Row) : Bool := decide (b.loss ≤ a.loss)

def sorted (rows : List Row) : List Row := rows.mergeSort descending

theorem sorted_perm (rows : List Row) : (sorted rows).Perm rows :=
  List.mergeSort_perm rows descending

theorem sorted_losses (rows : List Row) :
    (sorted rows).Pairwise (fun a b => b.loss ≤ a.loss) := by
  have tr (a b c : Row) (h1 : descending a b = true) (h2 : descending b c = true) :
      descending a c = true :=
    decide_eq_true (Rat.le_trans (of_decide_eq_true h2) (of_decide_eq_true h1))
  have tt (a b : Row) : (descending a b || descending b a) = true := by
    rcases Rat.le_total (a := b.loss) (b := a.loss) with h | h
    · have ht : descending a b = true := decide_eq_true h
      simp [ht]
    · have ht : descending b a = true := decide_eq_true h
      simp [ht]
  exact (List.pairwise_mergeSort tr tt rows).imp (fun h => of_decide_eq_true h)

def twoExcessBound (first second : Row) (Q t : Rat) : Rat :=
  t * Q + (first.loss - t) * first.cap + (second.loss - t) * second.cap

theorem third_excess_formula (a b c : Row) (tail : List Row) (Q : Rat)
    (ha : c.loss ≤ a.loss) (hb : c.loss ≤ b.loss) (ht : ∀ r ∈ tail, r.loss ≤ c.loss) :
    thresholdBound (a :: b :: c :: tail) Q c.loss = twoExcessBound a b Q c.loss := by
  unfold thresholdBound twoExcessBound
  change c.loss * Q + (a.excess c.loss + (b.excess c.loss + (c.excess c.loss +
    totalExcess tail c.loss))) = _
  rw [excess_at_or_above a c.loss ha, excess_at_or_above b c.loss hb,
    excess_zero c c.loss Rat.le_refl, total_excess_zero tail c.loss ht]
  grind

/-- Only the first two sorted occurrences can have excess above the third loss. -/
theorem third_threshold (rows : List Row) (Q : Rat) (h : Valid rows) (hQ : totalMass rows ≤ Q)
    (a b c : Row) (tail : List Row) (hs : sorted rows = a :: b :: c :: tail) :
    totalLoss rows ≤ twoExcessBound a b Q c.loss := by
  have hp := sorted_perm rows
  have ho := sorted_losses rows
  rw [hs] at hp ho
  have ha := (List.pairwise_cons.mp ho).1 c (by simp)
  have ho' := (List.pairwise_cons.mp ho).2
  have hb := (List.pairwise_cons.mp ho').1 c (by simp)
  have hc := (List.pairwise_cons.mp (List.pairwise_cons.mp ho').2).1
  have hv : Valid (a :: b :: c :: tail) := fun r hr => h r (hp.mem_iff.mp hr)
  have hmEq : totalMass (a :: b :: c :: tail) = totalMass rows := sum_perm hp Row.mass
  have hm : totalMass (a :: b :: c :: tail) ≤ Q := by rw [hmEq]; exact hQ
  have hh := shared_cap_bound (a :: b :: c :: tail) Q c.loss hv hm (hv c (by simp)).1
  rw [third_excess_formula a b c tail Q ha hb hc] at hh
  have hLoss : totalLoss (a :: b :: c :: tail) = totalLoss rows :=
    sum_perm hp (fun r => r.loss * r.mass)
  rwa [hLoss] at hh

/-- Empty when there is no third row. Otherwise uses the actual third-largest loss. -/
def thirdCap (rows : List Row) (Q : Rat) : Option Rat :=
  match sorted rows with
  | a :: b :: c :: _ => some (twoExcessBound a b Q c.loss)
  | _ => none

theorem third_cap_sound (rows : List Row) (Q value : Rat) (h : Valid rows)
    (hQ : totalMass rows ≤ Q) (hv : thirdCap rows Q = some value) :
    totalLoss rows ≤ value := by
  unfold thirdCap at hv
  split at hv
  next a b c tail hs =>
    have he := Option.some.inj hv
    rw [← he]
    exact third_threshold rows Q h hQ a b c tail hs
  next => contradiction

theorem third_cap_available (rows : List Row) (Q : Rat) :
    (thirdCap rows Q).isSome = true ↔ 3 ≤ rows.length := by
  have hlen := (sorted_perm rows).length_eq
  rw [← hlen]
  unfold thirdCap
  cases hs : sorted rows with
  | nil => change false = true ↔ (3 : Nat) ≤ 0; decide
  | cons a rest =>
    cases rest with
    | nil => change false = true ↔ (3 : Nat) ≤ 1; decide
    | cons b rest =>
      cases rest with
      | nil => change false = true ↔ (3 : Nat) ≤ 2; decide
      | cons c rest => simp

end SharedCap
