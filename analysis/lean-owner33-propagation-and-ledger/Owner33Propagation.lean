import PrimeFloorCaps
import Owner33Published

namespace Owner33Propagation

open PrimeFloorCaps Owner33Published

theorem pair_arithmetic :
    pairRoot*pairRoot ≤ pairCap ∧ pairCap < (pairRoot+1)*(pairRoot+1) ∧
      pairCap < raised*raised := by decide


theorem signed_pair_smaller {a b : Nat} (hcap : a*b ≤ pairCap) :
    min a b ≤ pairRoot := by
  apply Nat.le_of_not_gt
  intro hm
  have ha := Nat.le_trans (Nat.succ_le_of_lt hm) (Nat.min_le_left a b)
  have hb := Nat.le_trans (Nat.succ_le_of_lt hm) (Nat.min_le_right a b)
  exact (Nat.not_le_of_lt pair_arithmetic.2.1)
    (Nat.le_trans (pair_product_floor ha hb) hcap)

/-- The published signed pair cap is inclusive. Both owner labels use the
same reduced stock, and the factors may be equal. -/
theorem signed_pair_excluded {M a b : Nat}
    (floor : PrimeFloor M raised) (pa : Prime a) (pb : Prime b)
    (ha : a ∣ M) (hb : b ∣ M) (hcap : a*b ≤ pairCap) : False :=
  (Nat.not_le_of_lt pair_arithmetic.2.2)
    (pair_certified_cap Upper.closed floor floor pa pb ha hb hcap)

theorem triple_arithmetic :
    physicalHi / (p3*((raised*common)*common)) = upperS ∧ upperS < cutoff := by decide

/-- The physical cap is closed. The strict inequality belongs to the
definition of the high-s slice. -/
theorem triple_s_cap {s a b c : Nat}
    (ha : common ≤ a) (hb : common ≤ b) (hc : common ≤ c)
    (higher : raised ≤ a ∨ raised ≤ b ∨ raised ≤ c)
    (hcap : p3*s*((a*b)*c) ≤ physicalHi) :
    s ≤ upperS := by
  have hlow := Nat.mul_le_mul_left p3 (triple_one_raised ha hb hc higher)
  have hcap' : Upper.closed.Allows ((p3*((a*b)*c))*s) physicalHi := by
    simpa only [Upper.Allows,Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using hcap
  have h := cofactor_from_lower Upper.closed (by decide) hlow hcap'
  change s ≤ physicalHi/(p3*((raised*common)*common)) at h
  rwa [triple_arithmetic.1] at h

structure Key where
  ownerA : Nat
  ownerB : Nat
  ownerC : Nat
  tagBit : Nat
  s : Nat
  deriving DecidableEq

def unpack (word : Nat) : Key :=
  let x := word/64
  let y := x/64
  let z := y/64
  ⟨y%64,x%64,word%64,z%2,z/2⟩

def pack (k : Key) : Nat :=
  k.ownerC+64*(k.ownerB+64*(k.ownerA+64*(k.tagBit+2*k.s)))

theorem pack_unpack (word : Nat) : pack (unpack word) = word := by
  simp only [pack,unpack,Nat.mod_add_div]

theorem unpack_injective (a b : Nat) (h : unpack a = unpack b) : a = b := by
  simpa only [pack_unpack] using congrArg pack h

def ascending : List Nat → Bool
  | [] => true
  | [_] => true
  | a::b::xs => decide (a < b) && ascending (b::xs)

theorem ascending_pairwise : ∀ xs : List Nat, ascending xs = true → xs.Pairwise (· < ·)
  | [], _ => List.Pairwise.nil
  | [a], _ => List.pairwise_singleton _ a
  | a::b::xs, h => by
    have hh : a < b ∧ ascending (b::xs) = true := by simpa [ascending] using h
    have hp := ascending_pairwise (b::xs) hh.2
    apply List.pairwise_cons.2
    refine ⟨?_,hp⟩
    intro y hy
    rcases List.mem_cons.1 hy with he | he
    · simpa [he] using hh.1
    · exact Nat.lt_trans hh.1 ((List.pairwise_cons.1 hp).1 y he)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem packed_unique : (ledger.map Prod.fst).Nodup := by
  have hp := ascending_pairwise (ledger.map Prod.fst) (by decide)
  exact hp.imp (fun h => Nat.ne_of_lt h)

def codesAt (stage : Nat) : List Nat :=
  (ledger.filter (fun x => x.2 == stage)).map Prod.fst

def has33 (k : Key) : Bool := k.ownerA == 33 || k.ownerB == 33 || k.ownerC == 33

def isNewEligible (k : Key) : Bool := decide (cutoff < k.s) && has33 k

def copies33 (k : Key) : Nat :=
  (if k.ownerA = 33 then 1 else 0)+(if k.ownerB = 33 then 1 else 0)+
    (if k.ownerC = 33 then 1 else 0)

def countNew (copies tagBit : Nat) : Nat :=
  ((codesAt 11).filter
    (fun n => copies33 (unpack n) == copies && (unpack n).tagBit == tagBit)).length

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem packed_counts :
    ledger.length = 485 ∧
    (List.range 13).map (fun i => (codesAt i).length) =
      [54,1,64,14,10,6,2,6,1,1,2,113,211] ∧
    (ledger.filter (fun x => decide (x.2 < 11) && has33 (unpack x.1))).length = 52 ∧
    [countNew 1 0,countNew 1 1,countNew 2 0,countNew 2 1] = [53,38,15,7] := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem packed_markers :
    (codesAt 11).all (fun n => isNewEligible (unpack n)) = true ∧
    (codesAt 12).all (fun n => !has33 (unpack n)) = true := by decide

theorem marked_new_fields (code : Nat) (hm : (code,11) ∈ ledger) :
    cutoff < (unpack code).s ∧
      ((unpack code).ownerA = 33 ∨ (unpack code).ownerB = 33 ∨ (unpack code).ownerC = 33) := by
  have hi : code ∈ codesAt 11 := by
    exact List.mem_map.2 ⟨(code,11),List.mem_filter.2 ⟨hm,rfl⟩,rfl⟩
  have hv := List.all_eq_true.1 packed_markers.1 _ hi
  simpa [isNewEligible,has33,Bool.or_eq_true,or_assoc] using hv

/-- A source witness has to supply this literal factor allocation and
physical upper cut. The prime-floor check does not manufacture these data. -/
structure Allocation (M : Nat) (k : Key) where
  a : Nat
  b : Nat
  c : Nat
  e : Nat
  aFloor : common ≤ a
  bFloor : common ≤ b
  cFloor : common ≤ c
  aStock : k.ownerA = 33 → Prime a ∧ a ∣ M
  bStock : k.ownerB = 33 → Prime b ∧ b ∣ M
  cStock : k.ownerC = 33 → Prime c ∧ c ∣ M
  exactE : e = p3*k.s*((a*b)*c)
  closedPhysicalHi : e ≤ physicalHi

theorem allocated_s_cap {M : Nat} {k : Key}
    (floor : PrimeFloor M raised) (w : Allocation M k)
    (hOwner : k.ownerA = 33 ∨ k.ownerB = 33 ∨ k.ownerC = 33) :
    k.s ≤ upperS := by
  apply triple_s_cap w.aFloor w.bFloor w.cFloor _ (by rw [← w.exactE]; exact w.closedPhysicalHi)
  rcases hOwner with h | h | h
  · exact Or.inl (floor w.a (w.aStock h).1 (w.aStock h).2)
  · exact Or.inr (Or.inl (floor w.b (w.bStock h).1 (w.bStock h).2))
  · exact Or.inr (Or.inr (floor w.c (w.cStock h).1 (w.cStock h).2))

/-- Each decoded new marker is excluded under the same published floor
and the original witness-to-allocation implication. -/
theorem new_marker_excluded {M code : Nat}
    (floor : PrimeFloor M raised) (hm : (code,11) ∈ ledger)
    (w : Allocation M (unpack code)) : False := by
  obtain ⟨hs,ho⟩ := marked_new_fields code hm
  have hu := allocated_s_cap floor w ho
  have h := triple_arithmetic.2
  omega

end Owner33Propagation

#print axioms Owner33Propagation.pair_arithmetic
#print axioms Owner33Propagation.signed_pair_smaller
#print axioms Owner33Propagation.signed_pair_excluded
#print axioms Owner33Propagation.triple_arithmetic
#print axioms Owner33Propagation.triple_s_cap
#print axioms Owner33Propagation.pack_unpack
#print axioms Owner33Propagation.unpack_injective
#print axioms Owner33Propagation.ascending_pairwise
#print axioms Owner33Propagation.packed_unique
#print axioms Owner33Propagation.packed_counts
#print axioms Owner33Propagation.packed_markers
#print axioms Owner33Propagation.marked_new_fields
#print axioms Owner33Propagation.allocated_s_cap
#print axioms Owner33Propagation.new_marker_excluded
