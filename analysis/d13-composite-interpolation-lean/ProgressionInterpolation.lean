import CompositeInterpolation

namespace CompositeInterpolation

private theorem factors_scale (nodes : List Int) (lambda x : Int) :
    factors lambda (lambda * x) nodes = lambda ^ nodes.length * factors 1 x nodes := by
  induction nodes with
  | nil => simp [factors]
  | cons j js ih =>
    simp only [factors, ih, Int.one_mul, List.length_cons, Int.pow_succ]
    grind

theorem basis_at_scaled_node {nodes : List Int} {i : Int} {d : Nat}
    (hi : i ∈ nodes) (hLen : nodes.length = d+1) (lambda : Int) :
    basis nodes lambda i (lambda*i) = lambda^d * basis nodes 1 i i := by
  simp only [basis, factors_scale, List.length_erase_of_mem hi, hLen, Nat.add_sub_cancel]

theorem inverse_power {m lambda u : Int} (h : Cong m (lambda*u) 1) (d : Nat) :
    Cong m (u^d * lambda^d) 1 := by
  induction d with
  | zero => simpa using congr_refl m 1
  | succ d ih =>
    have he : u^(d+1) * lambda^(d+1) = (u^d * lambda^d) * (lambda*u) := by
      simp only [Int.pow_succ]
      grind
    rw [he]
    simpa only [Int.one_mul] using congr_mul ih h

private theorem unit_differences_of_weights {m lambda : Int} {nodes : List Int}
    {weights : Int → Int} (hN : nodes.Nodup)
    (hWeights : ∀ i ∈ nodes, Cong m (weights i * basis nodes lambda i (lambda*i)) 1) :
    nodes.Pairwise (fun i j => IsUnitMod m (lambda*j-lambda*i)) := by
  apply List.Pairwise.imp_of_mem (l := nodes) _ hN
  intro i j hi hj hNe
  have hErased : i ∈ nodes.erase j := (List.Nodup.mem_erase_iff hN).mpr ⟨hNe, hi⟩
  have hProd := factors_erase hErased lambda (lambda*j)
  have hw := hWeights j hj
  unfold basis at hw
  rw [hProd] at hw
  refine ⟨weights j * basis (nodes.erase j) lambda i (lambda*j), ?_⟩
  simpa only [Int.mul_left_comm (lambda * j - lambda * i) (weights j)] using hw

/-- Product of the target denominators times the weighted inverse-denominator sum.
The coefficient c supplies the inverse lambda^d factor. -/
def barycentric (nodes : List Int) (lambda t c : Int)
    (samples weights inverseDen : Int → Int) : Int :=
  (c * factors lambda t nodes) *
    sumMap (fun i => samples i * weights i * inverseDen i) nodes

/-- Exact algebra of the shift formula over integer residues, with explicit inverse witnesses. -/
theorem barycentric_correct {m lambda t c : Int} {d : Nat} {f samples weights inverseDen : Int → Int}
    (nodes : List Int) (hf : Degree d f) (hLen : nodes.length = d+1) (hN : nodes.Nodup)
    (hSamples : ∀ i ∈ nodes, Cong m (samples i) (f (lambda*i)))
    (hWeights : ∀ i ∈ nodes, Cong m (weights i * basis nodes 1 i i) 1)
    (hScale : Cong m (c * lambda^d) 1)
    (hTarget : ∀ i ∈ nodes, Cong m ((t - lambda*i) * inverseDen i) 1) :
    Cong m (barycentric nodes lambda t c samples weights inverseDen) (f t) := by
  have hScaled (i : Int) (hi : i ∈ nodes) :
      Cong m ((c * weights i) * basis nodes lambda i (lambda*i)) 1 := by
    rw [basis_at_scaled_node hi hLen]
    have he : (c * weights i) * (lambda^d * basis nodes 1 i i) =
        (c * lambda^d) * (weights i * basis nodes 1 i i) := by grind
    rw [he]
    simpa only [Int.one_mul] using congr_mul hScale (hWeights i hi)
  have hDiff := unit_differences_of_weights hN hScaled
  have hRight := interpolation nodes hf hLen hN hDiff hSamples hScaled t
  apply congr_trans ?_ hRight
  unfold barycentric interpolant
  rw [mul_sumMap]
  apply sumMap_congr
  intro i hi
  rw [factors_erase hi]
  have he : c * ((t - lambda * i) * basis nodes lambda i t) *
        (samples i * weights i * inverseDen i) =
      ((t - lambda*i) * inverseDen i) * (samples i * (c * weights i) * basis nodes lambda i t) := by
    grind
  rw [he]
  simpa only [Int.one_mul] using congr_mul (hTarget i hi) (congr_refl m _)

/-- P_h(X) = product of a + step*(X+i), 0 <= i < h. -/
def progression (a step : Int) : Nat → Int → Int
  | 0, _ => 1
  | h+1, x => (a + step * (x + (h : Int))) * progression a step h x

theorem degree_progression (a step g : Int) (h : Nat) :
    Degree h (fun x => progression a step h (g*x)) := by
  induction h with
  | zero => exact degree_const 0 1
  | succ h ih =>
    have he : (fun x => progression a step (h+1) (g*x)) =
        (fun x => (a + step*(h : Int) + (step*g)*x) * progression a step h (g*x)) := by
      funext x
      simp only [progression]
      grind
    rw [he]
    exact degree_affine_mul ih _ _

/-- Node values at physical stride g*lambda yield the translated progression product
at physical argument g*(alpha+lambda*j). A caller supplies checked inverse witnesses. -/
theorem translated_progression {m lambda alpha a step g u : Int} {h : Nat}
    {samples weights inverseDen : Int → Int}
    (nodes : List Int) (j : Nat) (hLen : nodes.length = h+1) (hN : nodes.Nodup)
    (hSamples : ∀ i ∈ nodes, Cong m (samples i) (progression a step h (g*(lambda*i))))
    (hWeights : ∀ i ∈ nodes, Cong m (weights i * basis nodes 1 i i) 1)
    (hScale : Cong m (lambda*u) 1)
    (hTarget : ∀ i ∈ nodes, Cong m ((alpha + lambda*j - lambda*i) * inverseDen i) 1) :
    Cong m
      (barycentric nodes lambda (alpha+lambda*j) (u^h) samples weights inverseDen)
      (progression a step h (g*(alpha+lambda*j))) :=
  barycentric_correct nodes (degree_progression a step g h) hLen hN hSamples hWeights
    (inverse_power hScale h) hTarget

end CompositeInterpolation
