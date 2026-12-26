module

public import A303656lean.Fresh

/-! Cut off the joint order, not the prime. The finite panel is assembled
from actual distinct prime factors of explicit positive integers. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

def inertFactors (L n : ℕ) : Panel :=
  (n.primeFactors.subtype Inert).filter fun p => L < p.val

theorem mem_inertFactors {L n : ℕ} {p : IP} (hn : n ≠ 0) :
    p ∈ inertFactors L n ↔ L < p.val ∧ p.val ∣ n := by
  rw [inertFactors,mem_filter,mem_subtype,Nat.mem_primeFactors]
  exact ⟨fun ⟨⟨_,hd,_⟩,hl⟩ => ⟨hl,hd⟩,fun ⟨hl,hd⟩ => ⟨⟨p.prime,hd,hn⟩,hl⟩⟩

def jointGcd (a b : ℕ) : ℕ := Nat.gcd (9^a-1) (25^b-1)

def dividing (L a b : ℕ) : Panel := inertFactors L (jointGcd a b)

theorem jointGcd_pos {a : ℕ} (ha : 0 < a) (b : ℕ) : 0 < jointGcd a b :=
  Nat.gcd_pos_of_pos_left _ (Nat.sub_pos_of_lt (Nat.one_lt_pow ha.ne' (by decide)))

theorem order_dvd_sub (p : IP) (a n : ℕ) (hn : 0 < n) :
    p.val ∣ n^a-1 ↔ orderOf (n : ZMod p.val) ∣ a := by
  rw [← ZMod.natCast_eq_zero_iff, Nat.cast_sub (Nat.one_le_pow _ _ hn),
    Nat.cast_one, Nat.cast_pow, sub_eq_zero, orderOf_dvd_iff_pow_eq_one]

theorem mem_dividing {p : IP} {L a b : ℕ} (ha : 0 < a) :
    p ∈ dividing L a b ↔ L < p.val ∧ p.h ∣ a ∧ p.g ∣ b := by
  rw [dividing,mem_inertFactors (jointGcd_pos ha b).ne',jointGcd,Nat.dvd_gcd_iff,
    order_dvd_sub p a _ (by decide),order_dvd_sub p b _ (by decide)]
  simp only [Nat.cast_ofNat,IP.h,IP.g]

def nativeCell (L : ℕ) (A : Grid) : Panel :=
  agreeCell (dividing L A.h A.g) A

def nativeCount (L : ℕ) (A : Grid) : ℝ := (nativeCell L A).card

theorem mem_nativeCell {p : IP} {L : ℕ} {A : Grid} :
    p ∈ nativeCell L A ↔ L < p.val ∧ p.grid = A := by
  rw [nativeCell,agreeCell,mem_filter,mem_dividing A.hpos]
  refine ⟨fun h => ⟨h.1.1,h.2⟩,?_⟩
  rintro ⟨hl,rfl⟩
  exact ⟨⟨hl,dvd_refl _,dvd_refl _⟩,rfl⟩

def jointCut (L M : ℕ) : Panel := (cells M).biUnion (nativeCell L)

theorem mem_jointCut {p : IP} {L M : ℕ} :
    p ∈ jointCut L M ↔ L < p.val ∧ p.grid.D ≤ M := by
  rw [jointCut,mem_biUnion]
  constructor
  · rintro ⟨A,hA,hp⟩
    obtain ⟨hl,rfl⟩ := mem_nativeCell.mp hp
    exact ⟨hl,(mem_cells.mp hA).2⟩
  · rintro ⟨hl,hd⟩
    exact ⟨p.grid,mem_cells.mpr ⟨p.valid,hd⟩,mem_nativeCell.mpr ⟨hl,rfl⟩⟩

theorem jointCut_beyond (L M : ℕ) : Beyond L (jointCut L M) :=
  fun _ hp => (mem_jointCut.mp hp).1

theorem jointCut_multiplicity {L M : ℕ} {A : Grid} (ha : A ∈ cells M) :
    multiplicity (jointCut L M) A = nativeCount L A := by
  have e : agreeCell (jointCut L M) A = nativeCell L A := by
    ext p
    rw [agreeCell,mem_filter, mem_jointCut,mem_nativeCell]
    exact ⟨fun h => ⟨h.1.1,h.2⟩,fun ⟨hl,he⟩ => ⟨⟨hl,he.symm ▸ (mem_cells.mp ha).2⟩,he⟩⟩
  rw [multiplicity,e,nativeCount]

theorem jointCut_bill (L M : ℕ) :
    tailBill (jointCut L M) = cellBill (cells M) (nativeCount L) := by
  rw [group_cells (M := M) (fun _ hp => (mem_jointCut.mp hp).2)]
  exact cellBill_congr fun _ ha => jointCut_multiplicity ha

theorem jointCut_covers {L : ℕ} {V : Panel} (h : Beyond L V) :
    ∃ M : ℕ, 1 ≤ M ∧ V ⊆ jointCut L M := by
  refine ⟨max 1 (V.sup fun p => p.grid.D),le_max_left ..,?_⟩
  intro p hp
  exact mem_jointCut.mpr ⟨h p hp, (le_sup (f := fun q : IP => q.grid.D) hp).trans
    (le_max_right ..)⟩

theorem tail_iff_joint (L : ℕ) (b : ℝ) :
    TailBound L b ↔ ∀ M : ℕ, 1 ≤ M → cellBill (cells M) (nativeCount L) ≤ b := by
  rw [strict_iff_weak]
  constructor
  · intro h M _
    rw [← jointCut_bill]
    exact h _ (jointCut_beyond L M)
  · intro h V hv
    obtain ⟨M,hm,hs⟩ := jointCut_covers hv
    exact (tailBill_mono hs).trans ((jointCut_bill L M).trans_le (h M hm))

end AC
