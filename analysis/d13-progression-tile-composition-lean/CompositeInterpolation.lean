import Std

namespace CompositeInterpolation

/-- Degree expressed by factoring each anchored difference, without a polynomial library. -/
def Degree : Nat → (Int → Int) → Prop
  | 0, f => ∀ x y, f x = f y
  | n + 1, f => ∀ y, ∃ g, Degree n g ∧ ∀ x, f x - f y = (x - y) * g x

theorem degree_const (n : Nat) (a : Int) : Degree n (fun _ => a) := by
  induction n generalizing a with
  | zero =>
    change ∀ _ _ : Int, a = a
    intro x y
    rfl
  | succ n ih =>
    intro y
    exact ⟨fun _ => 0, ih 0, by simp⟩

theorem degree_weaken {n : Nat} {f : Int → Int} (h : Degree n f) : Degree (n + 1) f := by
  induction n generalizing f with
  | zero =>
    intro y
    exact ⟨fun _ => 0, degree_const 0 0, fun x => by simp [h x y]⟩
  | succ n ih =>
    intro y
    obtain ⟨g, hg, he⟩ := h y
    exact ⟨g, ih hg, he⟩

theorem degree_add {n : Nat} {f g : Int → Int} (hf : Degree n f) (hg : Degree n g) :
    Degree n (fun x => f x + g x) := by
  induction n generalizing f g with
  | zero =>
    intro x y
    change f x + g x = f y + g y
    rw [hf x y, hg x y]
  | succ n ih =>
    intro y
    obtain ⟨df, hdf, ef⟩ := hf y
    obtain ⟨dg, hdg, eg⟩ := hg y
    refine ⟨fun x => df x + dg x, ih hdf hdg, ?_⟩
    intro x
    calc
      f x + g x - (f y + g y) = (f x - f y) + (g x - g y) := by omega
      _ = (x - y) * (df x + dg x) := by rw [ef, eg, Int.mul_add]

theorem degree_scale {n : Nat} {f : Int → Int} (hf : Degree n f) (a : Int) :
    Degree n (fun x => a * f x) := by
  induction n generalizing f with
  | zero =>
    intro x y
    change a * f x = a * f y
    rw [hf x y]
  | succ n ih =>
    intro y
    obtain ⟨g, hg, he⟩ := hf y
    refine ⟨fun x => a * g x, ih hg, ?_⟩
    intro x
    rw [← Int.mul_sub, he, Int.mul_left_comm]

theorem degree_sub {n : Nat} {f g : Int → Int} (hf : Degree n f) (hg : Degree n g) :
    Degree n (fun x => f x - g x) := by
  simpa [Int.sub_eq_add_neg] using degree_add hf (degree_scale hg (-1))

theorem degree_affine_mul {n : Nat} {f : Int → Int} (hf : Degree n f) (a b : Int) :
    Degree (n + 1) (fun x => (a + b * x) * f x) := by
  intro y
  cases n with
  | zero =>
    refine ⟨fun _ => b * f y, degree_const 0 _, ?_⟩
    intro x
    change (a + b * x) * f x - (a + b * y) * f y = (x - y) * (b * f y)
    rw [hf x y]
    grind
  | succ n =>
    obtain ⟨g, hg, he⟩ := hf y
    refine ⟨fun x => (a + b * y) * g x + b * f x,
      degree_add (degree_scale (degree_weaken hg) _) (degree_scale hf _), ?_⟩
    intro x
    calc
      (a + b * x) * f x - (a + b * y) * f y =
          (a + b * y) * (f x - f y) + b * (x-y) * f x := by grind
      _ = (x - y) * ((a + b * y) * g x + b * f x) := by rw [he]; grind

def Cong (m a b : Int) : Prop := m ∣ a - b
instance (m a b : Int) : Decidable (Cong m a b) := by
  unfold Cong
  infer_instance

def IsUnitMod (m a : Int) : Prop := ∃ u : Int, Cong m (a * u) 1

theorem congr_iff_emod {m a b : Int} : Cong m a b ↔ a % m = b % m := by
  rw [Cong, Int.dvd_iff_emod_eq_zero, Int.emod_eq_emod_iff_emod_sub_eq_zero]

theorem congr_refl (m a : Int) : Cong m a a := by
  simp [Cong]

theorem congr_symm {m a b : Int} (h : Cong m a b) : Cong m b a :=
  congr_iff_emod.mpr (congr_iff_emod.mp h).symm

theorem congr_trans {m a b c : Int} (h : Cong m a b) (h' : Cong m b c) :
    Cong m a c :=
  congr_iff_emod.mpr ((congr_iff_emod.mp h).trans (congr_iff_emod.mp h'))

theorem congr_add {m a b c d : Int} (h : Cong m a b) (h' : Cong m c d) :
    Cong m (a + c) (b + d) := by
  apply congr_iff_emod.mpr
  rw [Int.add_emod, Int.add_emod b d, congr_iff_emod.mp h, congr_iff_emod.mp h']

theorem congr_mul {m a b c d : Int} (h : Cong m a b) (h' : Cong m c d) :
    Cong m (a * c) (b * d) := by
  apply congr_iff_emod.mpr
  rw [Int.mul_emod, Int.mul_emod b d, congr_iff_emod.mp h, congr_iff_emod.mp h']

theorem cancel_unit {m a b : Int} (ha : IsUnitMod m a) (hb : m ∣ a * b) : m ∣ b := by
  obtain ⟨u, hu⟩ := ha
  have h1 := Int.dvd_trans hb (Int.dvd_mul_right (a * b) u)
  have h2 := Int.dvd_trans hu (Int.dvd_mul_right (a * u - 1) b)
  have hEq : a * b * u - (a * u - 1) * b = b := by grind
  rw [← hEq]
  exact Int.dvd_sub h1 h2

/-- Uniqueness modulo any stock with invertible pairwise node differences. -/
theorem zero_on_nodes {m : Int} {n : Nat} {f : Int → Int} (hf : Degree n f)
    (xs : List Int) (hLen : xs.length = n + 1)
    (hPairs : xs.Pairwise (fun a b => IsUnitMod m (b-a)))
    (hZeros : ∀ a ∈ xs, m ∣ f a) : ∀ x, m ∣ f x := by
  induction n generalizing f xs with
  | zero =>
    cases xs with
    | nil => simp at hLen
    | cons a xs =>
      intro x
      rw [hf x a]
      exact hZeros a List.mem_cons_self
  | succ n ih =>
    cases xs with
    | nil => simp at hLen
    | cons a xs =>
      have hLen' : xs.length = n + 1 := by simpa using hLen
      have ⟨hHead, hTail⟩ := List.pairwise_cons.mp hPairs
      have h0 := hZeros a List.mem_cons_self
      obtain ⟨g, hg, he⟩ := hf a
      have hG : ∀ b ∈ xs, m ∣ g b := by
        intro b hb
        apply cancel_unit (hHead b hb)
        rw [← he]
        exact Int.dvd_sub (hZeros b (List.mem_cons_of_mem _ hb)) h0
      intro x
      have hDiv := Int.dvd_trans (ih hg xs hLen' hTail hG x) (Int.dvd_mul_left (x-a) (g x))
      rw [← he] at hDiv
      have hEq : f x - f a + f a = f x := by omega
      rw [← hEq]
      exact Int.dvd_add hDiv h0

def sumMap {α : Type} (f : α → Int) : List α → Int
  | [] => 0
  | a :: as => f a + sumMap f as

theorem degree_sumMap {α : Type} {n : Nat} {f : α → Int → Int} (xs : List α)
    (hDegree : ∀ a ∈ xs, Degree n (f a)) : Degree n (fun x => sumMap (fun a => f a x) xs) := by
  induction xs with
  | nil => exact degree_const n 0
  | cons a as ih =>
    exact degree_add (hDegree a List.mem_cons_self)
      (ih (fun b hb => hDegree b (List.mem_cons_of_mem _ hb)))

theorem sumMap_congr {α : Type} {m : Int} {f g : α → Int} (xs : List α)
    (h : ∀ a ∈ xs, Cong m (f a) (g a)) : Cong m (sumMap f xs) (sumMap g xs) := by
  induction xs with
  | nil => exact congr_refl m 0
  | cons a as ih =>
    exact congr_add (h a List.mem_cons_self)
      (ih (fun b hb => h b (List.mem_cons_of_mem _ hb)))

theorem mul_sumMap {α : Type} (xs : List α) (f : α → Int) (a : Int) :
    a * sumMap f xs = sumMap (fun i => a * f i) xs := by
  induction xs with
  | nil => simp [sumMap]
  | cons i is ih => simp [sumMap, Int.mul_add, ih]

private theorem sumMap_zero {xs : List Int} {f : Int → Int} (h : ∀ i ∈ xs, f i = 0) :
    sumMap f xs = 0 := by
  induction xs with
  | nil => rfl
  | cons i is ih =>
    simp only [sumMap, h i List.mem_cons_self, Int.zero_add]
    exact ih (fun j hj => h j (List.mem_cons_of_mem _ hj))

private theorem sumMap_only {xs : List Int} {i : Int} {f : Int → Int}
    (hN : xs.Nodup) (hi : i ∈ xs) (h : ∀ j ∈ xs, j ≠ i → f j = 0) :
    sumMap f xs = f i := by
  induction xs with
  | nil => simp at hi
  | cons j js ih =>
    obtain ⟨hNot, hTail⟩ := List.nodup_cons.mp hN
    rcases List.mem_cons.mp hi with rfl | hi
    · have hZ := sumMap_zero (xs := js) (f := f)
        (fun k hk => h k (List.mem_cons_of_mem _ hk) (fun e => hNot (e ▸ hk)))
      simp [sumMap, hZ]
    · have hNe : j ≠ i := fun e => hNot (e.symm ▸ hi)
      rw [sumMap, h j List.mem_cons_self hNe, Int.zero_add]
      exact ih hTail hi (fun k hk => h k (List.mem_cons_of_mem _ hk))

def factors (lambda t : Int) : List Int → Int
  | [] => 1
  | i :: is => (t - lambda * i) * factors lambda t is

def basis (nodes : List Int) (lambda i t : Int) : Int := factors lambda t (nodes.erase i)

private theorem degree_factors (nodes : List Int) (lambda : Int) :
    Degree nodes.length (fun x => factors lambda x nodes) := by
  induction nodes with
  | nil => exact degree_const 0 1
  | cons i is ih =>
    have hEq : (fun x => factors lambda x (i :: is)) =
        (fun x => (- (lambda * i) + 1 * x) * factors lambda x is) := by
      funext x
      simp only [factors, Int.one_mul]
      rw [Int.sub_eq_add_neg, Int.add_comm x]
    rw [hEq]
    exact degree_affine_mul ih _ _

private theorem factors_zero_of_mem {nodes : List Int} {i lambda : Int} (hi : i ∈ nodes) :
    factors lambda (lambda * i) nodes = 0 := by
  induction nodes with
  | nil => simp at hi
  | cons j js ih =>
    rcases List.mem_cons.mp hi with rfl | hi
    · simp [factors]
    · simp [factors, ih hi]

theorem factors_erase {nodes : List Int} {i : Int} (hi : i ∈ nodes) (lambda t : Int) :
    factors lambda t nodes = (t - lambda * i) * basis nodes lambda i t := by
  induction nodes with
  | nil => simp at hi
  | cons j js ih =>
    by_cases he : j = i
    · subst j
      simp [basis, factors]
    · have hIn : i ∈ js := (List.mem_cons.mp hi).resolve_left (Ne.symm he)
      have hs := ih hIn
      simp only [basis, List.erase_cons_tail (a := i) (b := j) (by rw [beq_false_of_ne he]; decide), factors]
      change factors lambda t js = _ at hs
      simp only [basis] at hs
      rw [hs, Int.mul_left_comm]

def interpolant (nodes : List Int) (lambda : Int) (samples weights : Int → Int) (t : Int) : Int :=
  sumMap (fun i => samples i * weights i * basis nodes lambda i t) nodes

/-- Lagrange interpolation on an arbitrary finite nodal list, modulo composite stock.
The samples are indexed by the unscaled node labels. -/
theorem interpolation {m lambda : Int} {d : Nat} {f samples weights : Int → Int}
    (nodes : List Int) (hf : Degree d f) (hLen : nodes.length = d + 1) (hN : nodes.Nodup)
    (hDiff : nodes.Pairwise (fun i j => IsUnitMod m (lambda*j-lambda*i)))
    (hSamples : ∀ i ∈ nodes, Cong m (samples i) (f (lambda*i)))
    (hWeights : ∀ i ∈ nodes, Cong m (weights i * basis nodes lambda i (lambda*i)) 1) :
    ∀ t, Cong m (interpolant nodes lambda samples weights t) (f t) := by
  have hDegree : Degree d (interpolant nodes lambda samples weights) := by
    apply degree_sumMap
    intro i hi
    have hD := degree_factors (nodes.erase i) lambda
    rw [List.length_erase_of_mem hi, hLen] at hD
    exact degree_scale hD _
  apply zero_on_nodes (degree_sub hDegree hf) (nodes.map (lambda * ·))
  · simpa using hLen
  · exact List.pairwise_map.mpr hDiff
  · intro a ha
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp ha
    unfold interpolant
    rw [sumMap_only hN hi]
    · have hUnit := congr_mul (congr_refl m (samples i)) (hWeights i hi)
      rw [← Int.mul_assoc, Int.mul_one] at hUnit
      exact congr_trans hUnit (hSamples i hi)
    · intro j hj hNe
      have hMem : i ∈ nodes.erase j := (List.Nodup.mem_erase_iff hN).mpr ⟨Ne.symm hNe, hi⟩
      have hZero := factors_zero_of_mem (lambda := lambda) hMem
      simp [basis, hZero]

end CompositeInterpolation
