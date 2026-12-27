module

public import A303656lean.FibreExample
public import A303656lean.ScheduleC

/-! A panel with two active labels in one round, so the order of the pair matters. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset

abbrev square9 : Grid := ⟨9,9,by decide,by decide⟩
def both : Panel := {p7, p19}
def targets : Targets := fun p => if p = p7 then 3 else 1

theorem ne719 : p7 ≠ p19 := by decide

theorem sq19 : p19.grid = square9 := by
  simp [IP.grid, periods19.1, periods19.2, square9]

theorem primes19 : p19.grid.primes = {3} := by
  rw [sq19, primes_eq]
  change Nat.primeFactors 9 ∪ Nat.primeFactors 9 = _
  rw [union_self, show 9 = 3 ^ 2 by rfl, Nat.primeFactors_prime_pow (by decide) (by decide)]

theorem top19 : p19.grid.top = 3 := by
  rw [top, primes19]
  decide

theorem fac9 : Nat.factorization 9 3 = 2 := by
  have e (i : ℕ) := (by decide : Nat.Prime 3).pow_dvd_iff_le_factorization (k := i) (by decide : 9 ≠ 0)
  have hl : 2 ≤ Nat.factorization 9 3 := (e 2).mp (by decide)
  have hu : ¬3 ≤ Nat.factorization 9 3 := mt (e 3).mpr (by decide)
  omega

theorem primary19 : p19.grid.primary 3 = square9 := by
  rw [sq19]
  simp [primary, square9, fac9]

theorem low19 : p19.grid.low 3 = ⟨1,1,by decide,by decide⟩ := by
  rw [sq19]
  simp [low, fac9]

theorem ambient_both : ambient both = square9 := by
  simp only [ambient, both, lcm_insert, lcm_singleton, periods7.1, periods7.2,
    periods19.1, periods19.2]
  rfl

theorem both_at : ∀ p ∈ both, p.grid.top = 3 := by
  simp [both, top7, top19]

theorem lower7 : p7.grid.lower 3 = ∅ := by
  simp [lower,primes7]

theorem lower19 : p19.grid.lower 3 = ∅ := by
  simp [lower,primes19]

theorem round3 {V : Panel} (hv : V ⊆ both) : roundAt IP.grid V 3 = V :=
  filter_true_of_mem fun p hp => both_at p (hv hp)

theorem bill3 {V : Panel} (hv : V ⊆ both) (hn : V.Nonempty) :
    tailBill V = 4 / 3 * Psi IP.grid V schedC periodWeight 3 := by
  have ht : tops V = {3} := by
    ext j
    rw [tops,mem_image,mem_singleton]
    constructor
    · rintro ⟨p,hp,rfl⟩
      exact both_at p (hv hp)
    · rintro rfl
      obtain ⟨p,hp⟩ := hn
      exact ⟨p,hp,both_at p (hv hp)⟩
  rw [tailBill,bill,ht,sum_singleton]
  norm_num [κ,schedC]

theorem seven_sub : ({p7} : Panel) ⊆ both := by simp [both]
theorem nineteen_sub : ({p19} : Panel) ⊆ both := by simp [both]

theorem bill7 : tailBill {p7} = 4 / 27 := by
  rw [bill3 seven_sub (singleton_nonempty _),Psi,psi,round3 seven_sub]
  simp only [sum_singleton, erase_singleton, sum_empty,add_zero,lower7,primary7,periodWeight]
  rw [square7]
  norm_num [infl,H,square3]

theorem bill19 : tailBill {p19} = 4 / 243 := by
  rw [bill3 nineteen_sub (singleton_nonempty _),Psi,psi,round3 nineteen_sub]
  simp only [sum_singleton, erase_singleton, sum_empty,add_zero,lower19,primary19,periodWeight]
  rw [sq19]
  norm_num [infl,H,square9]

theorem both_price : tailBill both = 64 / 243 := by
  rw [bill3 (V := both) (Subset.refl _) (by simp [both]),Psi,psi,round3 (Subset.refl _)]
  have e₁ : both.erase p7 = {p19} := by simp [both,ne719]
  have e₂ : both.erase p19 = {p7} := by rw [both,pair_comm]; simp [ne719.symm]
  have sum2 (f : IP → ℝ) : ∑ p ∈ both, f p = f p7 + f p19 := by
    rw [both, sum_insert (by simp [ne719]),sum_singleton]
  simp only [sum2,e₁,e₂,sum_singleton,lower7,lower19,primary7,primary19,periodWeight,
    C,shared,low7,low19]
  rw [square7,sq19]
  norm_num [infl,H,square3,square9,pairCap,common,quotientH,size,min_def]

theorem initial7 : initial 7 = {p7} := by
  ext p
  rw [mem_initial,mem_singleton]
  constructor
  · intro hp
    exact Subtype.ext (le_antisymm hp p.ge_seven)
  · rintro rfl
    decide

theorem certificate7 :
    tailBill (initial 7) ≤ 892035 / 1000000 ∧ Avoids (0,0) {p7} targets := by
  have h : tailBill (initial 7) ≤ 892035 / 1000000 := by
    rw [initial7,bill7]
    norm_num
  exact ⟨h,finite_certificate 7 h _ _ (by simp [p7]) _⟩

end AC.Small
