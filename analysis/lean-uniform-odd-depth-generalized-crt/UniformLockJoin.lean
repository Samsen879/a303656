import UniformOddDepth
import CongruenceJoin

namespace UniformOddDepth

open CongruenceJoin

def Lock.toClass (w : Lock) : ResidueClass := ⟨w.modulus,w.shift+w.residue⟩

def solveLocks (ws : List Lock) : Option ResidueClass :=
  solve (ws.map Lock.toClass)

theorem solveLocks_correct (ws : List Lock) (x : Int) :
    solutionSet (solveLocks ws) x ↔ ∀ w∈ws, w.Fits x := by
  rw [solveLocks,solve_correct]
  constructor
  · intro h w hw
    exact (w.fits_iff_original_congr x).mpr (h w.toClass (List.mem_map.mpr ⟨w,hw,rfl⟩))
  · intro h c hc
    obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hc
    exact (w.fits_iff_original_congr x).mp (h w hw)

theorem solveLocks_seed {ws : List Lock} {c : ResidueClass}
    (h : solveLocks ws=some c) : ∀ w∈ws, w.Fits c.seed := by
  apply (solveLocks_correct ws c.seed).mp
  rw [h]
  rfl

/-- The solver's merged modulus is exactly the uniform progression step. -/
theorem solveLocks_modulus {ws : List Lock} {c : ResidueClass}
    (h : solveLocks ws=some c) : c.modulus=stride ws := by
  have he (rows : List Lock) :
      ((rows.map Lock.toClass).map ResidueClass.modulus).foldr Nat.lcm 1=stride rows := by
    induction rows with
    | nil => rfl
    | cons w tail ih =>
      simp only [List.map_cons,List.foldr_cons,Lock.toClass,stride,ih]
  exact (solve_modulus h).trans (he ws)

theorem solveLocks_none_iff (ws : List Lock) :
    solveLocks ws=none ↔ ¬ ∃ x : Int, ∀ w∈ws, w.Fits x := by
  constructor
  · intro h
    rintro ⟨x,hx⟩
    have hf := (solveLocks_correct ws x).mpr hx
    rwa [h] at hf
  · intro h
    cases hs : solveLocks ws with
    | none => rfl
    | some c => exact False.elim (h ⟨c.seed,solveLocks_seed hs⟩)

end UniformOddDepth

#print axioms UniformOddDepth.solveLocks_correct
#print axioms UniformOddDepth.solveLocks_seed
#print axioms UniformOddDepth.solveLocks_modulus
#print axioms UniformOddDepth.solveLocks_none_iff
