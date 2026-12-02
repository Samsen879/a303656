import Std

namespace ValuationProduct

theorem sum_append (xs ys : List Rat) : (xs++ys).sum=xs.sum+ys.sum := by
  induction xs with
  | nil => simp [Rat.zero_add]
  | cons x xs ih => simp [ih,Rat.add_assoc]

theorem sum_scale (c : Rat) (xs : List Rat) :
    (xs.map (fun x => c*x)).sum=c*xs.sum := by
  induction xs with
  | nil => simp [Rat.mul_zero]
  | cons x xs ih => simp [ih,Rat.mul_add]

private theorem sum_flatMap (xs : List α) (f : α → List Rat) :
    (xs.flatMap f).sum=(xs.map (fun x => (f x).sum)).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [sum_append,ih]

private theorem sum_scaleRight (xs : List Rat) (c : Rat) :
    (xs.map (fun x => x*c)).sum=xs.sum*c := by
  simpa only [Rat.mul_comm c] using sum_scale c xs

/-- Choose one depth from each row, preserving the order of the rows. -/
def choices : List (List Nat) → List (List Nat)
  | [] => [[]]
  | ds::rows => ds.flatMap (fun d => (choices rows).map (List.cons d))

def product : List Rat → Rat
  | [] => 1
  | r::rs => r*product rs

@[simp] theorem product_nil : product []=1 := rfl
@[simp] theorem product_cons (r : Rat) (rs : List Rat) : product (r::rs)=r*product rs := rfl

abbrev WeightedRow := List Nat × (Nat → Rat)

def term (rows : List WeightedRow) (ds : List Nat) : Rat :=
  product (List.zipWith (fun r d => r.2 d) rows ds)

def rowSum (r : WeightedRow) : Rat := (r.1.map r.2).sum

theorem ordered_expansion (rows : List WeightedRow) :
    product (rows.map rowSum)=((choices (rows.map Prod.fst)).map (term rows)).sum := by
  induction rows with
  | nil => simp [choices,term,Rat.add_zero]
  | cons r rs ih =>
    simp only [List.map_cons,product_cons,choices,List.map_flatMap,List.map_map,
      sum_flatMap,Function.comp_def]
    have head (d : Nat) :
        ((choices (rs.map Prod.fst)).map (fun ds => term (r::rs) (d::ds))).sum=
          r.2 d * product (rs.map rowSum) := by
      rw [ih]
      simpa only [List.map_map,Function.comp_def,term,List.zipWith_cons_cons,product_cons] using
        (sum_scale (r.2 d) ((choices (rs.map Prod.fst)).map (term rs)))
    simp only [head,rowSum]
    simpa only [List.map_map,Function.comp_def] using
      (sum_scaleRight (r.1.map r.2) (product (rs.map rowSum))).symm

def depths (e : Nat) : List Nat := 0 :: (List.range (e-1)).map (·+2)

theorem mem_depths (d e : Nat) : d ∈ depths e ↔ d=0 ∨ (2≤d ∧ d≤e) := by
  simp only [depths,List.mem_cons,List.mem_map,List.mem_range]
  constructor
  · rintro (h | ⟨i,hi,rfl⟩)
    · exact Or.inl h
    · exact Or.inr ⟨by omega,by omega⟩
  · rintro (h | ⟨lo,hi⟩)
    · exact Or.inl h
    · exact Or.inr ⟨d-2,by omega,by omega⟩

theorem depth_one_excluded (e : Nat) : 1 ∉ depths e := by
  rw [mem_depths]
  omega

theorem shallow_depths (e : Nat) (h : e≤1) : depths e=[0] := by
  have hz : e-1=0 := by omega
  simp [depths,hz]

private theorem map_unique (f : α → β) {xs : List α}
    (inj : ∀ ⦃x y⦄, f x=f y → x=y) (h : xs.Nodup) : (xs.map f).Nodup :=
  List.pairwise_map.mpr (h.imp (fun ne eq => ne (inj eq)))

theorem depths_unique (e : Nat) : (depths e).Nodup := by
  simp only [depths,List.nodup_cons,List.mem_map,List.mem_range]
  refine ⟨?_,map_unique (·+2) (fun {a b} h => by change a+2=b+2 at h; omega) List.nodup_range⟩
  rintro ⟨i,hi,eq⟩
  omega

def Legal : List Nat → List Nat → Prop
  | [],[] => True
  | e::es,d::ds => (d=0 ∨ (2≤d ∧ d≤e)) ∧ Legal es ds
  | _,_ => False

theorem choices_legal (bounds ds : List Nat) :
    ds ∈ choices (bounds.map depths) ↔ Legal bounds ds := by
  induction bounds generalizing ds with
  | nil => cases ds <;> simp [choices,Legal]
  | cons e es ih =>
    cases ds with
    | nil => simp [choices,Legal,List.mem_flatMap,List.mem_map]
    | cons d ds =>
      simp [choices,Legal,List.mem_flatMap,List.mem_map,mem_depths,ih] <;> grind only

theorem choices_unique (options : List (List Nat))
    (nodup : ∀ ds ∈ options, (ds : List Nat).Nodup) : (choices options).Nodup := by
  induction options with
  | nil => simp [choices]
  | cons row rest ih =>
    apply List.pairwise_flatMap.mpr
    constructor
    · intro d _
      exact map_unique (List.cons d) (fun {_ _} eq => (List.cons.inj eq).2)
        (ih (fun ds h => nodup ds (List.mem_cons_of_mem _ h)))
    · apply (nodup row (List.mem_cons_self ..)).imp
      intro d f ne x hx y hy eq
      obtain ⟨a,_,rfl⟩ := List.mem_map.mp hx
      obtain ⟨b,_,rfl⟩ := List.mem_map.mp hy
      exact ne (List.cons.inj eq).1

theorem bounded_choices_unique (bounds : List Nat) :
    (choices (bounds.map depths)).Nodup := by
  apply choices_unique
  intro ds h
  obtain ⟨e,_,rfl⟩ := List.mem_map.mp h
  exact depths_unique e

theorem nonneg_term (rows : List WeightedRow) (ds : List Nat)
    (h : ∀ r ∈ rows, ∀ d, 0≤r.2 d) : 0≤term rows ds := by
  induction rows generalizing ds with
  | nil => change (0 : Rat)≤1; decide
  | cons r rs ih =>
    cases ds with
    | nil => change (0 : Rat)≤1; decide
    | cons d ds =>
      exact Rat.mul_nonneg (h r (List.mem_cons_self ..) d)
        (ih ds (fun s hs => h s (List.mem_cons_of_mem _ hs)))

end ValuationProduct
