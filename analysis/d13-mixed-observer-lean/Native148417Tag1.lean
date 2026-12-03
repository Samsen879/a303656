import MixedObserver
import JointReceiverCut
import ClippedCRT
import NativeF34Data
import Native148417Tag1Data

namespace Native148417Tag1

open ObservationPowerset JointReceiverCut ReceiverReconstruction
open Native148417Tag1Data
open NativeF34Data (A S B U N g F G L0 L1)

set_option maxHeartbeats 30000000
set_option maxRecDepth 24000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*148417
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def D : Int := Int.lcm stride 728
def points : List Int := ClippedCRT.clip first D uLo uHi

theorem original_scales :
    E = 6561108254852050017432482925908929 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 1 := by
  unfold E Q receiver Receiver.balanced
  decide

theorem physical_membership (u : Int) :
    u ∈ points ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ (728:Int) ∣ u-first := by
  have joins := ClippedCRT.congruences_iff (x := u)
    (by decide : stride ∣ first-uLo) (by decide : (728:Int) ∣ first-first)
  unfold points D
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < (Int.lcm stride 728:Int)),← joins]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex first D uLo = 0 ∧
    first+D*ClippedCRT.highIndex first D uHi = last ∧
    (points.length : Int) = count ∧ D = 25395552 ∧ count = 781187676675110 := by
  unfold points
  rw [ClippedCRT.clip_length]
  decide

theorem signed_cut {u : Int} (h : u ∈ points) :
    eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 1 := by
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
    T u k%728 = traceDigit := by
  have hprod : u*k = Q := by
    have hp : 0 < E := original_scales.2.2.2.2.2.1
    rw [original_scales.2.1,Int.mul_assoc] at hk
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hk
  have hm : u%728 = first%728 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp ((physical_membership u).mp hu).2)
  have hInv : (inverse*u)%728 = 1 := by
    rw [Int.mul_emod inverse u,hm,← Int.mul_emod]
    decide
  have hd : k%728 = quotientDigit := by
    calc
      k%728 = ((inverse*u)*k)%728 := by
        rw [Int.mul_emod (inverse*u) k,hInv,Int.one_mul,Int.emod_emod]
      _ = (inverse*Q)%728 := by rw [Int.mul_assoc,hprod]
      _ = quotientDigit := by decide
  unfold T
  rw [Int.sub_emod,Int.mul_emod g k, hd,Int.mul_emod (13*(F*G)*E) u,hm]
  decide

theorem quotient_projection_control :
    (first*quotientDigit)%728 = Q%728 ∧
    T first quotientDigit%728 = traceDigit ∧
    N%(E*first) = remainder ∧ remainder ≠ 0 := by decide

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
    (hq : (rootMod q:Int) ∣ 728) (hu : u ∈ points) (hk : (E*u)*k = N) :
    project q receiver (T u k) = project q receiver traceDigit := by
  apply project_eq_of_trace
  have h := congrArg (fun z : Int => z%(rootMod q:Int)) (literal_trace hu hk)
  change (T u k%728)%(rootMod q:Int) = traceDigit%(rootMod q:Int) at h
  rwa [Int.emod_emod_of_dvd _ hq] at h

def localInput (q : Nat) : Input := project q receiver traceDigit

private theorem square7 :
    squareLabels (rootMod 7) (localInput 7).radL = squareL7 ∧
    squareLabels (rootMod 7) (localInput 7).radM = squareM7 := by decide

private theorem square14 :
    squareLabels (rootMod 14) (localInput 14).radL = squareL14 ∧
    squareLabels (rootMod 14) (localInput 14).radM = squareM14 := by decide

private theorem square28 :
    squareLabels (rootMod 28) (localInput 28).radL = squareL28 ∧
    squareLabels (rootMod 28) (localInput 28).radM = squareM28 := by decide

theorem complete7 : shortlist 7 (localInput 7) = rows7 := by
  unfold shortlist
  rw [square7.1,square7.2]
  decide

theorem complete14 : shortlist 14 (localInput 14) = rows14 := by
  unfold shortlist
  rw [square14.1,square14.2]
  decide

theorem complete28 : shortlist 28 (localInput 28) = rows28 := by
  unfold shortlist
  rw [square28.1,square28.2]
  decide

def reduce (m : Int) (w : Pair) : Pair := (w.1%m,w.2%m)
def joined (m : Int) (a b : Node) : Bool := decide (reduce m b.1 = a.1)
def same (a b : Node) : Bool := decide (a.1 = b.1)

def coarseLower (p : Pair) : Pair := (0,p.1%7)
def middleUpper (p : Pair) : Pair := (1,p.2%364)
def fineUpper (p : Pair) : Pair := (2,p.2)
def fineLower (p : Pair) : Pair := (3,p.1)
def readRows (xs : List Pair) (obs : Pair → Pair) : List Node :=
  xs.map fun p => (p,obs p)

def grid : List Int := [134,342,498,706]
def referencePairs : List Pair :=
  grid.flatMap fun l => grid.map (Prod.mk l)

def reference (obs : Pair → Pair) : Side Node Pair :=
  ⟨readRows referencePairs obs,Prod.snd,same⟩

def coarse : Layer Node Pair :=
  ⟨[(0,1),(0,6)],reference coarseLower,⟨readRows rows7 coarseLower,Prod.snd,fun _ _ => true⟩⟩

def middle : Layer Node Pair :=
  ⟨[(1,134),(1,342)],reference middleUpper,⟨readRows rows14 middleUpper,Prod.snd,joined 182⟩⟩

def fine : Layer Node Pair :=
  ⟨grid.map (Prod.mk 2),reference fineUpper,⟨readRows rows28 fineUpper,Prod.snd,joined 364⟩⟩

def pre : List (Layer Node Pair) := [coarse,middle,fine]

def tailRows (xs : List Pair) : List Node :=
  xs.flatMap fun p => [(p,fineUpper p),(p,fineLower p)]

def tail : Layer Node Pair :=
  ⟨grid.map (Prod.mk 2) ++ grid.map (Prod.mk 3),
    ⟨tailRows referencePairs,Prod.snd,same⟩,⟨tailRows rows28,Prod.snd,same⟩⟩

def dummy : Node := ((0,0),(0,0))
def start : State Node := (readRows referencePairs (fun _ => (0,0)),[dummy])

theorem finite_refinement_rows :
    rows7.length = 4 ∧ rows14.length = 4 ∧ rows28.length = 16 ∧
    rows14.all (fun p => decide (reduce 182 p ∈ rows7)) = true ∧
    rows28.all (fun p => decide (reduce 364 p ∈ rows14)) = true := by decide

theorem native_mixed_certificate :
    MixedObserver.verify start pre tail prefixRows tailPool = true ∧
      prefixRows.map List.length = [1,2,4,9] ∧ tailPool.length = 41 := by decide

theorem native_mixed_inclusion {word : List Pair} {finish : State Node}
    (hr : drive start (MixedObserver.schedule pre tail word.length) word = some finish)
    (href : ∃ a ∈ start.1, ∃ b,
      Path a ((MixedObserver.schedule pre tail word.length).map Layer.ref) word b) :
    ∃ a ∈ start.2, ∃ b, Path a ((MixedObserver.schedule pre tail word.length).map Layer.target) word b :=
  MixedObserver.language_inclusion native_mixed_certificate.1 hr href

def otherWord : List Pair := [(0,6),(1,342),(2,706)]
def otherEntry : State Node :=
  ([((342,706),(2,706)),((706,706),(2,706))],[((342,706),(2,706)),((706,706),(2,706))])

/-- Closure from one seed cannot license the other live prefix outputs. -/
theorem wrong_seam_control :
    StationaryObserver.check tail (prefixRows[3]!.head!) oneSeedPool = true ∧
    drive start pre otherWord = some otherEntry ∧ oneSeedPool.contains otherEntry = false ∧
    MixedObserver.verify start pre tail prefixRows oneSeedPool = false := by decide

theorem other_entry_continues :
    let w := otherWord ++ [(3,706),(2,706),(3,706),(2,706)]
    let endNode : Node := ((706,706),(2,706))
    drive start (MixedObserver.schedule pre tail w.length) w = some ([endNode],[endNode]) := by
  decide

private theorem joins_reduction {m n : Int} (h : m ∣ n) (w : Pair) (a b : Pair) :
    joined m (reduce m w,a) (reduce n w,b) = true := by
  simp [joined,reduce,Int.emod_emod_of_dvd _ h]

/-- Any literal roots on the physical slice give a path through all three
real precisions, with both signed residues preserved by reduction. -/
theorem original_roots_enter_prefix {u k L M : Int} (hu : u ∈ points) (hk : (E*u)*k = N)
    (h : ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M) :
    Path dummy (pre.map Layer.target) [(0,L%7),(1,M%364),(2,M%728)]
      (reduce 728 (L,M),(2,M%728)) := by
  have hr := original_scales.2.2.2.1
  have ha := exact_roots_mem (q := 7) (by decide) hr h
  have hb := exact_roots_mem (q := 14) (by decide) hr h
  have hc := exact_roots_mem (q := 28) (by decide) hr h
  rw [read_literal_quotient (by decide : (rootMod 7:Int) ∣ 728) hu hk] at ha
  rw [read_literal_quotient (by decide : (rootMod 14:Int) ∣ 728) hu hk] at hb
  rw [read_literal_quotient (by decide : (rootMod 28:Int) ∣ 728) hu hk] at hc
  change reduce 182 (L,M) ∈ shortlist 7 (localInput 7) at ha
  change reduce 364 (L,M) ∈ shortlist 14 (localInput 14) at hb
  change reduce 728 (L,M) ∈ shortlist 28 (localInput 28) at hc
  rw [complete7] at ha
  rw [complete14] at hb
  rw [complete28] at hc
  have hLow : coarseLower (reduce 182 (L,M)) = (0,L%7) := by
    simp [coarseLower,reduce,Int.emod_emod_of_dvd _ (by decide : (7:Int) ∣ 182)]
  have hMid : middleUpper (reduce 364 (L,M)) = (1,M%364) := by
    simp [middleUpper,reduce]
  have hA : (reduce 182 (L,M),(0,L%7)) ∈ coarse.target.rows :=
    List.mem_map.mpr ⟨_,ha,by simp [hLow]⟩
  have hB : (reduce 364 (L,M),(1,M%364)) ∈ middle.target.rows :=
    List.mem_map.mpr ⟨_,hb,by simp [hMid]⟩
  have hC : (reduce 728 (L,M),(2,M%728)) ∈ fine.target.rows :=
    List.mem_map.mpr ⟨_,hc,rfl⟩
  exact .next hA rfl rfl
    (.next hB rfl (joins_reduction (by decide) (L,M) _ _)
      (.next hC rfl (joins_reduction (by decide) (L,M) _ _) .stop))

end Native148417Tag1

#print axioms Native148417Tag1.original_scales
#print axioms Native148417Tag1.physical_membership
#print axioms Native148417Tag1.endpoints
#print axioms Native148417Tag1.signed_cut
#print axioms Native148417Tag1.literal_trace
#print axioms Native148417Tag1.quotient_projection_control
#print axioms Native148417Tag1.read_literal_quotient
#print axioms Native148417Tag1.complete7
#print axioms Native148417Tag1.complete14
#print axioms Native148417Tag1.complete28
#print axioms Native148417Tag1.finite_refinement_rows
#print axioms Native148417Tag1.native_mixed_certificate
#print axioms Native148417Tag1.native_mixed_inclusion
#print axioms Native148417Tag1.wrong_seam_control
#print axioms Native148417Tag1.other_entry_continues
#print axioms Native148417Tag1.original_roots_enter_prefix
