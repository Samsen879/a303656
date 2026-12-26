module

public import A303656lean.SievePass
public import A303656lean.Endpoint

/-! SHAPES §2. Full pass sequence and its use in (Y5). -/

@[expose] public noncomputable section

namespace AC.Sieve

open Finset

variable {R : Type*} [AddCommGroup R]

def initialArray (D : Finset ℕ) (w : ℕ → R) (l : ℕ) :=
  ∑ y ∈ D with l ∣ y, w y

/-- Any order of the primes works. The recursive call processes the tail first. -/
def run (r : ℕ) (x : ℕ → R) : List ℕ → ℕ → R
  | [] => x
  | q :: ps => pass r q (run r x ps)

theorem run_eq (D : Finset ℕ) (w : ℕ → R) {r : ℕ} {ps : List ℕ}
    (hn : ps.Nodup) (hp : ps.toFinset ⊆ r.primeFactors) :
    ∀ l ∈ r.divisors,
      run r (initialArray D w) ps l = batch D w r ps.toFinset l := by
  induction ps with
  | nil =>
    intro l _
    rw [run,List.toFinset_nil,batch_empty,initialArray]
  | cons q ps ih =>
    obtain ⟨hn,hn'⟩ := List.nodup_cons.mp hn
    rw [List.toFinset_cons,insert_subset_iff] at hp
    have hq := Nat.prime_of_mem_primeFactors hp.1
    intro l hl
    rw [run,pass_eq hq _ hl,List.toFinset_cons]
    exact delta_batch D w hp.2 hq (by simpa using hn) (ih hn' hp.2) hl

def compute (r : ℕ) (x : ℕ → R) := run r x r.primeFactors.toList

theorem compute_eq (D : Finset ℕ) (w : ℕ → R) {r l : ℕ} (hl : l ∈ r.divisors) :
    compute r (initialArray D w) l = ∑ y ∈ D with y.gcd r = l, w y := by
  have e := run_eq D w (nodup_toList r.primeFactors) (r := r) (by simp) l hl
  rw [toList_toFinset,batch_full D w hl] at e
  exact e

theorem intermediate_nonneg [PartialOrder R] [IsOrderedAddMonoid R]
    {D : Finset ℕ} {w : ℕ → R} (hw : ∀ y ∈ D, 0 ≤ w y)
    {r q l : ℕ} {ps : List ℕ} (hn : (q :: ps).Nodup)
    (hp : (q :: ps).toFinset ⊆ r.primeFactors) (i : ℕ) (hl : l ∈ r.divisors) :
    0 ≤ sweep r q ((order r q).take i) (run r (initialArray D w) ps) l := by
  obtain ⟨hn,hn'⟩ := List.nodup_cons.mp hn
  rw [List.toFinset_cons,insert_subset_iff] at hp
  exact pass_nonneg hw hp.2 (Nat.prime_of_mem_primeFactors hp.1)
    (by simpa using hn) (run_eq D w hn' hp.2) i hl

end AC.Sieve

namespace AC.Ratio

open Grid Finset

theorem Z_to_Y (D : Finset ℕ) (W : ℕ → ℝ) {r l : ℕ} (hl : l ∈ r.divisors) :
    Sieve.compute r (Z D W) l = Y D W r l := by
  exact Sieve.compute_eq D W hl

def Y5array (M q : ℕ) (C : Shape → ℕ → ℝ) (A : Grid) (s : Shape) :=
  κ (schedC q) * I (A.remD q) / A.H *
    ∑ l ∈ (A.remD q).divisors,
      Sieve.compute (A.remD q) (Z (lows M q) (W M q C s)) l / I (den A s q l) *
        four A s q l

theorem array_eq_Y5 (M q : ℕ) (C : Shape → ℕ → ℝ) (A : Grid) (s : Shape) :
    Y5array M q C A s = Y5 M q C A s := by
  exact congrArg (_ * ·) (sum_congr rfl fun _ hl => by rw [Z_to_Y _ _ hl])

theorem array_panel {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (p : IP) (hp : p.grid.top = q) {V : Panel} (hv : ∀ t ∈ V, t.grid.D ≤ M) :
    Y5array M q (count (multiplicity V)) p.grid s =
      ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid := by
  rw [array_eq_Y5,Y5_panel hs hq p hp hv]

end AC.Ratio
