import ValuationShells

open MovingOffset.ClockLift MovingOffset.ValuationShells

namespace ValuationShellControls

def affine (a : Int) (n : Nat) : Int := (n : Int) + a

def F : Nat → Int := affine (-26)

def alternate : Nat → Int := affine 1

def row : Nat → Int := fiber F 3 1 2

def alternateRow : Nat → Int := fiber alternate 3 1 2

theorem affineTaylor (a : Int) (p depth : Nat) : TaylorThrough (affine a) p 0 depth 1 := by
  intro i _ r k
  have h : affine a (r+p^i*k) = affine a r + (p : Int)^i*1*(k : Int) := by
    simp only [affine, Int.natCast_add, Int.natCast_mul, Int.natCast_pow, Int.mul_one]
    omega
  rw [Nat.zero_add, h]
  exact Congruent.refl _ _

theorem parentClass : RootClass F 3 0 1 2 := by
  refine ⟨by decide, ?_⟩
  intro t
  change Congruent 3 (t : Int) 26 ↔ t % 3 = 2
  rw [congruent_iff_remainder, show (26 : Int) % 3 = 2 by decide]
  change (t : Int) % ((3 : Nat) : Int) = ((2 : Nat) : Int) ↔ t % 3 = 2
  rw [← Int.natCast_emod, Int.natCast_inj]

theorem capClass : RootClass F 3 0 3 26 := by
  refine ⟨by decide, ?_⟩
  intro t
  change Congruent 27 (t : Int) 26 ↔ t % 27 = 26
  rw [congruent_iff_remainder, show (26 : Int) % 27 = 26 by decide]
  change (t : Int) % ((27 : Nat) : Int) = ((26 : Nat) : Int) ↔ t % 27 = 26
  rw [← Int.natCast_emod, Int.natCast_inj]

/-- The genuine Taylor bridge proves the three counts in every shifted window. -/
theorem positiveControl (start : Nat) :
    countWindow start 9 (exactPower row 3 1) = 6 ∧
    countWindow start 9 (exactPower row 3 2) = 2 ∧
    countWindow start 9 (atLeast row 3 3) = 1 := by
  obtain ⟨r, hr, counts⟩ := finiteRootFiberShellsFromTaylor F 3 0 1 2 1 1
    (by decide) (by decide) (by decide) (by decide) (affineTaylor (-26) 3 3)
  have hroot := hr.unique parentClass
  subst r
  obtain ⟨shells, cap⟩ := counts start
  exact ⟨shells 0 (by decide), shells 1 (by decide), cap⟩

theorem capPrefix (n : Nat) :
    countPrefix n (atLeast row 3 3) = n / 9 + if 8 < n % 9 then 1 else 0 := by
  have h := restrictToFiber (i := 2) (by decide) parentClass capClass
  exact rootPrefix h n

/-- The cap index is exactly 8. The lower endpoint and the extra upper
endpoint are both in the first shell. -/
theorem endpointControls :
    countWindow 0 8 (atLeast row 3 3) = 0 ∧
    countWindow 0 9 (atLeast row 3 3) = 1 ∧
    countWindow 0 9 (exactPower row 3 1) = 6 ∧
    countWindow 0 10 (exactPower row 3 1) = 7 ∧
    countWindow 1 8 (exactPower row 3 1) = 5 ∧
    countWindow 1 9 (exactPower row 3 1) = 6 := by
  decide +kernel

theorem equalThroughCap (e : Nat) (he : e ≤ 3) (k : Nat) :
    atLeast row 3 e k = atLeast alternateRow 3 e k := by
  have hd : (3 : Int)^e ∣ (27 : Int) := by
    calc
      (3 : Int)^e ∣ (3 : Int)^(e+(3-e)) := by rw [Int.pow_add]; exact Int.dvd_mul_right _ _
      _ = 27 := by rw [Nat.add_sub_of_le he]; decide
  have hdiff : row k - alternateRow k = -(27 : Int) := by
    unfold row alternateRow fiber F alternate affine
    omega
  have h : Congruent ((3 : Int)^e) (row k) (alternateRow k) := by
    unfold Congruent
    rw [hdiff]
    exact Int.dvd_neg.mpr hd
  exact decide_eq_decide.mpr h.dvd_iff

/-- Equal root data through depth three can have different exact
valuation in the unique terminal class. -/
theorem capIsNotAnExactShell :
    (∀ e ≤ 3, ∀ k, atLeast row 3 e k = atLeast alternateRow 3 e k) ∧
    row 8 = 0 ∧ alternateRow 8 = 27 ∧
    exactPower row 3 3 8 = false ∧ exactPower alternateRow 3 3 8 = true :=
  ⟨equalThroughCap, by decide +kernel⟩

end ValuationShellControls

#print axioms MovingOffset.ValuationShells.countMod_prefix
#print axioms MovingOffset.ValuationShells.countMod_window
#print axioms MovingOffset.ValuationShells.rootPrefix
#print axioms MovingOffset.ValuationShells.shellPrefix
#print axioms MovingOffset.ValuationShells.shellWindowExact
#print axioms MovingOffset.ValuationShells.rootWindow
#print axioms MovingOffset.ValuationShells.shellWindow
#print axioms MovingOffset.ValuationShells.restrictToFiber
#print axioms MovingOffset.ValuationShells.finiteRootFiberShells
#print axioms MovingOffset.ValuationShells.finiteRootFiberShellsFromTaylor
#print axioms ValuationShellControls.positiveControl
#print axioms ValuationShellControls.capPrefix
#print axioms ValuationShellControls.endpointControls
#print axioms ValuationShellControls.capIsNotAnExactShell
