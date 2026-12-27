module

public import A303656lean.PrimeMarginal

/-! Finite-prime filtration of A2. At level n we see the complete
coordinates over all primes ≤ n + 5. No prime powers are discarded when
forming the σ-algebra. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Finset

open Limit MeasureTheory Filter Topology
open scoped MeasureTheory

def primes (n : ℕ) := (range (n+6)).filter Nat.Prime

theorem primes_iff {n p : ℕ} : p ∈ primes n ↔ Nat.Prime p ∧ p ≤ n+5 := by
  rw [primes,mem_filter,mem_range,and_comm]
  exact and_congr_right fun _ => Nat.lt_succ_iff

theorem primes_prime (n : ℕ) : ∀ p ∈ primes n, Nat.Prime p :=
  fun _ h => (primes_iff.mp h).1

theorem primes_mono {m n : ℕ} (h : m ≤ n) : primes m ⊆ primes n := by
  intro p hp
  obtain ⟨hr,hh⟩ := primes_iff.mp hp
  exact primes_iff.mpr ⟨hr,by omega⟩

theorem primes_cover (q : ℕ+) : q.val.primeFactors ⊆ primes q.val := by
  intro p hp
  have he := Nat.le_of_dvd q.property (Nat.dvd_of_mem_primeFactors hp)
  exact primes_iff.mpr ⟨Nat.prime_of_mem_primeFactors hp,he.trans (Nat.le_add_right _ 5)⟩

def past : Filtration ℕ (inferInstance : MeasurableSpace Zhat) where
  seq n := coordinates (primes n)
  mono' := fun _ _ h => coordinates_mono (primes_mono h)
  le' := fun _ => coordinates_le _

theorem past_full : (⨆ n, past n) = (inferInstance : MeasurableSpace Zhat) := by
  apply le_antisymm (iSup_le fun _ => past.le _)
  apply residue_Borel.le.trans
  apply MeasurableSpace.generateFrom_le
  rintro t ⟨q,hq⟩
  exact ((classes_sub (primes_cover q)).trans (le_iSup (fun n => past n) q.val)) t hq

def modulus (n : ℕ) := panel (primes n) (primes_prime n)
def low (n : ℕ) := finite (modulus n)

theorem low_cond (n : ℕ) : H[limit | past n] =ᵐ[H] low n :=
  cond_complete (primes_prime n)

theorem low_visible (n : ℕ) : StronglyMeasurable[past n] (low n) :=
  (class_measurable (modulus n)).mono (classes_sub (panel_support (primes_prime n)))

theorem low_zeros :
    (⋃ n, {x | low n x = 0}) = finiteZeros := by
  ext x
  rw [finiteZeros,Set.mem_iUnion,Set.mem_iUnion]
  constructor
  · rintro ⟨n,hn⟩
    exact ⟨modulus n,hn⟩
  rintro ⟨q,hq⟩
  let n := q.val
  have hs := supported_mul (panel_support (primes_prime n)) (primes_cover q)
  have hh : Precision.cutoff (primes n) ∣ (modulus n*q).val := dvd_mul_right _ _
  have hu : q.val ∣ (modulus n*q).val := dvd_mul_left _ _
  refine ⟨n,?_⟩
  change finite (panel (primes n) (primes_prime n)) x = 0
  rw [← finite_stable (primes_prime n) hs hh]
  exact finite_zero_lift hu _ hq

theorem low_positive {x : Zhat} (hx : x ∈ K) (n : ℕ) : 0 < low n x := by
  apply lt_of_le_of_ne' (f_nonneg ..)
  intro he
  have h : x ∈ finiteZeros := Set.mem_iUnion.mpr ⟨modulus n,he⟩
  rw [support_finite] at h
  exact h hx

end AC.Precision
