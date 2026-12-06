import ProgressionInterpolation
import Denominators

namespace CompositeInterpolation

def grid (h : Nat) : List Int := (List.range (h+1)).map Int.ofNat

def factorial : Nat → Int
  | 0 => 1
  | n+1 => ((n : Int) + 1) * factorial n

private theorem grid_nodup (h : Nat) : (grid h).Nodup := by
  unfold grid List.Nodup
  rw [List.pairwise_map]
  apply List.Pairwise.imp (R := fun a b : Nat => a ≠ b) _ (List.nodup_range (n := h+1))
  intro a b hab he
  exact hab (congrArg Int.toNat he)

private theorem factors_append (lambda t : Int) (xs ys : List Int) :
    factors lambda t (xs ++ ys) = factors lambda t xs * factors lambda t ys := by
  induction xs with
  | nil => simp [factors]
  | cons x xs ih => simp [factors, ih, Int.mul_assoc]

private theorem factors_translate (xs : List Int) (t : Int) :
    factors 1 (t+1) (xs.map (· + 1)) = factors 1 t xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, factors, Int.one_mul, ih]
    have he : t+1-(x+1) = t-x := by omega
    rw [he]

private theorem factors_before (i : Nat) :
    factors 1 (i : Int) ((List.range i).map Int.ofNat) = factorial i := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [List.range_succ_eq_map, List.map_cons, List.map_map, factorial]
    have he : Int.ofNat ∘ Nat.succ = (· + (1 : Int)) ∘ Int.ofNat := rfl
    rw [he, ← List.map_map]
    simp only [factors, Int.natCast_succ, Int.ofNat_eq_natCast, Int.one_mul, Int.natCast_zero, Int.sub_zero,
      factors_translate, ih]

private theorem factors_after (i n : Nat) :
    factors 1 (i : Int) ((List.range' (i+1) n).map Int.ofNat) = (-1 : Int)^n * factorial n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range'_concat, List.map_append, factors_append, ih, factorial, Int.pow_succ]
    simp only [List.map_cons, List.map_nil, factors, Int.one_mul, Int.mul_one,
      Int.ofNat_eq_natCast, Int.natCast_add, Int.natCast_one, Nat.one_mul]
    have he : (i : Int) - (i+1+(n : Int)) = -((n : Int)+1) := by omega
    rw [he]
    grind

/-- The actual signed factorial denominator on the consecutive sample grid. -/
theorem nodal_factorial {h i : Nat} (hi : i ≤ h) :
    basis (grid h) 1 (i : Int) (i : Int) = (-1 : Int)^(h-i) * factorial i * factorial (h-i) := by
  have hsplit : List.range (h+1) = List.range i ++ (i :: List.range' (i+1) (h-i)) := by
    rw [List.range_eq_range' (n := h+1), List.range_eq_range' (n := i)]
    -- Use the explicitly split length so the head of the second range is i.
    calc
      List.range' 0 (h+1) = List.range' 0 (i+(h-i+1)) := by
        congr 1
        omega
      _ = List.range' 0 i ++ (i :: List.range' (i+1) (h-i)) := by
        rw [← List.range'_append_1, Nat.zero_add]
        rfl
  have hNot : (i : Int) ∉ (List.range i).map Int.ofNat := by
    intro hm
    obtain ⟨j, hj, he⟩ := List.mem_map.mp hm
    have hjlt := List.mem_range.mp hj
    have heq : j = i := congrArg Int.toNat he
    omega
  unfold basis grid
  rw [hsplit, List.map_append, List.erase_append_right _ hNot, List.map_cons]
  simp only [Int.ofNat_eq_natCast, List.erase_cons_head, factors_append, factors_before, factors_after]
  grind

theorem factorial_inverse_step {m v : Int} (i : Nat)
    (hv : Cong m (factorial (i+1)*v) 1) : Cong m (factorial i * (v * ((i : Int)+1))) 1 := by
  have he : factorial i * (v * ((i : Int)+1)) = factorial (i+1)*v := by
    rw [factorial]
    grind
  rwa [he]

/-- The signed product of the two inverse factorials used as a node weight. -/
def factorialWeight (h : Nat) (ifac : Nat → Int) (i : Int) : Int :=
  (-1 : Int)^(h-i.toNat) * ifac i.toNat * ifac (h-i.toNat)

theorem factorial_weight_inverse {m : Int} {h : Nat} {ifac : Nat → Int}
    (hInv : ∀ k ≤ h, Cong m (factorial k * ifac k) 1)
    {i : Int} (hi : i ∈ grid h) : Cong m (factorialWeight h ifac i * basis (grid h) 1 i i) 1 := by
  obtain ⟨n, hn, rfl⟩ := List.mem_map.mp hi
  have hn' : n ≤ h := by have := List.mem_range.mp hn; omega
  have he : (-1 : Int)^(h-n) * (-1 : Int)^(h-n) = 1 := by
    induction (h-n) with
    | zero => decide
    | succ k ih =>
      simp only [Int.pow_succ]
      calc
        (-1 : Int)^k * (-1) * ((-1)^k * (-1)) = (-1)^k * (-1)^k := by grind
        _ = 1 := ih
  unfold factorialWeight
  simp only [Int.ofNat_eq_natCast, Int.toNat_natCast, nodal_factorial hn']
  have hEqu : (-1 : Int)^(h-n) * ifac n * ifac (h-n) *
      ((-1)^ (h-n) * factorial n * factorial (h-n)) =
    ((-1)^ (h-n) * (-1)^ (h-n)) * ((factorial n * ifac n) * (factorial (h-n) * ifac (h-n))) := by
    grind
  rw [hEqu, he, Int.one_mul]
  simpa only [Int.one_mul] using congr_mul (hInv n hn') (hInv (h-n) (by omega))

/-- The backward batch-inverse step takes the inverse of prefix*entry and
produces the entry inverse and the inverse of the shorter prefix. -/
theorem batch_inverse_step {m headProd entry inverse : Int}
    (h : Cong m ((headProd*entry)*inverse) 1) :
    Cong m (entry*(inverse*headProd)) 1 ∧ Cong m (headProd*(inverse*entry)) 1 := by
  have hEntry : entry*(inverse*headProd) = (headProd*entry)*inverse := by grind
  have hPrefix : headProd*(inverse*entry) = (headProd*entry)*inverse := by grind
  exact ⟨hEntry ▸ h, hPrefix ▸ h⟩

/-- Remove the outgoing unit denominator and multiply the incoming denominator. -/
theorem rolling_factor_step {m old inverse rest incoming c : Int}
    (h : Cong m (old*inverse) 1) :
    Cong m ((c*(old*rest))*inverse*incoming) (c*(rest*incoming)) := by
  have he : (c*(old*rest))*inverse*incoming = (old*inverse)*(c*(rest*incoming)) := by grind
  rw [he]
  simpa only [Int.one_mul] using congr_mul h (congr_refl m (c*(rest*incoming)))

/-- The exact coefficient from the inverse-denominator array used for output j and source i.
This is the term of a mathematical convolution at coefficient degree+j. -/
theorem shift_index (s : InterpolationDenominators.Shift) {j i : Nat}
    (hj : j < s.count) (hi : i ≤ s.degree) :
    s.degree+j-i < s.degree+s.count ∧
    s.alpha + s.lambda * (((s.degree+j-i : Nat) : Int) - (s.degree : Int)) =
      s.alpha + s.lambda*j - s.lambda*i := by
  have he : (((s.degree+j-i : Nat) : Int) - (s.degree : Int)) = (j : Int)-i := by omega
  refine ⟨by omega, ?_⟩
  rw [he]
  grind

def shiftFormula (s : InterpolationDenominators.Shift) (j : Nat) (u : Int)
    (v : Int → Int) (ifac : Nat → Int) (inverseBatch : Nat → Int) : Int :=
  barycentric (grid s.degree) s.lambda (s.alpha+s.lambda*j) (u^s.degree) v
    (factorialWeight s.degree ifac) (fun i => inverseBatch (s.degree+j-i.toNat))

/-- The scalar algebra of one output of the GMP shift, using its actual normalized weights,
lambda inverse power, and inverse array index. -/
theorem shift_formula_progression (s : InterpolationDenominators.Shift) {m a step g u : Int}
    {v : Int → Int} {ifac inverseBatch : Nat → Int} {j : Nat} (hj : j < s.count)
    (hSamples : ∀ i ∈ grid s.degree, Cong m (v i) (progression a step s.degree (g*(s.lambda*i))))
    (hFactorial : ∀ k ≤ s.degree, Cong m (factorial k * ifac k) 1)
    (hScale : Cong m (s.lambda*u) 1)
    (hBatch : ∀ k < s.degree+s.count,
      Cong m ((s.alpha + s.lambda * ((k : Int)-(s.degree : Int))) * inverseBatch k) 1) :
    Cong m (shiftFormula s j u v ifac inverseBatch)
      (progression a step s.degree (g*(s.alpha+s.lambda*j))) := by
  apply translated_progression (nodes := grid s.degree) j (by simp [grid])
    (grid_nodup s.degree) hSamples (fun _ hi => factorial_weight_inverse hFactorial hi) hScale
  intro i hi
  obtain ⟨n, hn, rfl⟩ := List.mem_map.mp hi
  have hn' : n ≤ s.degree := by have := List.mem_range.mp hn; omega
  have hIdx := shift_index s hj hn'
  simpa only [Int.ofNat_eq_natCast, Int.toNat_natCast, hIdx.2] using hBatch (s.degree+j-n) hIdx.1

/-- One stage's last multiplication joins the two translated half-products. -/
theorem progression_split (a step x : Int) (h k : Nat) :
    progression a step (h+k) x =
      progression a step h x * progression a step k (x+(h : Int)) := by
  induction k with
  | zero => simp [progression]
  | succ k ih =>
    change (a + step*(x + ((h+k : Nat) : Int))) * progression a step (h+k) x =
      progression a step h x * ((a + step*(x+(h : Int)+(k : Int))) *
        progression a step k (x+(h : Int)))
    rw [ih, Int.natCast_add]
    grind

theorem stage_double {m a step x vl vr : Int} {h : Nat}
    (hl : Cong m vl (progression a step h x))
    (hr : Cong m vr (progression a step h (x+(h : Int)))) :
    Cong m (vl*vr) (progression a step (2*h) x) := by
  rw [Nat.two_mul, progression_split]
  exact congr_mul hl hr

end CompositeInterpolation
