import Algebra

namespace SplitFive

def digits : List F5 := List.finRange 5

def vectors : List (Vec F5) := digits.flatMap (fun x => digits.map (Vec.mk x))

def matrices : List (Matrix F5) :=
  digits.flatMap (fun a => digits.flatMap (fun b => digits.flatMap (fun c =>
    digits.map (Matrix.mk a b c))))

private theorem unique_digits : digits.Nodup := by decide +kernel

private theorem map_unique {xs : List α} {f : α → β} (h : xs.Nodup)
    (inj : ∀ ⦃x y⦄, f x=f y → x=y) : (xs.map f).Nodup :=
  List.pairwise_map.mpr (h.imp (fun ne eq => ne (inj eq)))

private theorem groups_unique {xs : List α} {rows : α → List β} (readKey : β → α)
    (h : xs.Nodup) (each : ∀ a, (rows a).Nodup)
    (key : ∀ a x, x ∈ rows a → readKey x=a) : (xs.flatMap rows).Nodup :=
  List.pairwise_flatMap.mpr ⟨fun a _ => each a,h.imp (fun {a b} ne x hx y hy eq =>
    ne ((key a x hx).symm.trans ((congrArg readKey eq).trans (key b y hy))))⟩

theorem all_vectors_once : vectors.Nodup ∧ ∀ v : Vec F5, v ∈ vectors := by
  constructor
  · apply groups_unique Vec.x unique_digits
    · intro x
      exact map_unique unique_digits (fun {_ _} eq => congrArg Vec.y eq)
    · intro x w h
      obtain ⟨y,_,rfl⟩ := List.mem_map.mp h
      rfl
  · intro v
    exact List.mem_flatMap.mpr ⟨v.x,List.mem_finRange v.x,
      List.mem_map.mpr ⟨v.y,List.mem_finRange v.y,by cases v; rfl⟩⟩

theorem all_matrices_once : matrices.Nodup ∧ ∀ m : Matrix F5, m ∈ matrices := by
  constructor
  · apply groups_unique Matrix.a unique_digits
    · intro a
      apply groups_unique Matrix.b unique_digits
      · intro b
        apply groups_unique Matrix.c unique_digits
        · intro c
          exact map_unique unique_digits (fun {_ _} eq => congrArg Matrix.d eq)
        · intro c x h
          obtain ⟨d,_,rfl⟩ := List.mem_map.mp h
          rfl
      · intro b x h
        obtain ⟨c,_,h⟩ := List.mem_flatMap.mp h
        obtain ⟨d,_,rfl⟩ := List.mem_map.mp h
        rfl
    · intro a x h
      obtain ⟨b,_,h⟩ := List.mem_flatMap.mp h
      obtain ⟨c,_,h⟩ := List.mem_flatMap.mp h
      obtain ⟨d,_,rfl⟩ := List.mem_map.mp h
      rfl
  · intro m
    exact List.mem_flatMap.mpr ⟨m.a,List.mem_finRange m.a,List.mem_flatMap.mpr
      ⟨m.b,List.mem_finRange m.b,List.mem_flatMap.mpr
        ⟨m.c,List.mem_finRange m.c,List.mem_map.mpr ⟨m.d,List.mem_finRange m.d,by cases m; rfl⟩⟩⟩⟩

def vecNorms : List Nat := vectors.map (fun v => v.norm.val)

def rawNorms (d : F5) : List Nat :=
  matrices.filterMap (fun m => if m.det=d then some m.frob.val else none)

def rankOneNorms : List Nat :=
  matrices.filterMap (fun m => if m.det=0 ∧ m≠zeroMatrix then some m.frob.val else none)

def hist (values : List Nat) : List Nat :=
  values.foldr (fun k tally => tally.modify k (·+1)) (List.replicate 5 0)

theorem hist_read (values : List Nat) (r : F5) :
    (hist values)[r.val]?=some (values.count r.val) := by
  induction values with
  | nil =>
    simp only [hist,List.foldr_nil,List.count_nil]
    exact List.getElem?_replicate_of_lt r.isLt
  | cons x xs ih =>
    change ((hist xs).modify x (·+1))[r.val]? = some ((x::xs).count r.val)
    by_cases eq : x=r.val
    · subst x
      simp [ih]
    · simp [List.getElem?_modify_ne _ _ eq,ih,List.count_cons_of_ne eq]

def vectorBin (r : F5) : Nat := vecNorms.count r.val

def rawBin (d r : F5) : Nat := (rawNorms d).count r.val

def rankOneBin (r : F5) : Nat := rankOneNorms.count r.val

theorem vectorProfile : hist vecNorms=[9,4,4,4,4] := by decide +kernel

theorem nonzeroIsotropicCount :
    (vectors.countP (fun v => decide (v.norm=0 ∧ v≠zeroVec)))=8 := by
  decide +kernel

theorem rankOneProfile : hist rankOneNorms=[80,16,16,16,16] := by decide +kernel

theorem rawTable :
    digits.map (fun d => hist (rawNorms d)) =
      [[81,16,16,16,16],[16,16,36,36,16],[16,36,16,16,36],
       [16,36,16,16,36],[16,16,36,36,16]] := by
  decide +kernel

def rawExpected (d r : F5) : Nat :=
  if d=0 then (if r=0 then 81 else 16)
  else if r=2*d ∨ r=0-2*d then 36 else 16

theorem vectorBin_formula (r : F5) : vectorBin r=if r=0 then 9 else 4 := by
  have h : ∀ i : F5, ([9,4,4,4,4] : List Nat)[i.val]?=some (if i=0 then 9 else 4) := by decide +kernel
  have read := hist_read vecNorms r
  rw [vectorProfile,h] at read
  exact (Option.some.inj read).symm

theorem rankOneBin_formula (r : F5) : rankOneBin r=if r=0 then 80 else 16 := by
  have h : ∀ i : F5, ([80,16,16,16,16] : List Nat)[i.val]?=some (if i=0 then 80 else 16) := by decide +kernel
  have read := hist_read rankOneNorms r
  rw [rankOneProfile,h] at read
  exact (Option.some.inj read).symm

theorem rawBin_formula (d r : F5) : rawBin d r=rawExpected d r := by
  have lookup : ∀ i j : F5,
      (([[81,16,16,16,16],[16,16,36,36,16],[16,36,16,16,36],
          [16,36,16,16,36],[16,16,36,36,16]] : List (List Nat))[i.val]?.getD [])[j.val]?=
        some (rawExpected i j) := by decide +kernel
  have present : (digits.map (fun i => hist (rawNorms i)))[d.val]?=some (hist (rawNorms d)) := by
    simp only [List.getElem?_map,digits]
    have hd : d.val<(List.finRange 5).length := by rw [List.length_finRange]; exact d.isLt
    rw [List.getElem?_eq_getElem hd]
    simp
  have h := hist_read (rawNorms d) r
  have row := lookup d r
  rw [← rawTable,present,Option.getD_some,h] at row
  exact Option.some.inj row

def Chart.frobAt (k : Chart) (d s j : F5) : F5 :=
  match k with
  | .even => j-s-2*d
  | .odd => 2*(j-s-d)

def physical (k : Chart) (d s j : F5) : Nat := rawBin d (k.frobAt d s j)

def physicalRankOne (k : Chart) (s j : F5) : Nat := rankOneBin (k.frobAt 0 s j)

theorem norm_product (k : Chart) (d s j : F5) :
    physical k d s j=vectorBin (j-s)*vectorBin (j-(s+k.gap d)) := by
  unfold physical
  rw [rawBin_formula,vectorBin_formula,vectorBin_formula]
  have scalar : ∀ d s j : F5,
      (rawExpected d (Chart.even.frobAt d s j)=
        (if j-s=0 then 9 else 4)*(if j-(s+Chart.even.gap d)=0 then 9 else 4)) ∧
      (rawExpected d (Chart.odd.frobAt d s j)=
        (if j-s=0 then 9 else 4)*(if j-(s+Chart.odd.gap d)=0 then 9 else 4)) := by decide +kernel
  cases k
  · exact (scalar d s j).1
  · exact (scalar d s j).2

theorem unitFibers (k : Chart) (d s j : F5) (unit : d≠0) :
    physical k d s j=if j=s ∨ j=s+k.gap d then 36 else 16 := by
  rw [norm_product,vectorBin_formula,vectorBin_formula]
  have scalar : ∀ d s j : F5, d≠0 →
      ((if j-s=0 then 9 else 4)*(if j-(s+Chart.even.gap d)=0 then 9 else 4) =
        if j=s ∨ j=s+Chart.even.gap d then 36 else 16) ∧
      ((if j-s=0 then 9 else 4)*(if j-(s+Chart.odd.gap d)=0 then 9 else 4) =
        if j=s ∨ j=s+Chart.odd.gap d then 36 else 16) := by decide +kernel
  cases k
  · exact (scalar d s j unit).1
  · exact (scalar d s j unit).2

theorem singularRankOneFibers (k : Chart) (s j : F5) :
    physicalRankOne k s j=if j=s then 80 else 16 := by
  unfold physicalRankOne
  rw [rankOneBin_formula]
  have scalar : ∀ s j : F5,
      ((Chart.even.frobAt 0 s j=0) ↔ j=s) ∧ ((Chart.odd.frobAt 0 s j=0) ↔ j=s) := by decide +kernel
  cases k
  · simp only [(scalar s j).1]
  · simp only [(scalar s j).2]

end SplitFive
