import Std

namespace StockHit

abbrev Allocation := List Nat

/-- The source supplies a nontrivial common divisor for every allocated block.
A witness may be prime, but the exclusion only uses its size and divisibilities. -/
def Realizes (stock : Nat → Nat) (u : Nat) (allocation : Allocation) : Prop :=
  allocation ≠ [] ∧ ∀ b ∈ allocation, ∃ p : Nat, 1 < p ∧ p ∣ u ∧ p ∣ stock b

def hits (selected : List Nat) (allocation : Allocation) : Bool :=
  allocation.any (fun b => selected.contains b)

def coverCheck (selected : List Nat) (allowed : List Allocation) : Bool :=
  allowed.all (hits selected)

theorem hits_spec {selected : List Nat} {allocation : Allocation} :
    hits selected allocation = true ↔ ∃ b ∈ allocation, b ∈ selected := by
  simp only [hits, List.any_eq_true, List.contains_iff_mem]

theorem coverCheck_spec {selected : List Nat} {allowed : List Allocation} :
    coverCheck selected allowed = true ↔ ∀ a ∈ allowed, ∃ b ∈ a, b ∈ selected := by
  simp only [coverCheck, List.all_eq_true, hits_spec]

def product (factors : List Nat) : Nat := factors.foldr (· * ·) 1

def modulus (stock : Nat → Nat) (selected : List Nat) : Nat :=
  product (selected.map stock)

theorem dvd_prod_of_mem {a : Nat} {factors : List Nat} (ha : a ∈ factors) :
    a ∣ (product factors) := by
  induction factors with
  | nil => simp at ha
  | cons b tail ih =>
    simp only [List.mem_cons] at ha
    rcases ha with rfl | ha
    · exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_mul_left_of_dvd (ih ha) _

/-- A single shared block suffices. The proof uses membership and no allocation multiplicity. -/
theorem nonunit_of_hit {stock : Nat → Nat} {u : Nat} {allocation : Allocation}
    {selected factors : List Nat} (hw : Realizes stock u allocation)
    (hit : hits selected allocation = true) (hu : u ∈ factors) :
    Nat.gcd (product factors) (modulus stock selected) ≠ 1 := by
  obtain ⟨b, hb, hs⟩ := hits_spec.mp hit
  obtain ⟨p, hp, hpu, hps⟩ := hw.2 b hb
  have hProd : p ∣ (product factors) := Nat.dvd_trans hpu (dvd_prod_of_mem hu)
  have hMod : p ∣ modulus stock selected :=
    Nat.dvd_trans hps (dvd_prod_of_mem (List.mem_map.mpr ⟨b, hs, rfl⟩))
  intro h
  have hpOne : p ∣ 1 := h ▸ Nat.dvd_gcd hProd hMod
  have := Nat.dvd_one.mp hpOne
  omega

structure Band where
  id : Nat
  allowed : List Allocation
  deriving DecidableEq

def groupCoverCheck (selected : List Nat) (bands : List Band) : Bool :=
  bands.all (fun band => coverCheck selected band.allowed)

/-- This checks the numerical residue and the label cover. The residue's provenance
is supplied separately by equality to the true batch product modulo the stock. -/
def check (stock : Nat → Nat) (selected : List Nat) (bands : List Band) (residue : Nat) : Bool :=
  groupCoverCheck selected bands && decide (Nat.gcd residue (modulus stock selected) = 1)

theorem gcd_reduced (n M : Nat) : Nat.gcd (n % M) M = Nat.gcd n M :=
  (Nat.gcd_rec M n).symm.trans (Nat.gcd_comm M n)

/-- The same batch can certify multiple bands with a common selected stock.
An admitted candidate must be included in the authenticated batch and have
a realized allocation in its own band's allowed list. -/
theorem exclude_admitted {stock : Nat → Nat} {selected factors : List Nat} {bands : List Band}
    {residue : Nat} (hCheck : check stock selected bands residue = true)
    (hReceipt : residue = (product factors) % modulus stock selected) :
    ∀ band ∈ bands, ∀ u ∈ factors, ∀ a ∈ band.allowed, ¬ Realizes stock u a := by
  have hc := Bool.and_eq_true_iff.mp hCheck
  have hUnit := of_decide_eq_true hc.2
  rw [hReceipt, gcd_reduced] at hUnit
  intro band hb u hu a ha hw
  have hCover : coverCheck selected band.allowed = true := List.all_eq_true.mp hc.1 band hb
  have hHit : hits selected a = true := List.all_eq_true.mp hCover a ha
  exact nonunit_of_hit hw hHit hu hUnit

/-- The external routing implication is the only link from source admission to this batch. -/
theorem exclude_if_routed {stock : Nat → Nat} {selected factors : List Nat} {bands : List Band}
    {residue : Nat} {admitted : Nat → Prop} (hCheck : check stock selected bands residue = true)
    (hReceipt : residue = product factors % modulus stock selected)
    (hRoute : ∀ u, admitted u → ∃ band ∈ bands, u ∈ factors ∧
      ∃ a ∈ band.allowed, Realizes stock u a) :
    ∀ u, ¬ admitted u := by
  intro u hu
  obtain ⟨band, hb, hf, a, ha, hw⟩ := hRoute u hu
  exact exclude_admitted hCheck hReceipt band hb u hf a ha hw

end StockHit
