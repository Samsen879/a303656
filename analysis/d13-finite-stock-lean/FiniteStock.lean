import JointReceiverCut
import ClippedCRT

namespace FiniteStock

open JointReceiverCut ReceiverReconstruction

/-- The checked address is u, the physical denominator is e = scale*u,
and factor u is the stock factor asserted by the native allocation. -/
structure Chart where
  receiver : Receiver
  rootsWindow : Bounds
  precision : Nat
  scale : Int
  numerator : Int
  quotient : Int
  traceUnit : Int
  traceSlope : Int
  eLo : Int
  eHi : Int
  tileLo : Int
  tileHi : Int
  residue : Int
  stride : Int
  phaseMod : Int
  phase : Int
  stock : Int
  factor : Int → Int

structure Row where
  u : Int
  inverse : Int
  deriving DecidableEq

def modulus (c : Chart) : Int := rootMod c.precision
def trace (c : Chart) (u k : Int) : Int := c.traceUnit*k-c.traceSlope*u
def physicalLo (c : Chart) : Int := -((-c.eLo)/c.scale)
def physicalHi (c : Chart) : Int := c.eHi/c.scale
def points (c : Chart) : List Int :=
  (ClippedCRT.clip c.residue c.stride (max c.tileLo (physicalLo c))
       (min c.tileHi (physicalHi c))).filter (fun u => decide ((c.scale*u)%c.phaseMod = c.phase))

def Legal (c : Chart) : Prop :=
  0 < c.precision ∧ 0 < c.scale ∧ 0 < c.stride ∧ 0 < c.phaseMod ∧
  1 < c.stock ∧ c.numerator = c.scale*c.quotient ∧ c.receiver.balanced

instance (c : Chart) : Decidable (Legal c) := by
  unfold Legal Receiver.balanced
  infer_instance

def Domain (c : Chart) (u : Int) : Prop :=
  (c.tileLo ≤ u ∧ u ≤ c.tileHi) ∧
    (c.eLo ≤ c.scale*u ∧ c.scale*u ≤ c.eHi) ∧
    c.stride ∣ u-c.residue ∧ (c.scale*u)%c.phaseMod = c.phase

theorem points_iff {c : Chart} {u : Int} (he : 0 < c.scale) (hd : 0 < c.stride) :
    u ∈ points c ↔ Domain c u := by
  have hl : physicalLo c ≤ u ↔ c.eLo ≤ c.scale*u := by
    unfold physicalLo
    rw [show -((-c.eLo)/c.scale) ≤ u ↔ -u ≤ (-c.eLo)/c.scale by omega,
      Int.le_ediv_iff_mul_le he,Int.neg_mul,Int.mul_comm u c.scale]
    omega
  have hh : u ≤ physicalHi c ↔ c.scale*u ≤ c.eHi := by
    unfold physicalHi
    rw [Int.le_ediv_iff_mul_le he,Int.mul_comm u c.scale]
  have hMax : max c.tileLo (physicalLo c) ≤ u ↔ c.tileLo ≤ u ∧ physicalLo c ≤ u := by omega
  have hMin : u ≤ min c.tileHi (physicalHi c) ↔ u ≤ c.tileHi ∧ u ≤ physicalHi c := by omega
  simp only [points,Domain,List.mem_filter,decide_eq_true_eq,
    ClippedCRT.mem_clip_iff hd,hMax,hMin,hl,hh]
  grind

theorem quotient_window {eLo eHi e k N : Int} (hp : 0 < eLo) (hk : 0 ≤ k)
    (hlo : eLo ≤ e) (hhi : e ≤ eHi) (hQ : e*k = N) :
    -((-N)/eHi) ≤ k ∧ k ≤ N/eLo := by
  have hp' : 0 < eHi := by omega
  constructor
  · have hn := Int.mul_le_mul_of_nonneg_right hhi hk
    rw [hQ] at hn
    rw [show -((-N)/eHi) ≤ k ↔ -k ≤ (-N)/eHi by omega,
      Int.le_ediv_iff_mul_le hp',Int.neg_mul,Int.mul_comm k eHi]
    omega
  · have hn := Int.mul_le_mul_of_nonneg_right hlo hk
    rw [hQ] at hn
    simpa [Int.mul_comm k eLo] using (Int.le_ediv_iff_mul_le hp).mpr (by
      simpa [Int.mul_comm] using hn : k*eLo ≤ N)

def projectedK (c : Chart) (r : Row) : Int := (r.inverse*c.quotient)%modulus c

/-- If the supplied inverse fails, retain the row for the stock check.
An inconclusive CRT projection must never exclude a native candidate. -/
def keep (c : Chart) (r : Row) : Bool :=
  if (r.inverse*r.u)%modulus c = 1 then
    !(shortlist c.precision
      (project c.precision c.receiver (trace c r.u (projectedK c r)))).isEmpty
  else true

private theorem same_trace {q : Nat} {r : Receiver} {t t' : Int}
    (h : t%(rootMod q:Int) = t'%(rootMod q:Int)) :
    project q r t = project q r t' := by
  let m : Int := rootMod q
  have hs : (t*t)%m = (t'*t')%m := by
    rw [Int.mul_emod t t,Int.mul_emod t' t',h]
  have hL : TwoRadicand.lower r.sigma t%m = TwoRadicand.lower r.sigma t'%m := by
    unfold TwoRadicand.lower
    rw [Int.sub_emod r.sigma (t*t),Int.sub_emod r.sigma (t'*t'),hs]
  have hM : TwoRadicand.upper r.A r.sigma t%m = TwoRadicand.upper r.A r.sigma t'%m := by
    unfold TwoRadicand.upper
    rw [Int.add_emod (TwoRadicand.lower r.sigma t),
      Int.add_emod (TwoRadicand.lower r.sigma t'),hL]
  unfold project
  rw [TwoRadicand.reducedResidues_exact,TwoRadicand.reducedResidues_exact,h,hL,hM]

theorem roots_retained {c : Chart} {r : Row} {k L M : Int} (hc : Legal c)
    (hQ : (c.scale*r.u)*k = c.numerator)
    (hR : ReceiverRoots c.receiver c.rootsWindow (trace c r.u k) L M) :
    keep c r = true := by
  unfold keep
  split
  · rename_i hInv
    have hScale : 0 < c.scale := hc.2.1
    have hN : c.numerator = c.scale*c.quotient := hc.2.2.2.2.2.1
    have huk : r.u*k = c.quotient := by
      rw [hN,Int.mul_assoc] at hQ
      exact Int.eq_of_mul_eq_mul_left (by omega : c.scale ≠ 0) hQ
    let m := modulus c
    have hk : k%m = projectedK c r := by
      calc
        k%m = ((r.inverse*r.u)*k)%m := by
          rw [Int.mul_emod (r.inverse*r.u) k,hInv,Int.one_mul,Int.emod_emod]
        _ = projectedK c r := by
          unfold projectedK
          rw [Int.mul_assoc,huk]
    have hDigit : projectedK c r%m = projectedK c r := by
      unfold projectedK m
      rw [Int.emod_emod]
    have ht : trace c r.u k%m = trace c r.u (projectedK c r)%m := by
      unfold trace
      rw [Int.sub_emod (c.traceUnit*k),Int.sub_emod (c.traceUnit*projectedK c r),
        Int.mul_emod c.traceUnit k,Int.mul_emod c.traceUnit (projectedK c r),hk,hDigit]
    have hmem := exact_roots_mem hc.1 hc.2.2.2.2.2.2 hR
    rw [same_trace ht] at hmem
    cases h : shortlist c.precision (project c.precision c.receiver (trace c r.u (projectedK c r))) with
    | nil => rw [h] at hmem; exact (List.not_mem_nil hmem).elim
    | cons a xs => rfl
  · rfl

theorem rejected_row_has_no_exact_roots {c : Chart} {r : Row} {k L M : Int}
    (hc : Legal c) (hQ : (c.scale*r.u)*k = c.numerator) (hv : keep c r = false) :
    ¬ ReceiverRoots c.receiver c.rootsWindow (trace c r.u k) L M := by
  intro h
  have hp := roots_retained hc hQ h
  rw [hv] at hp
  contradiction

def factors (c : Chart) (rows : List Row) : List Int :=
  (rows.filter (keep c)).map (fun r => c.factor r.u)

def modProduct (m : Int) : List Int → Int
  | [] => 1%m
  | a::as => (a*modProduct m as)%m

theorem modProduct_exact (m : Int) (xs : List Int) :
    modProduct m xs = (ClippedCRT.productOn id xs)%m := by
  induction xs with
  | nil => rfl
  | cons a as ih =>
    change (a*modProduct m as)%m = (a*ClippedCRT.productOn id as)%m
    rw [ih,Int.mul_emod a (ClippedCRT.productOn id as),
      Int.mul_emod a (ClippedCRT.productOn id as%m),Int.emod_emod]

def checkProduct (stock : Int) (xs : List Int) (receipt : Int) : Bool :=
  decide (modProduct stock xs = receipt ∧ Int.gcd receipt stock = 1)

theorem unit_product_excludes {stock a receipt : Int} {xs : List Int}
    (h : checkProduct stock xs receipt = true) (hm : a ∈ xs) (ha : 1 < a) :
    ¬ a ∣ stock := by
  intro hd
  obtain ⟨he,hg⟩ := decide_eq_true_eq.mp h
  have hProd : a ∣ ClippedCRT.productOn id xs := by
    have hp := ClippedCRT.product_dvd_of_subset (f := id) (xs := [a]) (ys := xs)
      (by simp) (fun x hx => (List.mem_singleton.mp hx).symm ▸ hm)
    simpa [ClippedCRT.productOn] using hp
  have hMod := Int.dvd_trans hd (Int.dvd_emod_sub_self (x := ClippedCRT.productOn id xs))
  have hSum := Int.dvd_add hMod hProd
  rw [Int.sub_add_cancel,← modProduct_exact,he] at hSum
  have hgcd := Int.dvd_coe_gcd hSum hd
  rw [hg] at hgcd
  have hBound := Int.le_of_dvd (by decide : 0 < (1:Int)) hgcd
  omega

/-- The submitted rows must equal the ordered, duplicate-free clipped
address list. The receipt is verified on the survivors only. -/
def verify (c : Chart) (rows : List Row) (receipt : Int) : Bool :=
  decide (Legal c) &&
    (decide (rows.map Row.u = points c) && checkProduct c.stock (factors c rows) receipt)

theorem verified_unique_addresses {c : Chart} {rows : List Row} {receipt : Int}
    (h : verify c rows receipt = true) : (rows.map Row.u).Nodup := by
  simp only [verify,Bool.and_eq_true,decide_eq_true_eq] at h
  rw [h.2.1]
  exact (ClippedCRT.clip_nodup h.1.2.2.1).filter _

theorem retained_factor_excluded {c : Chart} {rows : List Row} {receipt : Int}
    {r : Row} (h : verify c rows receipt = true) (hr : r ∈ rows)
    (hk : keep c r = true) (hf : 1 < c.factor r.u) :
    ¬ c.factor r.u ∣ c.stock := by
  simp only [verify,Bool.and_eq_true,decide_eq_true_eq] at h
  have hm : c.factor r.u ∈ factors c rows :=
    List.mem_map.mpr ⟨r,List.mem_filter.mpr ⟨hr,hk⟩,rfl⟩
  exact unit_product_excludes h.2.2 hm hf

/-- The stock side is conditional on the source allocation assertion
that factor u is a nontrivial divisor of this exact stock. -/
theorem verified_excludes {c : Chart} {rows : List Row} {receipt u k L M : Int}
    (h : verify c rows receipt = true)
    (hDomain : Domain c u)
    (hQ : (c.scale*u)*k = c.numerator)
    (hR : ReceiverRoots c.receiver c.rootsWindow (trace c u k) L M)
    (hFactor : 1 < c.factor u) :
    ¬ c.factor u ∣ c.stock := by
  have checks : Legal c ∧ rows.map Row.u = points c ∧
      checkProduct c.stock (factors c rows) receipt = true := by
    simpa only [verify,Bool.and_eq_true,decide_eq_true_eq] using h
  have hu := (points_iff checks.1.2.1 checks.1.2.2.1).mpr hDomain
  rw [← checks.2.1] at hu
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hu
  exact retained_factor_excluded h hr (roots_retained checks.1 hQ hR) hFactor

end FiniteStock

#print axioms FiniteStock.points_iff
#print axioms FiniteStock.quotient_window
#print axioms FiniteStock.roots_retained
#print axioms FiniteStock.modProduct_exact
#print axioms FiniteStock.unit_product_excludes
#print axioms FiniteStock.verified_unique_addresses
#print axioms FiniteStock.verified_excludes
#print axioms FiniteStock.rejected_row_has_no_exact_roots
#print axioms FiniteStock.retained_factor_excluded
