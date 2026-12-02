import LocalMass

namespace ValuationProduct.Ordinary

inductive Prime where
  | three | five
  deriving Repr, DecidableEq

def Prime.value : Prime → Nat
  | .three => 3
  | .five => 5

def Prime.zeroNormSize : Prime → Nat
  | .three => 1
  | .five => 9

def normSize (p : Prime) (isZero : Bool) : Nat := if isZero then p.zeroNormSize else 4

def ordinary (p : Prime) (e : Nat) (left right : Bool) : Factor :=
  ⟨p.value,e,normSize p left*normSize p right,left && right⟩

def residueFactor (p : Prime) (e s t j : Nat) : Factor :=
  ordinary p e (j%p.value==s%p.value) (j%p.value==t%p.value)

theorem base_three (e : Nat) (left right : Bool) :
    (ordinary .three e left right).base =
      if left && right then 0 else if left || right then 1/6 else 2/3 := by
  change (ordinary .three 0 left right).base = _
  cases left <;> cases right <;> decide +kernel

theorem base_five (e : Nat) (left right : Bool) :
    (ordinary .five e left right).base =
      if left && right then 2/3 else if left || right then 3/10 else 2/15 := by
  change (ordinary .five 0 left right).base = _
  cases left <;> cases right <;> decide +kernel

theorem ordinary_delta (p : Prime) (e : Nat) (left right : Bool) :
    (ordinary p e left right).delta = if left && right then 1 else 0 := rfl

theorem ordinary_valid (p : Prime) (e : Nat) (left right : Bool)
    (h : e=0 → (left && right)=false) : (ordinary p e left right).Valid := by
  refine ⟨?_,?_,?_⟩
  · change 1<p.value
    cases p <;> decide
  · change (ordinary p 0 left right).delta ≤ ((ordinary p 0 left right).normProduct : Rat)
    cases p <;> cases left <;> cases right <;> decide +kernel
  · intro he
    simp only [ordinary_delta,h he, Bool.false_eq_true, if_false]

theorem residue_valid (p : Prime) (e s t j : Nat)
    (h : e=0 → s%p.value≠t%p.value) : (residueFactor p e s t j).Valid := by
  apply ordinary_valid
  intro he
  have ne := h he
  cases hs : (j%p.value == s%p.value) <;> cases ht : (j%p.value == t%p.value) <;> simp_all

theorem shallow_controls :
    (ordinary .three 1 true true).closed=0 ∧
    (ordinary .five 1 true true).closed=2/3 ∧
    (ordinary .three 0 true false).closed=1/6 ∧
    (ordinary .five 0 false true).closed=3/10 := by
  decide +kernel

theorem misplaced_level_one_rejected :
    (ordinary .three 1 true true).closed ≠
      (ordinary .three 1 true true).base+(ordinary .three 1 true true).recip := by
  decide +kernel

-- Exact gap and chosen residue from the published finite verifier.
def fixtureGap : Nat := 20250
def atThree : Factor := residueFactor .three 4 2 (2+fixtureGap) 2
def atFive : Factor := residueFactor .five 3 2 (2+fixtureGap) 2
def fixtureFactors : List Factor := [atThree,atFive]

theorem fixture_depths :
    fixtureGap = 2*3^4*5^3 ∧ fixtureGap%3^4=0 ∧ fixtureGap%3^5≠0 ∧
      fixtureGap%5^3=0 ∧ fixtureGap%5^4≠0 := by
  decide +kernel

theorem high_local_values :
    atThree.geom=121/81 ∧ atThree.mass=13/121 ∧ atThree.closed=13/81 ∧
    atFive.geom=156/125 ∧ atFive.mass=67/117 ∧ atFive.closed=268/375 := by
  decide +kernel

theorem fixture_valid : ∀ f ∈ fixtureFactors, f.Valid := by
  intro f hf
  simp only [fixtureFactors,List.mem_cons,List.not_mem_nil,or_false] at hf
  rcases hf with rfl | rfl
  · apply residue_valid
    intro impossible
    omega
  · apply residue_valid
    intro impossible
    omega

theorem high_expanded :
    ((boundedChoices fixtureFactors).map (fun ds => (1/16 : Rat)*weightedTerm fixtureFactors ds)).sum =
      871/121500 := by
  rw [← finite_factorization fixtureFactors fixture_valid]
  decide +kernel

theorem high_choice_count :
    (boundedChoices fixtureFactors).length=12 ∧
      ((boundedChoices fixtureFactors).filter (fun ds => decide (0<weightedTerm fixtureFactors ds))).length=9 := by
  decide +kernel

end ValuationProduct.Ordinary
