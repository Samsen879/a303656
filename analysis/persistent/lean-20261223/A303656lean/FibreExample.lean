module

public import A303656lean.Slice
public import A303656lean.SmallPrimes

/-! The entire zero-target line in parity (0,1) at 7. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset

abbrev square3 : Grid := ⟨3,3,by decide,by decide⟩

theorem square7 : p7.grid = square3 := by
  simp [IP.grid, periods7.1, periods7.2, square3]

theorem primes7 : p7.grid.primes = {3} := by
  rw [square7, primes_eq]
  change Nat.primeFactors 3 ∪ Nat.primeFactors 3 = _
  rw [union_self, (by decide : Nat.Prime 3).primeFactors]

theorem top7 : p7.grid.top = 3 := by
  rw [top, primes7]
  decide

theorem primary7 : p7.grid.primary 3 = square3 := by
  rw [square7]
  simp [primary, square3, (by decide : Nat.Prime 3).factorization_self]

theorem low7 : p7.grid.low 3 = ⟨1,1,by decide,by decide⟩ := by
  rw [square7]
  simp [low, (by decide : Nat.Prime 3).factorization_self]

def k7 : p7.grid.Ix := ⟨3,by rw [primes7]; simp⟩

theorem seven_line :
    p7.fibre (0,1) 0 (0,1) ∧ p7.fibre (0,1) 0 (1,0) ∧ p7.fibre (0,1) 0 (2,2) ∧
    ¬p7.fibre (0,1) 0 (0,0) ∧
    (∀ a b b', p7.fibre (0,1) 0 (a,b) → p7.fibre (0,1) 0 (a,b') → b = b') ∧
    (∀ b : ℕ, value 7 (0,1) 0 b = 0 ↔ (b : ZMod p7.grid.g) = 1) := by
  have he (a b : ℕ) := p7.fibre_nat (0,1) 0 a b
  have h₁ := (he 0 1).mpr (by decide)
  have h₂ := (he 1 0).mpr (by decide)
  have h₃ := (he 2 2).mpr (by decide)
  have h₀ := mt (he 0 0).mp (by decide)
  norm_num only [Nat.cast_zero, Nat.cast_one, Nat.cast_ofNat] at h₁ h₂ h₃ h₀
  refine ⟨h₁,h₂,h₃,h₀,(p7.fibre_matching (0,1) 0).1,fun b => ?_⟩
  have hb := he 0 b
  rw [Nat.cast_zero] at hb
  refine hb.symm.trans ?_
  exact ⟨fun h => (p7.fibre_matching (0,1) 0).1 _ _ _ h h₁,fun e => e.symm ▸ h₁⟩

theorem seven_weight :
    p7.omega (0,1) 0 = 1/3 ∧ p7.weight (0,1) = 1/3 ∧
    p7.weight (0,0) = 2/9 ∧ p7.weight (0,1) = 1 / (p7.grid.H : ℝ) := by
  rw [IP.omega_eq, IP.weight_eq, IP.weight_eq, square7]
  have e₁ : fibreSize square3 p7.val (0,1) 0 = 3 := by decide
  have e₂ : largest square3 p7.val (0,1) = 3 := by decide
  have e₃ : largest square3 p7.val (0,0) = 2 := by decide
  rw [e₁,e₂,e₃]
  norm_num [size,H,square3]

theorem seven_count : ∀ u, p7.N (0,1) 0 3 u = 3 := by
  change ∀ u : (p7.grid.low 3).Torus, sliceCard p7.grid (p7.grid.low 3)
    (p7.grid.primary 3) u (fibreOn p7.grid p7.val (0,1) 0) = 3
  rw [primary7,low7,square7]
  decide

theorem seven_trace :
    (∀ u, p7.N (0,1) 0 3 u = min (p7.grid.primary 3).h (p7.grid.primary 3).g) ∧
    (∀ x, (fits_self p7.grid).tau k7 (p7.fibre (0,1) 0) x = 1 / 3) ∧
    avg ((fits_self p7.grid).tau k7 (p7.fibre (0,1) 0)) = 1 / 3 ∧
    avg (fun x => bit ((fits_self p7.grid).event (p7.fibre (0,1) 0) x)) = 1 / 3 := by
  have h := p7.trace_one (0,1) 0 (fits_self p7.grid) k7
  refine ⟨fun u => ?_,fun x => ?_,h.2.1.trans seven_weight.1,
    (p7.lifted_density _ _ (fits_self p7.grid)).trans seven_weight.1⟩
  · rw [seven_count, primary7]
    decide
  · rw [h.1 x, show k7.val = 3 by rfl, seven_count, primary7]
    norm_num [size,square3]

theorem seven_lift :
    let M : Grid := ⟨15,15,by decide,by decide⟩
    ∃ h : p7.grid.Fits M, p7.grid.size < M.size ∧
      avg (fun x => bit (h.event (p7.fibre (0,1) 0) x)) = 1 / 3 := by
  intro M
  have h : p7.grid.Fits M := by rw [square7, Fits]; decide
  refine ⟨h,?_,(p7.lifted_density (0,1) 0 h).trans seven_weight.1⟩
  rw [square7]
  decide

end AC.Small
