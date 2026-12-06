import Std

namespace SevenRows

def bit (i j : Fin 7) (k : Nat) : Bool :=
  Nat.testBit (i.val + 1) k && Nat.testBit (j.val + 1) k

def entry (i j : Fin 7) : Nat :=
  if Bool.xor (bit i j 0) (Bool.xor (bit i j 1) (bit i j 2)) then 1 else 0

theorem square : ∀ i j : Fin 7,
    (List.ofFn fun k : Fin 7 => entry i k * entry k j).sum =
      if i = j then 4 else 2 := by decide

abbrev Vec := Fin 7 → Rat

def act (x : Vec) (i : Fin 7) : Rat :=
  (List.ofFn fun j => if entry i j = 1 then x j else 0).sum

def total (x : Vec) : Rat := (List.ofFn x).sum

theorem square_act (x : Vec) : ∀ i, act (act x) i = 2 * (x i + total x) := by
  simp only [Fin.forall_fin_succ, Fin.forall_fin_zero, and_true]
  repeat' apply And.intro
  all_goals
    simp (disch := decide) only [act, total, List.ofFn_succ, List.ofFn_zero,
      List.sum_cons, List.sum_nil, if_pos, if_neg, Rat.zero_add, Rat.add_zero] <;> grind only

theorem rational_kernel (x : Vec) (h : ∀ i, act x i = 0) : ∀ i, x i = 0 := by
  have hz : act x = fun _ => 0 := funext h
  have hh (i : Fin 7) : x i + total x = 0 := by
    have e := square_act x i
    rw [hz] at e
    have z : ∀ j : Fin 7, act (fun _ => 0) j = 0 := by
      simp only [Fin.forall_fin_succ, Fin.forall_fin_zero, act, List.ofFn_succ,
        List.ofFn_zero, List.sum_cons, List.sum_nil, ite_self, Rat.zero_add, and_true]
    rw [z] at e
    grind
  have ht : total x = 0 := by
    have hh' := hh
    simp only [Fin.forall_fin_succ, Fin.forall_fin_zero] at hh'
    unfold total at *
    simp only [List.ofFn_succ, List.ofFn_zero, List.sum_cons, List.sum_nil] at *
    grind
  intro i
  have hi := hh i
  grind

-- The external checker supplies V and proves the 49 equalities in hv.
theorem certified_rows_kernel (V : Fin 7 → Fin 7 → Nat)
    (hv : ∀ i j, V i j = entry i j) (x : Vec)
    (h : ∀ i, (List.ofFn fun j => (V i j : Rat) * x j).sum = 0) :
    ∀ i, x i = 0 := by
  apply rational_kernel x
  intro i
  have coefficient (j : Fin 7) :
      (entry i j : Rat) * x j = if entry i j = 1 then x j else 0 := by
    unfold entry
    split <;> simp [Rat.one_mul, Rat.zero_mul]
  simpa only [hv, coefficient, act] using h i

end SevenRows

#print axioms SevenRows.square
#print axioms SevenRows.square_act
#print axioms SevenRows.rational_kernel
#print axioms SevenRows.certified_rows_kernel
