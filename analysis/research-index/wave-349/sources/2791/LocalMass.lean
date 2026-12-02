import Ordered

namespace ValuationProduct

/-- Sum of n terms starting at the given exponent. -/
def powerSum (r : Rat) (start n : Nat) : Rat :=
  ((List.range n).map (fun i => r^(i+start))).sum

theorem powerSum_shift (r : Rat) (start n : Nat) :
    powerSum r (start+1) n=r*powerSum r start n := by
  unfold powerSum
  rw [← sum_scale,List.map_map]
  congr 1
  apply List.map_congr_left
  intro i _
  rw [← Nat.add_assoc,Rat.pow_succ,Rat.mul_comm]
  rfl

private theorem sum_nonneg (xs : List Rat) (h : ∀ v ∈ xs, 0≤v) : 0≤xs.sum := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    exact Rat.add_nonneg (h x (List.mem_cons_self ..))
      (ih (fun y hy => h y (List.mem_cons_of_mem _ hy)))

theorem powerSum_nonneg {r : Rat} (h : 0≤r) (start n : Nat) :
    0≤powerSum r start n := by
  apply sum_nonneg
  intro x hx
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
  exact Rat.pow_nonneg h

structure Factor where
  prime : Nat
  bound : Nat
  normProduct : Nat
  commonZero : Bool
  deriving Repr

def Factor.recip (f : Factor) : Rat := (f.prime : Rat)⁻¹
def Factor.delta (f : Factor) : Rat := if f.commonZero then 1 else 0
def Factor.squareMinus (f : Factor) : Rat := (f.prime*f.prime-1 : Nat)
def Factor.denominator (f : Factor) : Rat := (f.prime : Rat)*f.squareMinus

def Factor.geom (f : Factor) : Rat := 1+powerSum f.recip 1 f.bound
def Factor.base (f : Factor) : Rat := ((f.normProduct : Rat)-f.delta)/f.denominator

/-- The separate depth-zero clause is the unit-gap clause of the local mass. -/
def Factor.mass (f : Factor) : Rat :=
  if f.bound=0 then (f.normProduct : Rat)/f.denominator
  else
    ((f.normProduct : Rat) + f.delta *
      (f.squareMinus*powerSum f.recip 1 (f.bound-1)-1))/(f.denominator*f.geom)

def Factor.closed (f : Factor) : Rat :=
  f.base+f.delta*powerSum f.recip 2 (f.bound-1)

def Factor.coeff (f : Factor) (i : Nat) : Rat :=
  if i=0 then f.base else if 2≤i then f.delta*f.recip^i else 0

def Factor.multiplier (f : Factor) (i : Nat) : Rat :=
  if i=0 then f.base else if 2≤i then f.delta else 0

theorem coeff_as_multiplier (f : Factor) (i : Nat) :
    f.coeff i=f.multiplier i*f.recip^i := by
  by_cases h0 : i=0
  · subst i
    simp [Factor.coeff,Factor.multiplier]
  · by_cases hi : 2≤i <;> simp [Factor.coeff,Factor.multiplier,h0,hi,Rat.zero_mul]

def Factor.row (f : Factor) : WeightedRow := (depths f.bound,f.coeff)

def Factor.Valid (f : Factor) : Prop :=
  1<f.prime ∧ f.delta≤(f.normProduct : Rat) ∧ (f.bound=0 → f.delta=0)

private theorem squareMinus_pos (f : Factor) (h : 1<f.prime) : 0<f.squareMinus := by
  unfold Factor.squareMinus
  apply Rat.natCast_pos.mpr
  have ge : 2*2≤f.prime*f.prime := Nat.mul_le_mul (by omega) (by omega)
  omega

private theorem prime_pos (f : Factor) (h : 1<f.prime) : 0<(f.prime : Rat) :=
  Rat.natCast_pos.mpr (by omega)

private theorem recip_pos (f : Factor) (h : 1<f.prime) : 0<f.recip :=
  Rat.inv_pos.mpr (prime_pos f h)

theorem geom_pos (f : Factor) (h : 1<f.prime) : 0<f.geom := by
  have hs := powerSum_nonneg (Rat.le_of_lt (recip_pos f h)) 1 f.bound
  unfold Factor.geom
  grind

private theorem regroup (c d p k a s : Rat) (hk : k≠0) (hs : s≠0) :
    s*((c+d*(k*a-1))/(p*k*s))=(c-d)/(p*k)+d*(p⁻¹*a) := by
  rw [Rat.div_def,Rat.inv_mul_rev,Rat.inv_mul_rev,Rat.div_def,Rat.inv_mul_rev]
  have h1 := Rat.mul_inv_cancel k hk
  have h2 := Rat.mul_inv_cancel s hs
  grind

theorem local_mass_identity (f : Factor) (h : f.Valid) : f.geom*f.mass=f.closed := by
  by_cases h0 : f.bound=0
  · have hd := h.2.2 h0
    simp [Factor.geom,Factor.mass,h0,Factor.closed,Factor.base,hd,powerSum,
      Rat.one_mul,Rat.sub_eq_add_neg,Rat.add_zero,Rat.mul_zero]
    grind
  · have hs := Rat.ne_of_gt (geom_pos f h.1)
    have hk := Rat.ne_of_gt (squareMinus_pos f h.1)
    rw [Factor.mass,if_neg h0,Factor.closed,Factor.base,powerSum_shift f.recip 1]
    exact regroup _ _ _ _ _ _ hk hs

theorem coeff_one (f : Factor) : f.coeff 1=0 := by simp [Factor.coeff]

theorem row_sum_identity (f : Factor) : rowSum f.row=f.closed := by
  unfold rowSum Factor.row depths Factor.closed
  rw [List.map_cons,List.sum_cons]
  have tail :
      ((List.range (f.bound-1)).map (fun i => f.coeff (i+2))).sum =
        f.delta*powerSum f.recip 2 (f.bound-1) := by
    unfold powerSum
    rw [← sum_scale,List.map_map]
    congr 1
  rw [List.map_map]
  change f.coeff 0 + ((List.range (f.bound-1)).map (fun i => f.coeff (i+2))).sum = _
  rw [tail]
  simp [Factor.coeff]

theorem local_shallow (f : Factor) (h : f.Valid) (low : f.bound≤1) :
    f.geom*f.mass=f.base := by
  rw [local_mass_identity f h]
  have hz : f.bound-1=0 := by omega
  simp [Factor.closed,hz,powerSum,Rat.mul_zero,Rat.add_zero]

theorem coeff_nonneg (f : Factor) (valid : f.Valid) (d : Nat) : 0≤f.coeff d := by
  have hd : 0≤f.delta := by unfold Factor.delta; split <;> decide
  have den := Rat.mul_pos (prime_pos f valid.1) (squareMinus_pos f valid.1)
  unfold Factor.coeff
  split
  · exact Rat.mul_nonneg ((Rat.le_iff_sub_nonneg _ _).mp valid.2.1)
      (Rat.le_of_lt (Rat.inv_pos.mpr den))
  · split
    · exact Rat.mul_nonneg hd (Rat.pow_nonneg (Rat.le_of_lt (recip_pos f valid.1)))
    · decide

theorem product_geom_mass (fs : List Factor) :
    product (fs.map Factor.geom)*product (fs.map Factor.mass)=
      product (fs.map (fun f => f.geom*f.mass)) := by
  induction fs with
  | nil => simp
  | cons f fs ih =>
    simp only [List.map_cons,product_cons]
    rw [← ih]
    grind

def boundedChoices (fs : List Factor) : List (List Nat) :=
  choices ((fs.map Factor.bound).map depths)

def weightedTerm (fs : List Factor) (ds : List Nat) : Rat := term (fs.map Factor.row) ds

theorem finite_factorization (fs : List Factor) (valid : ∀ f ∈ fs, f.Valid)
    (residual : Rat) :
    residual*product (fs.map Factor.geom)*product (fs.map Factor.mass)=
      ((boundedChoices fs).map (fun ds => residual*weightedTerm fs ds)).sum := by
  rw [Rat.mul_assoc,product_geom_mass]
  have identifyRows : fs.map (fun f => f.geom*f.mass)=(fs.map Factor.row).map rowSum := by
    rw [List.map_map]
    apply List.map_congr_left
    intro f hf
    exact (local_mass_identity f (valid f hf)).trans (row_sum_identity f).symm
  rw [identifyRows,ordered_expansion,← sum_scale]
  simp [boundedChoices,weightedTerm,List.map_map,Function.comp_def,Factor.row]

theorem finite_term_nonneg (fs : List Factor) (valid : ∀ f ∈ fs, f.Valid)
    (ds : List Nat) (residual : Rat) (h : 0≤residual) :
    0≤residual*weightedTerm fs ds := by
  apply Rat.mul_nonneg h
  apply nonneg_term
  intro f hf d
  obtain ⟨r,mem,rfl⟩ := List.mem_map.mp hf
  exact coeff_nonneg r (valid r mem) d

end ValuationProduct
