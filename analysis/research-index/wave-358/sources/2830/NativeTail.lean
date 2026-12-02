import Quadratic

namespace Native2825

open QuadraticCert

def sumRat (xs : List α) (f : α → Rat) : Rat := (xs.map f).sum

@[simp] theorem sum_nil (f : α → Rat) : sumRat [] f = 0 := rfl
@[simp] theorem sum_cons (x : α) (xs : List α) (f : α → Rat) :
    sumRat (x :: xs) f = f x + sumRat xs f := rfl

theorem sum_congr (xs : List α) {f g : α → Rat} (h : ∀ x ∈ xs, f x = g x) :
    sumRat xs f = sumRat xs g := congrArg List.sum (List.map_congr_left h)

theorem sum_mono (xs : List α) {f g : α → Rat} (h : ∀ x ∈ xs, f x ≤ g x) :
    sumRat xs f ≤ sumRat xs g := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    have h1 := h x List.mem_cons_self
    have h2 := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
    simp only [sum_cons]
    grind

theorem sum_scale (xs : List α) (c : Rat) (f : α → Rat) :
    sumRat xs (fun i => c * f i) = c * sumRat xs f := by
  induction xs <;> simp_all [Rat.mul_zero, Rat.mul_add]

theorem sum_append (xs ys : List α) (f : α → Rat) :
    sumRat (xs ++ ys) f = sumRat xs f + sumRat ys f := by
  induction xs <;> simp_all [Rat.zero_add, Rat.add_assoc]

theorem sum_flatmap (xs : List α) (items : α → List β) (f : β → Rat) :
    sumRat (xs.flatMap items) f = sumRat xs (fun i => sumRat (items i) f) := by
  induction xs <;> simp_all [List.flatMap_cons, sum_append]

theorem sum_map (xs : List α) (items : α → β) (f : β → Rat) :
    sumRat (xs.map items) f = sumRat xs (fun i => f (items i)) := by
  unfold sumRat
  rw [List.map_map]
  rfl

private theorem le_max_left (a b : Rat) : a ≤ max a b := by
  rw [Rat.max_def]
  split
  next h => exact h
  next => exact Rat.le_refl

private theorem le_max_right (a b : Rat) : b ≤ max a b := by
  rw [Rat.max_def]
  split
  next => exact Rat.le_refl
  next h => exact Rat.le_of_lt (Rat.not_le.mp h)

def max0 (xs : List α) (f : α → Rat) : Rat :=
  xs.foldr (fun x r => max (f x) r) 0

theorem le_max0 (xs : List α) (f : α → Rat) (x : α) (h : x ∈ xs) :
    f x ≤ max0 xs f := by
  induction xs with
  | nil => simp at h
  | cons y ys ih =>
    change f x ≤ max (f y) (max0 ys f)
    rcases List.mem_cons.mp h with rfl | hy
    · exact le_max_left _ _
    · exact Rat.le_trans (ih hy) (le_max_right _ _)

/-- Empty, singleton, and two-position subsets in increasing position order. -/
def rowChoices : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => [x] :: (xs.map (fun y => [x, y])) ++ rowChoices xs

structure Edge where
  left : Nat
  right : Nat
  weight : Rat

def credit (edges : List Edge) (v : Nat → Rat) : Rat :=
  sumRat edges (fun e => e.weight * (1 - v e.left * v e.right))

def loss (edges : List Edge) (v : Nat → Rat) : Rat :=
  sumRat edges (fun e => e.weight * (v e.left * v e.right - 1))

theorem credit_eq_neg_loss (edges : List Edge) (v : Nat → Rat) :
    credit edges v = -loss edges v := by
  unfold credit loss
  induction edges with
  | nil => simp only [sum_nil]; decide +kernel
  | cons a es ih =>
    simp only [sum_cons]
    grind

def lookup (values : Array α) (i : Nat) (default : α) : α :=
  values[i]?.getD default

abbrev Table := Array (Array Nat)

def coefficient (matrix : Table) (y x : Nat) : Rat := ((lookup (lookup matrix y #[]) x 0 : Nat) : Rat)

structure TailKind where
  factor : Rat
  base : Table
  deep : Table
  useDeep : Bool
  picks : Array (List Nat)

def TailKind.chosen (t : TailKind) : Table := if t.useDeep then t.deep else t.base

def rowLoss (matrix : Table) (y : Nat) (chosen : List Nat) (v : Nat → Rat) : Rat :=
  sumRat chosen (fun x => coefficient matrix y x * (v y * v x - 1))

def tableLoss (cols : List Nat) (matrix : Table) (v : Nat → Rat) : Rat :=
  sumRat cols (fun y => max0 (rowChoices cols) (fun picks => rowLoss matrix y picks v))

def penalty (cols : List Nat) (types : List TailKind) (v : Nat → Rat) : Rat :=
  sumRat types (fun t => t.factor * max (tableLoss cols t.base v) (tableLoss cols t.deep v))

def selectedEdges (cols : List Nat) (types : List TailKind) : List Edge :=
  types.flatMap (fun t => cols.flatMap (fun y => (lookup t.picks y []).map (fun x =>
    ⟨y, x, t.factor * coefficient t.chosen y x⟩)))

def Legal (cols : List Nat) (types : List TailKind) : Prop :=
  ∀ t ∈ types, 0 ≤ t.factor ∧ ∀ y ∈ cols, lookup t.picks y [] ∈ rowChoices cols

def checkLegal (cols : List Nat) (types : List TailKind) : Bool :=
  types.all (fun t => decide (0 ≤ t.factor) &&
    cols.all (fun y => decide (lookup t.picks y [] ∈ rowChoices cols)))

theorem check_legal_iff (cols : List Nat) (types : List TailKind) :
    checkLegal cols types = true ↔ Legal cols types := by
  simp [checkLegal, Legal]

theorem selected_loss_le (cols : List Nat) (types : List TailKind) (h : Legal cols types)
    (v : Nat → Rat) : loss (selectedEdges cols types) v ≤ penalty cols types v := by
  unfold selectedEdges loss penalty
  rw [sum_flatmap]
  apply sum_mono
  intro t ht
  have hrows : sumRat cols (fun y => rowLoss t.chosen y (lookup t.picks y []) v) ≤
      tableLoss cols t.chosen v := by
    unfold tableLoss
    exact sum_mono cols (fun y hy => le_max0 (rowChoices cols)
      (fun p => rowLoss t.chosen y p v) _ ((h t ht).2 y hy))
  have htable : tableLoss cols t.chosen v ≤ max (tableLoss cols t.base v) (tableLoss cols t.deep v) := by
    cases hu : t.useDeep <;> simp only [TailKind.chosen, hu, Bool.false_eq_true, if_false, if_true]
    · exact le_max_left _ _
    · exact le_max_right _ _
  have heq : sumRat (cols.flatMap (fun y => (lookup t.picks y []).map (fun x =>
        (⟨y, x, t.factor * coefficient t.chosen y x⟩ : Edge))))
        (fun e => e.weight * (v e.left * v e.right - 1)) =
      t.factor * sumRat cols (fun y => rowLoss t.chosen y (lookup t.picks y []) v) := by
    rw [sum_flatmap, ← sum_scale]
    apply sum_congr
    intro y _
    rw [sum_map]
    unfold rowLoss
    rw [← sum_scale]
    apply sum_congr
    intro x _
    exact Rat.mul_assoc _ _ _
  rw [heq]
  exact Rat.mul_le_mul_of_nonneg_left (Rat.le_trans hrows htable) (h t ht).1

def directed (cols : List Nat) (core : List Edge) (types : List TailKind) (v : Nat → Rat) : Rat :=
  credit core v - penalty cols types v

theorem directed_le_branch (cols : List Nat) (core : List Edge) (types : List TailKind)
    (h : Legal cols types) (v : Nat → Rat) :
    directed cols core types v ≤ credit (core ++ selectedEdges cols types) v := by
  have he : credit (core ++ selectedEdges cols types) v =
      credit core v + credit (selectedEdges cols types) v := sum_append _ _ _
  rw [he, credit_eq_neg_loss (selectedEdges cols types)]
  have ht := selected_loss_le cols types h v
  unfold directed
  grind

def phaseWeight (g₁ g₂ : Nat → Rat) (p : Point) (i : Nat) : Rat :=
  1 - (p.x * g₁ i + p.y * g₂ i)

def asQuadratic (edges : List Edge) (g₁ g₂ : Nat → Rat) : Quadratic :=
  ⟨0,
    sumRat edges (fun e => e.weight * (g₁ e.left + g₁ e.right)),
    sumRat edges (fun e => e.weight * (g₂ e.left + g₂ e.right)),
    ⟨sumRat edges (fun e => e.weight * (g₁ e.left * g₁ e.right)),
     sumRat edges (fun e => e.weight * ((g₁ e.left * g₂ e.right + g₂ e.left * g₁ e.right) / 2)),
     sumRat edges (fun e => e.weight * (g₂ e.left * g₂ e.right))⟩⟩

theorem quadratic_as_credit (edges : List Edge) (g₁ g₂ : Nat → Rat) (p : Point) :
    (asQuadratic edges g₁ g₂).eval p = credit edges (phaseWeight g₁ g₂ p) := by
  unfold asQuadratic Quadratic.eval Form.eval credit
  induction edges with
  | nil => simp only [sum_nil]; grind
  | cons a es ih =>
    simp only [sum_cons]
    unfold phaseWeight at *
    grind

end Native2825
