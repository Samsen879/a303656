import BackwardLedger
import JointReceiverCut
import ClippedCRT
import NativeF34Data
import Native111361Data

namespace Native111361

open BackwardLedger JointReceiverCut ReceiverReconstruction
open Native111361Data
open NativeF34Data (A S B U N g F G L0 L1)

set_option maxHeartbeats 30000000
set_option maxRecDepth 24000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*111361
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def D : Int := Int.lcm stride 1040
def points : List Int := ClippedCRT.clip uLo D uLo uHi

theorem original_scales :
    E = 4922964191221889284861563911897857 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 17 := by
  unfold E Q receiver Receiver.balanced
  decide

theorem physical_membership (u : Int) :
    u ∈ points ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ (1040:Int) ∣ u-uLo := by
  unfold points D
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < (Int.lcm stride 1040:Int)),Int.coe_lcm_dvd_iff]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex uLo D uLo = 0 ∧
    uLo+D*ClippedCRT.highIndex uLo D uHi = last ∧
    (points.length : Int) = count ∧ D = 18139680 ∧ count = 1457585186669712 := by
  unfold points
  rw [ClippedCRT.clip_length]
  decide

theorem signed_cut {u : Int} (h : u ∈ points) :
    eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17 := by
  obtain ⟨⟨hl,hh,hc⟩,_⟩ := (physical_membership u).mp h
  obtain ⟨_,_,_,_,_,hp,_,hlo,hhi,_,hphase⟩ := original_scales
  have hm : u%32 = uLo%32 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp (Int.dvd_trans (by decide : (32:Int) ∣ stride) hc))
  have ht : E*u%32 = E*uLo%32 := by rw [Int.mul_emod E u,Int.mul_emod E uLo,hm]
  exact ⟨Int.le_trans hlo (Int.mul_le_mul_of_nonneg_left hl (Int.le_of_lt hp)),
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hh (Int.le_of_lt hp)) hhi,ht.trans hphase⟩

/-- All addresses in this CRT slice get the same projected trace, conditional
on the literal source quotient. The digit at the first address is modular. -/
theorem literal_trace {u k : Int} (hu : u ∈ points) (hk : (E*u)*k = N) :
    T u k%1040 = traceDigit := by
  have hprod : u*k = Q := by
    have hp : 0 < E := original_scales.2.2.2.2.2.1
    rw [original_scales.2.1,Int.mul_assoc] at hk
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hk
  have hm : u%1040 = uLo%1040 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp ((physical_membership u).mp hu).2)
  have hInv : (inverse*u)%1040 = 1 := by
    rw [Int.mul_emod inverse u,hm,← Int.mul_emod]
    decide
  have hd : k%1040 = quotientDigit := by
    calc
      k%1040 = ((inverse*u)*k)%1040 := by
        rw [Int.mul_emod (inverse*u) k,hInv,Int.one_mul,Int.emod_emod]
      _ = (inverse*Q)%1040 := by rw [Int.mul_assoc,hprod]
      _ = quotientDigit := by decide
  unfold T
  rw [Int.sub_emod,Int.mul_emod g k, hd,Int.mul_emod (13*(F*G)*E) u,hm]
  decide

theorem quotient_projection_control :
    (uLo*quotientDigit)%1040 = Q%1040 ∧
    T uLo quotientDigit%1040 = traceDigit ∧
    N%(E*uLo) = 282495109116080910669795155510236015517155345604253098199 := by decide

private theorem project_eq_of_trace {q : Nat} {t t' : Int}
    (h : t%(rootMod q:Int) = t'%(rootMod q:Int)) :
    project q receiver t = project q receiver t' := by
  let m : Int := rootMod q
  have hSq : (t*t)%m = (t'*t')%m := by rw [Int.mul_emod t t,Int.mul_emod t' t',h]
  have hL : TwoRadicand.lower receiver.sigma t%m =
      TwoRadicand.lower receiver.sigma t'%m := by
    unfold TwoRadicand.lower
    rw [Int.sub_emod receiver.sigma (t*t),Int.sub_emod receiver.sigma (t'*t'),hSq]
  have hM : TwoRadicand.upper receiver.A receiver.sigma t%m =
      TwoRadicand.upper receiver.A receiver.sigma t'%m := by
    unfold TwoRadicand.upper
    rw [Int.add_emod (TwoRadicand.lower receiver.sigma t),
      Int.add_emod (TwoRadicand.lower receiver.sigma t'),hL]
  unfold project
  rw [TwoRadicand.reducedResidues_exact,TwoRadicand.reducedResidues_exact,h,hL,hM]

theorem read_literal_quotient {q : Nat} {u k : Int}
    (hq : (rootMod q:Int) ∣ 1040) (hu : u ∈ points) (hk : (E*u)*k = N) :
    project q receiver (T u k) = project q receiver traceDigit := by
  apply project_eq_of_trace
  have h := congrArg (fun z : Int => z%(rootMod q:Int)) (literal_trace hu hk)
  change (T u k%1040)%(rootMod q:Int) = traceDigit%(rootMod q:Int) at h
  rwa [Int.emod_emod_of_dvd _ hq] at h

def localInput (q : Nat) : Input := project q receiver traceDigit

private theorem square4 :
    squareLabels (rootMod 4) (localInput 4).radL = squareL4 ∧
    squareLabels (rootMod 4) (localInput 4).radM = squareM4 := by decide

private theorem square8 :
    squareLabels (rootMod 8) (localInput 8).radL = squareL8 ∧
    squareLabels (rootMod 8) (localInput 8).radM = squareM8 := by decide

private theorem square40 :
    squareLabels (rootMod 40) (localInput 40).radL = squareL40 ∧
    squareLabels (rootMod 40) (localInput 40).radM = squareM40 := by decide

theorem complete4 : shortlist 4 (localInput 4) = rows4 := by
  unfold shortlist
  rw [square4.1,square4.2]
  decide

theorem complete8 : shortlist 8 (localInput 8) = rows8 := by
  unfold shortlist
  rw [square8.1,square8.2]
  decide

theorem complete40 : shortlist 40 (localInput 40) = rows40 := by
  unfold shortlist
  rw [square40.1,square40.2]
  decide

abbrev Pair := Int × Int

def reduce (m : Int) (w : Pair) : Pair := (w.1%m,w.2%m)
def changedPrecision (m : Int) (a b : Pair) : Bool := decide (reduce m b = a)
def parity (a : Pair) : Int := a.1%2
def finish (a : Pair) : Int := a.1%3

def first : Layer Pair Int := ⟨parity,rows8,changedPrecision 104⟩
def second : Layer Pair Int := ⟨parity,rows40,changedPrecision 208⟩
def layers : List (Layer Pair Int) := [first,second]

private theorem reduce_next {m n : Int} (h : m ∣ n) (w : Pair) :
    changedPrecision m (reduce m w) (reduce n w) = true := by
  simp [changedPrecision,reduce,Int.emod_emod_of_dvd _ h]

theorem exact_roots_enter_graph {u k L M : Int} (hu : u ∈ points) (hQ : (E*u)*k = N)
    (h : ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M) :
    let a := reduce 104 (L,M)
    let b := reduce 208 (L,M)
    let c := reduce 1040 (L,M)
    a ∈ rows4 ∧ Trace finish a layers [parity a,parity b,finish c] := by
  have hr := original_scales.2.2.2.1
  have ha := exact_roots_mem (by decide : 0 < (4:Nat)) hr h
  have hb := exact_roots_mem (by decide : 0 < (8:Nat)) hr h
  have hc := exact_roots_mem (by decide : 0 < (40:Nat)) hr h
  rw [read_literal_quotient (by decide : (rootMod 4:Int) ∣ 1040) hu hQ] at ha
  rw [read_literal_quotient (by decide : (rootMod 8:Int) ∣ 1040) hu hQ] at hb
  rw [read_literal_quotient (by decide : (rootMod 40:Int) ∣ 1040) hu hQ] at hc
  change reduce 104 (L,M) ∈ shortlist 4 (localInput 4) at ha
  change reduce 208 (L,M) ∈ shortlist 8 (localInput 8) at hb
  change reduce 1040 (L,M) ∈ shortlist 40 (localInput 40) at hc
  rw [complete4] at ha
  rw [complete8] at hb
  rw [complete40] at hc
  exact ⟨ha,rfl,_,hb,reduce_next (by decide : (104:Int) ∣ 208) (L,M),
    rfl,_,hc,reduce_next (by decide : (208:Int) ∣ 1040) (L,M),rfl⟩

def left : Pair := (34,34)
def right : Pair := (86,34)
def expected : List (List Int) := [[0,0,0],[0,0,1],[0,0,2]]

private def sublistCheck (xs ys : List (List Int)) : Bool :=
  xs.all (fun w => decide (w ∈ ys))

private theorem sublistCheck_spec {xs ys : List (List Int)} :
    sublistCheck xs ys = true ↔ ∀ w ∈ xs, w ∈ ys := by
  simp [sublistCheck,List.all_eq_true]

theorem same_native_traces (word : List Int) :
    (Trace finish left layers word ↔ word ∈ expected) ∧
    (Trace finish right layers word ↔ word ∈ expected) := by
  rw [← mem_words_iff,← mem_words_iff]
  refine ⟨⟨sublistCheck_spec.mp (by decide) word,sublistCheck_spec.mp (by decide) word⟩,
    ⟨sublistCheck_spec.mp (by decide) word,sublistCheck_spec.mp (by decide) word⟩⟩

theorem all_observed_prefixes_agree (n : Nat) (word : List Int) :
    let obs := if n < 2 then parity else finish
    Trace obs left (layers.take n) word ↔ Trace obs right (layers.take n) word := by
  cases n with
  | zero => rfl
  | succ n =>
    cases n with
    | zero =>
      change Trace parity left [first] word ↔ Trace parity right [first] word
      rw [← mem_words_iff,← mem_words_iff,
        (by decide : words parity left [first] = words parity right [first])]
    | succ n =>
      have hn : ¬ n+1+1 < 2 := by omega
      simpa [layers,hn] using (same_native_traces word).1.trans (same_native_traces word).2.symm

def childBlocks (a : Pair) : List (List Int) :=
  ((first.rows.filter (first.edge a)).map fun c =>
    ([0,1,2] : List Int).filter fun k =>
      second.rows.any fun d => second.edge c d && decide (finish d = k)).eraseDups

theorem real_distinct_child_blocks :
    left ∈ rows4 ∧ right ∈ rows4 ∧
    childBlocks left = [[1,2],[0]] ∧ childBlocks right = [[0,1],[2]] ∧
    refined finish layers left ≠ refined finish layers right := by decide

private def blockCount (rows : List Pair) (suffix : List (Layer Pair Int)) : Nat :=
  ((rows.map (refined finish suffix)).eraseDupsBy (fun a b => decide (a = b))).length

theorem native_block_counts :
    (rows4.length,rows8.length,rows40.length) = (4,16,64) ∧
    (blockCount rows4 layers,blockCount rows8 [second],blockCount rows40 []) = (2,4,3) := by
  decide

theorem every_sufficient_ledger_separates {κ : Type}
    {tag : List (Layer Pair Int) → Pair → κ}
    (h : Sufficient finish tag rows4 layers) : tag layers left ≠ tag layers right :=
  fun he => real_distinct_child_blocks.2.2.2.2
    (refined_coarsest h _ real_distinct_child_blocks.1 _ real_distinct_child_blocks.2.1 he)

end Native111361

#print axioms Native111361.original_scales
#print axioms Native111361.physical_membership
#print axioms Native111361.endpoints
#print axioms Native111361.signed_cut
#print axioms Native111361.literal_trace
#print axioms Native111361.quotient_projection_control
#print axioms Native111361.read_literal_quotient
#print axioms Native111361.complete4
#print axioms Native111361.complete8
#print axioms Native111361.complete40
#print axioms Native111361.exact_roots_enter_graph
#print axioms Native111361.same_native_traces
#print axioms Native111361.real_distinct_child_blocks
#print axioms Native111361.every_sufficient_ledger_separates
#print axioms Native111361.all_observed_prefixes_agree
#print axioms Native111361.native_block_counts
