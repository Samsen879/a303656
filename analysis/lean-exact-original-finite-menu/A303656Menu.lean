import Std

namespace A303656Menu

private def rootSearch (n : Nat) : Nat → Nat → Nat → Nat
  | 0,lo,_ => lo
  | fuel+1,lo,hi =>
    if hi≤lo+1 then lo
    else
      let mid := lo+(hi-lo)/2
      if mid*mid≤n then rootSearch n fuel mid hi else rootSearch n fuel lo mid

private theorem rootSearch_spec (n fuel lo hi : Nat)
    (hlt : lo<hi) (hlo : lo*lo≤n) (hhi : n<hi*hi)
    (hwidth : hi-lo≤2^fuel) :
    let r := rootSearch n fuel lo hi
    r*r≤n ∧ n<(r+1)*(r+1) := by
  induction fuel generalizing lo hi with
  | zero =>
    have h : hi=lo+1 := by simp at hwidth; omega
    simpa only [rootSearch,h] using And.intro hlo hhi
  | succ fuel ih =>
    by_cases h : hi≤lo+1
    · have he : hi=lo+1 := by omega
      simp only [rootSearch,if_pos h]
      exact ⟨hlo,he ▸ hhi⟩
    · let mid := lo+(hi-lo)/2
      have hmlo : lo<mid := by omega
      have hmhi : mid<hi := by omega
      have hwidth' : hi-lo≤2^fuel*2 := by simpa only [Nat.pow_succ] using hwidth
      have hleft : mid-lo≤2^fuel := by omega
      have hright : hi-mid≤2^fuel := by omega
      by_cases hm : mid*mid≤n
      · simpa only [rootSearch,if_neg h,if_pos hm,mid] using ih mid hi hmhi hm hhi hright
      · have hn : n<mid*mid := by omega
        simpa only [rootSearch,if_neg h,if_neg hm,mid] using ih lo mid hmlo hlo hn hleft

/-- Integer square root, using a bounded binary search with a proved bracket. -/
def isqrt (n : Nat) : Nat :=
  rootSearch n (n.log2+1) 0 (n+1)

theorem isqrt_spec (n : Nat) :
    (isqrt n)*(isqrt n)≤n ∧ n<(isqrt n+1)*(isqrt n+1) := by
  have hs : n+1≤(n+1)*(n+1) := by
    simpa only [Nat.one_mul] using Nat.mul_le_mul_right (n+1) (show 1≤n+1 by omega)
  have hw := Nat.lt_log2_self (n:=n)
  exact rootSearch_spec n (n.log2+1) 0 (n+1) (by omega) (by simp) (by omega) (by omega)

theorem square_cutoff (n x : Nat) : x*x≤n ↔ x≤isqrt n := by
  constructor
  · intro hx
    by_cases hl : x≤isqrt n
    · exact hl
    have hh : isqrt n+1≤x := by omega
    have hs := Nat.mul_self_le_mul_self hh
    have hb := (isqrt_spec n).2
    omega
  · intro hx
    exact Nat.le_trans (Nat.mul_self_le_mul_self hx) (isqrt_spec n).1

def isSquare (n : Nat) : Bool :=
  let x := isqrt n
  decide (x*x=n)

theorem isSquare_correct (n : Nat) : isSquare n=true ↔ ∃ y : Nat, n=y*y := by
  simp only [isSquare,decide_eq_true_eq]
  constructor
  · intro h
    exact ⟨isqrt n,h.symm⟩
  · rintro ⟨y,hy⟩
    have hb : y≤isqrt n := (square_cutoff n y).mp (by omega)
    have hle := Nat.mul_self_le_mul_self hb
    have hlo := (isqrt_spec n).1
    omega

/-- Enumerate one square coordinate and check the complementary square
    using the integer square root. The upper square-coordinate bound is inclusive. -/
def twoSquares (n : Nat) : Bool :=
  (List.range (isqrt n+1)).any (fun x => isSquare (n-x*x))

theorem twoSquares_correct (n : Nat) :
    twoSquares n=true ↔ ∃ x y : Nat, n=x*x+y*y := by
  simp only [twoSquares,List.any_eq_true,List.mem_range,isSquare_correct]
  constructor
  · rintro ⟨x,hx,y,hy⟩
    have hle : x*x≤n := (square_cutoff n x).mpr (by omega)
    exact ⟨x,y,by omega⟩
  · rintro ⟨x,y,h⟩
    have hle : x≤isqrt n := (square_cutoff n x).mp (by omega)
    exact ⟨x,by omega,y,by omega⟩

abbrev Label := Nat × Nat

def shift (cd : Label) : Nat := 3^cd.1+5^cd.2

/-- The exclusive common exponent bound for both bases. -/
def exponentCutoff (n : Nat) : Nat := n.log2+1

theorem exponent_lt_cutoff {b n e : Nat} (hb : 2≤b) (h : b^e≤n) :
    e<exponentCutoff n := by
  have h2 : 2^e≤n := Nat.le_trans (Nat.pow_le_pow_left hb _) h
  have hn : n≠0 := by have := Nat.pow_pos (a:=2) (n:=e) (by decide); omega
  have he := (Nat.le_log2 hn).mpr h2
  exact Nat.lt_succ_of_le he

/-- Every legal exponent pair occurs. Filtering uses the literal shift value
    and preserves distinct labels that give the same value. -/
def menu (n : Nat) : List Label :=
  let exponents := List.range (exponentCutoff n)
  (exponents.flatMap (fun c => exponents.map (fun d => (c,d)))).filter
    (fun cd => decide (shift cd≤n))

theorem mem_menu {n : Nat} {cd : Label} : cd∈menu n ↔ shift cd≤n := by
  rcases cd with ⟨c,d⟩
  simp only [menu,List.mem_filter,List.mem_flatMap,List.mem_range,List.mem_map,
    decide_eq_true_eq]
  constructor
  · exact And.right
  · intro hs
    have hc : 3^c≤n := Nat.le_trans (Nat.le_add_right _ _) hs
    have hd : 5^d≤n := Nat.le_trans (Nat.le_add_left _ _) hs
    exact ⟨⟨c,exponent_lt_cutoff (by decide) hc,d,
      exponent_lt_cutoff (by decide) hd,rfl⟩,hs⟩

def rowPass (n : Nat) (cd : Label) : Bool :=
  decide (shift cd≤n) && twoSquares (n-shift cd)

theorem rowPass_correct (n : Nat) (cd : Label) :
    rowPass n cd=true ↔ ∃ x y : Nat, n=x*x+y*y+shift cd := by
  simp only [rowPass,Bool.and_eq_true,decide_eq_true_eq,twoSquares_correct]
  constructor
  · rintro ⟨hs,x,y,h⟩
    exact ⟨x,y,by omega⟩
  · rintro ⟨x,y,h⟩
    exact ⟨by omega,x,y,by omega⟩

def checkRows (n : Nat) (rows : List Label) : Bool :=
  rows.any (rowPass n)

theorem checkRows_correct (n : Nat) (rows : List Label) :
    checkRows n rows=true ↔ ∃ cd ∈ rows, ∃ x y : Nat, n=x*x+y*y+shift cd := by
  simp only [checkRows,List.any_eq_true,rowPass_correct]

def Represents (n : Nat) : Prop := ∃ a b c d : Nat, n=a*a+b*b+3^c+5^d

def check (n : Nat) : Bool := checkRows n (menu n)

theorem check_correct (n : Nat) : check n=true ↔ Represents n := by
  rw [check,checkRows_correct]
  constructor
  · rintro ⟨⟨c,d⟩,_,a,b,h⟩
    exact ⟨a,b,c,d,by simpa only [shift,Nat.add_assoc] using h⟩
  · rintro ⟨a,b,c,d,h⟩
    have hs : shift (c,d)≤n := by
      change 3^c+5^d≤n
      omega
    exact ⟨(c,d),mem_menu.mpr hs,a,b,by simpa only [shift,Nat.add_assoc] using h⟩

/-- The pointwise local-to-global equivalence stated on the legal menu. -/
theorem represents_iff_residual (n : Nat) :
    Represents n ↔ ∃ cd ∈ menu n, ∃ x y : Nat, n-shift cd=x*x+y*y := by
  rw [← check_correct,check,checkRows_correct]
  constructor
  · rintro ⟨cd,hcd,x,y,h⟩
    exact ⟨cd,hcd,x,y,by omega⟩
  · rintro ⟨cd,hcd,x,y,h⟩
    have hs := mem_menu.mp hcd
    exact ⟨cd,hcd,x,y,by omega⟩

/-- A pointwise negative certificate must cover the whole legal menu. -/
theorem no_representation_iff_all_residuals_fail (n : Nat) :
    (¬ Represents n) ↔ ∀ cd ∈ menu n, twoSquares (n-shift cd)=false := by
  rw [represents_iff_residual]
  constructor
  · intro hn cd hcd
    cases h : twoSquares (n-shift cd) with
    | false => rfl
    | true => exact (hn ⟨cd,hcd,(twoSquares_correct _).mp h⟩).elim
  · intro hn
    rintro ⟨cd,hcd,he⟩
    have ht := (twoSquares_correct _).mpr he
    rw [hn cd hcd] at ht
    cases ht

def decideRepresentation (n : Nat) : Decidable (Represents n) :=
  decidable_of_iff (check n=true) (check_correct n)

def pruneShifts (rows : List Label) (excluded : List Nat) : List Label :=
  rows.filter (fun cd => !excluded.contains (shift cd))

theorem mem_pruneShifts {rows : List Label} {excluded : List Nat} {cd : Label} :
    cd∈pruneShifts rows excluded ↔ cd∈rows ∧ shift cd∉excluded := by
  simp [pruneShifts]

/-- Any certified exclusion by shift value can remove every label with that
    value. This holds for arbitrary lists, including repeated labels. -/
theorem pruneShifts_preserves (n : Nat) (rows : List Label) (excluded : List Nat)
    (hbad : ∀ s ∈ excluded, ¬ ∃ x y : Nat, n=x*x+y*y+s) :
    checkRows n (pruneShifts rows excluded)=checkRows n rows := by
  apply Bool.eq_iff_iff.mpr
  simp only [checkRows_correct]
  constructor
  · rintro ⟨cd,hcd,hr⟩
    exact ⟨cd,(mem_pruneShifts.mp hcd).1,hr⟩
  · rintro ⟨cd,hcd,hr⟩
    have hkeep : shift cd∉excluded := fun h => hbad _ h hr
    exact ⟨cd,mem_pruneShifts.mpr ⟨hcd,hkeep⟩,hr⟩

theorem small_controls :
    check 0=false ∧ check 1=false ∧ check 2=true ∧
    twoSquares 0=true ∧ twoSquares 3=false ∧ isSquare 25=true ∧ isSquare 26=false := by decide

/-- An oversized shift would pass a residual-only check at zero. The literal
    shift guard rejects it and retains the equality endpoint. -/
theorem literal_endpoint_control :
    twoSquares (1-shift (0,0))=true ∧ rowPass 1 (0,0)=false ∧ rowPass 2 (0,0)=true := by decide

theorem repeated_value_control :
    (1,2)∈menu 28 ∧ (3,0)∈menu 28 ∧ shift (1,2)=28 ∧ shift (3,0)=28 := by decide

end A303656Menu

#print axioms A303656Menu.isqrt_spec
#print axioms A303656Menu.square_cutoff
#print axioms A303656Menu.twoSquares_correct
#print axioms A303656Menu.exponent_lt_cutoff
#print axioms A303656Menu.mem_menu
#print axioms A303656Menu.rowPass_correct
#print axioms A303656Menu.checkRows_correct
#print axioms A303656Menu.check_correct
#print axioms A303656Menu.represents_iff_residual
#print axioms A303656Menu.no_representation_iff_all_residuals_fail
#print axioms A303656Menu.pruneShifts_preserves
#print axioms A303656Menu.small_controls
#print axioms A303656Menu.literal_endpoint_control
#print axioms A303656Menu.repeated_value_control
