module

public import A303656lean.BucketStep

/-! In-place semantics of the increasing-exponent updates. The fold
reads the changing array; at q*l it always finds the pre-pass value. -/

@[expose] public noncomputable section

namespace AC.Sieve

open Finset

def order (r q : ℕ) :=
  r.divisors.toList.mergeSort (fun a b => decide (a.factorization q ≤ b.factorization q))

def ascending (q : ℕ) (d : List ℕ) :=
  d.Pairwise fun a b => a.factorization q ≤ b.factorization q

theorem mem_order {r q l : ℕ} : l ∈ order r q ↔ l ∈ r.divisors := by
  rw [order,List.mem_mergeSort,mem_toList]

theorem order_nodup (r q : ℕ) : (order r q).Nodup := by
  rw [order,List.nodup_mergeSort]
  exact nodup_toList _

theorem order_ascending (r q : ℕ) : ascending q (order r q) := by
  let le := fun a b : ℕ => decide (a.factorization q ≤ b.factorization q)
  have h : ∀ a b c, le a b = true → le b c = true → le a c = true := by
    simp only [le,decide_eq_true_eq]
    exact fun _ _ _ => le_trans
  have t : ∀ a b, (le a b || le b a) = true := by
    simp only [le,Bool.or_eq_true,decide_eq_true_eq]
    exact fun _ _ => le_total ..
  exact (List.pairwise_mergeSort h t r.divisors.toList).imp fun he => of_decide_eq_true he

variable {R : Type*} [AddCommGroup R]

def delta (r q : ℕ) (x : ℕ → R) (l : ℕ) :=
  if q*l ∣ r then x l - x (q*l) else x l

def write (r q : ℕ) (x : ℕ → R) (l : ℕ) := Function.update x l (delta r q x l)
def sweep (r q : ℕ) (d : List ℕ) (x : ℕ → R) := d.foldl (write r q) x
def pass (r q : ℕ) (x : ℕ → R) := sweep r q (order r q) x

theorem next_higher {q l : ℕ} (hq : q.Prime) (hl : 0 < l) :
    l.factorization q < (q*l).factorization q := by
  rw [Nat.factorization_mul hq.ne_zero hl.ne',add_apply,hq.factorization_self]
  omega

theorem sweep_eq (r : ℕ) {q : ℕ} (hq : q.Prime) {d : List ℕ} (hn : d.Nodup)
    (ha : ascending q d) (hp : ∀ l ∈ d, 0 < l) (x : ℕ → R) (l : ℕ) :
    sweep r q d x l = if l ∈ d then delta r q x l else x l := by
  induction d generalizing x with
  | nil => simp [sweep]
  | cons a d ih =>
    obtain ⟨hn,hd⟩ := List.nodup_cons.mp hn
    obtain ⟨ha,hb⟩ := List.pairwise_cons.mp ha
    have hp' : ∀ l ∈ d, 0 < l := fun l hl => hp l (List.mem_cons_of_mem a hl)
    change sweep r q d (write r q x a) l = _
    rw [ih hd hb hp']
    by_cases h : l ∈ d
    · have he : l ≠ a := fun e => hn (e ▸ h)
      have hf : q*l ≠ a := fun e =>
        (lt_of_le_of_lt (ha l h) (next_higher hq (hp' l h))).ne
          (congrArg (fun t : ℕ => t.factorization q) e.symm)
      simp [h,delta,write,he,hf]
    · simp [h,write,Function.update_apply]
      split <;> simp_all

theorem pass_eq {r q : ℕ} (hq : q.Prime) (x : ℕ → R) {l : ℕ} (hl : l ∈ r.divisors) :
    pass r q x l = delta r q x l := by
  rw [pass,sweep_eq r hq (order_nodup ..) (order_ascending ..)
    (fun _ h => Nat.pos_of_mem_divisors (mem_order.mp h)),ite_eq_left (mem_order.mpr hl)]

theorem delta_batch (D : Finset ℕ) (w : ℕ → R) {r q : ℕ} {P : Finset ℕ}
    (hp : P ⊆ r.primeFactors) (hq : q.Prime) (hn : q ∉ P)
    {x : ℕ → R} (hx : ∀ l ∈ r.divisors, x l = batch D w r P l)
    {l : ℕ} (hl : l ∈ r.divisors) :
    delta r q x l = batch D w r (insert q P) l := by
  rw [batch_insert D w hp hq hn,delta,hx l hl]
  split
  next h => rw [hx _ (Nat.mem_divisors.mpr ⟨h,(Nat.mem_divisors.mp hl).2⟩)]
  next => rfl

theorem pass_partial (D : Finset ℕ) (w : ℕ → R) {r q : ℕ} {P : Finset ℕ}
    (hp : P ⊆ r.primeFactors) (hq : q.Prime) (hn : q ∉ P)
    {x : ℕ → R} (hx : ∀ l ∈ r.divisors, x l = batch D w r P l)
    (i : ℕ) {l : ℕ} (hl : l ∈ r.divisors) :
    sweep r q ((order r q).take i) x l =
      if l ∈ (order r q).take i then batch D w r (insert q P) l else batch D w r P l := by
  have hd : ((order r q).take i).Nodup :=
    List.Pairwise.take (order_nodup r q)
  have ha : ascending q ((order r q).take i) := List.Pairwise.take (order_ascending r q)
  rw [sweep_eq r hq hd ha (fun _ h =>
    Nat.pos_of_mem_divisors (mem_order.mp (List.mem_of_mem_take h))),
    delta_batch D w hp hq hn hx hl,hx l hl]

theorem pass_nonneg [PartialOrder R] [IsOrderedAddMonoid R]
    {D : Finset ℕ} {w : ℕ → R} (hw : ∀ y ∈ D, 0 ≤ w y)
    {r q : ℕ} {P : Finset ℕ} (hp : P ⊆ r.primeFactors) (hq : q.Prime) (hn : q ∉ P)
    {x : ℕ → R} (hx : ∀ l ∈ r.divisors, x l = batch D w r P l)
    (i : ℕ) {l : ℕ} (hl : l ∈ r.divisors) :
    0 ≤ sweep r q ((order r q).take i) x l := by
  rw [pass_partial D w hp hq hn hx i hl]
  split <;> exact batch_nonneg hw _ _ _

end AC.Sieve
