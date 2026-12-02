import LiftChart

namespace SingularLift

/-- Each loop variable ranges over the canonical representatives 0,...,q−1. -/
def gridRow (q a : Nat) : List Matrix :=
  (List.range q).flatMap (fun (b : Nat) => (List.range q).flatMap (fun (c : Nat) =>
    (List.range q).map (fun (d : Nat) => ⟨(a : Int),(b : Int),(c : Int),(d : Int)⟩)))

def rowNorms (q : Nat) (H : Int) (a : Nat) : List Nat :=
  (gridRow q a).filterMap (fun m =>
    if m.det%(q : Int)=H%(q : Int) then some (m.frob%(q : Int)).toNat else none)

def histogram (q : Nat) (vals : List Nat) : List Nat :=
  vals.foldr (fun x acc => acc.modify x (·+1)) (List.replicate q 0)

theorem histogram_exact (q : Nat) (vals : List Nat) {r : Nat} (hr : r<q) :
    (histogram q vals)[r]? = some (vals.count r) := by
  induction vals with
  | nil => simp [histogram,hr]
  | cons x xs ih =>
    change ((histogram q xs).modify x (·+1))[r]? = some ((x::xs).count r)
    by_cases eq : x=r
    · subst x
      simp [ih]
    · simp [List.getElem?_modify_ne _ _ eq,ih,List.count_cons_of_ne eq]

def rowHist (H : Int) (a : Nat) : List Nat := histogram 9 (rowNorms 9 H a)

def colSum (rows : List (List Nat)) (r : Nat) : Nat :=
  (rows.map (fun row => row[r]?.getD 0)).sum

def normBin9 (H : Int) (r : Fin 9) : Nat :=
  colSum ((List.range 9).map (rowHist H)) r.val

theorem normBin9_exact (H : Int) (r : Fin 9) :
    normBin9 H r = ((List.range 9).flatMap (rowNorms 9 H)).count r.val := by
  simp only [normBin9,colSum,List.map_map,Function.comp_def,rowHist,
    histogram_exact _ _ r.isLt,Option.getD_some,List.count_flatMap]

def normProfile9 (H : Int) : List Nat := (List.finRange 9).map (normBin9 H)

def squares9 : List Nat :=
  (List.range 9).flatMap (fun x => (List.range 9).map (fun y => (x*x+y*y)%9))

def vectorProfile9 : List Nat := histogram 9 squares9

theorem vectorNormCounts : vectorProfile9=[9,12,12,0,12,12,0,12,12] := by
  decide +kernel

def all3 : List Matrix := (List.range 3).flatMap (gridRow 3)

def singularNorms3 (nonzero : Bool) : List Nat :=
  all3.filterMap (fun m =>
    if m.det%3=0 ∧ (!nonzero ∨ m≠zero) then some (m.frob%3).toNat else none)

def rawProfile3 : List Nat := histogram 3 (singularNorms3 false)
def liftableProfile3 : List Nat := histogram 3 (singularNorms3 true)

theorem raw_and_liftable : rawProfile3=[1,16,16] ∧ liftableProfile3=[0,16,16] := by
  decide +kernel

end SingularLift
