module

public import A303656lean.Zhat
public import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-! Statement layer for A2 and V. None of these propositions is
assumed by the F1–F7 proofs. The factorial sequence uses Local.f as is. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory

open Filter Topology

def finite (q : ℕ+) (x : Zhat) := Local.f q.val (proj q x).val

def fac (j : ℕ) : ℕ+ := ⟨j.factorial,Nat.factorial_pos _⟩

def along (j : ℕ) := finite (fac j)

/-- Fixed representative. Clipping to zero only matters off the convergence set. -/
def limit (x : Zhat) : ℝ := max 0 (limUnder atTop (fun j => along j x))

def Convergence : Prop :=
  MemLp limit 2 H ∧ (∫ x, limit x ∂H) = Real.pi ∧
  (∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))) ∧
  Tendsto (fun j => eLpNorm (fun x => along j x - limit x) 2 H) atTop (𝓝 0)

def zeroSet : Set Zhat := {x | limit x = 0}
def finiteZeros : Set Zhat := ⋃ q : ℕ+, {x | finite q x = 0}

/-- The almost-everywhere equality of zero sets in the A2 card. -/
def ZeroLaw : Prop := zeroSet =ᵐ[H] finiteZeros

def A2 : Prop := Convergence ∧ ZeroLaw

def POS : Prop := ∀ᵐ x ∂H, 0 < limit x

open scoped Classical

def countOn (S : ℕ → Prop) (s : Finset ℕ) : ℕ := (s.filter S).card

def windowOn (S : ℕ → Prop) (X : ℕ) : ℝ := (countOn S (Finset.Icc X (2*X)) : ℝ) / X

def rateOn (S : ℕ → Prop) (N : ℕ) : ℝ := (countOn S (Finset.Icc 1 N) : ℝ) / N

def window := windowOn IntCRT.exceptional
def initialRate := rateOn IntCRT.exceptional

def DensityZero : Prop := Tendsto initialRate atTop (𝓝 0)

/-- Lane V, closed window with X+1 entries and denominator X. -/
def V : Prop := limsup window atTop ≤ H.real zeroSet

end AC.Limit
