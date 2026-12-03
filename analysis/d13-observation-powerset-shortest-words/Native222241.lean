import ObservationPowerset
import JointReceiverCut
import ClippedCRT
import NativeF34Data
import Native222241Data

namespace Native222241

open ObservationPowerset JointReceiverCut ReceiverReconstruction
open Native222241Data
open NativeF34Data (A S B U N g F G L0 L1)

set_option maxHeartbeats 30000000
set_option maxRecDepth 24000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*222241
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def D : Int := Int.lcm stride 728
def points : List Int := ClippedCRT.clip uLo D uLo uHi

theorem original_scales :
    E = 9824664692498665570145013293200417 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 1 := by
  unfold E Q receiver Receiver.balanced
  decide

theorem physical_membership (u : Int) :
    u ∈ points ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ (728:Int) ∣ u-uLo := by
  unfold points D
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < (Int.lcm stride 728:Int)),Int.coe_lcm_dvd_iff]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex uLo D uLo = 0 ∧
    uLo+D*ClippedCRT.highIndex uLo D uHi = last ∧
    (points.length : Int) = count ∧ D = 25395552 ∧ count = 521692808298603 := by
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
  have hm : u%728 = uLo%728 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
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
    (uLo*quotientDigit)%728 = Q%728 ∧
    T uLo quotientDigit%728 = traceDigit ∧
    N%(E*uLo) = remainder ∧ remainder ≠ 0 := by decide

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

abbrev Pair := Int × Int

def reduce (m : Int) (w : Pair) : Pair := (w.1%m,w.2%m)
def joined (m : Int) (a b : Pair) : Bool := decide (reduce m b = a)
def lowerDigit (w : Pair) : Int := w.1%7
def upperDigit (w : Pair) : Int := w.2%7
def inverseDigit (w : Pair) : Int := ((w.2-w.1)/26)%7

def sideA : Side Pair Int := ⟨rows7,lowerDigit,fun _ _ => true⟩
def sideB : Side Pair Int := ⟨rows14,upperDigit,joined 182⟩
def sideC : Side Pair Int := ⟨rows28,inverseDigit,joined 364⟩

/-- The reference allows independent choices from the individual marginals. -/
def free (letters : List Int) : Side Pair Int :=
  ⟨letters.map fun a => (a,0),Prod.fst,fun _ _ => true⟩

def plan : List (Layer Pair Int) :=
  [⟨[1,6],free [1,6],sideA⟩,⟨[1,6],free [1,6],sideB⟩,
   ⟨[0,1,6],free [0,1,6],sideC⟩]

def dummy : Pair := (0,0)
def start : State Pair := ([dummy],[dummy])
def forbidden : List Int := [1,1,1]

theorem marginal_alphabets :
    (rows7.map lowerDigit).eraseDups = [1,6] ∧
    (rows14.map upperDigit).eraseDups = [1,6] ∧
    ([0,1,6] : List Int).all (fun a => (rows28.map inverseDigit).contains a) = true ∧
    (rows28.map inverseDigit).all (fun a => ([0,1,6] : List Int).contains a) = true := by
  decide

theorem shorter_controls :
    ([[1],[6],[1,1],[1,6],[6,1],[6,6]] : List (List Int)).all (fun w =>
      (drive start (plan.take w.length) w).any (fun s => !s.2.isEmpty)) = true := by decide

theorem bounded_frontier_counts :
    ([0,1,2,3] : List Nat).map (fun n => (frontier [start] (plan.take n)).length) =
      [1,2,4,7] := by decide

theorem word_only_controls :
    seek start plan = some [6,1,0] ∧
    check start plan forbidden = true ∧
    check start plan [1,1,0] = false ∧
    check start plan [2] = false := by decide

theorem native_shortest_missing :
    Missing start plan forbidden ∧
      ∀ w, w.length < forbidden.length → ¬ Missing start plan w :=
  check_iff.mp word_only_controls.2.1

private theorem endpoint_path {b : Pair} (hb : b ∈ follow [dummy] [sideA,sideB,sideC] [1,1,0]) :
    Path dummy [sideA,sideB,sideC] [1,1,0] b := by
  obtain ⟨a,ha,hp⟩ := follow_iff.mp hb
  have : a = dummy := by simpa using ha
  exact this ▸ hp

/-- A word and its accepting subset do not specify a unique concrete path. -/
theorem two_concrete_paths :
    (50,50) ≠ ((414,414) : Pair) ∧
    Path dummy [sideA,sideB,sideC] [1,1,0] (50,50) ∧
    Path dummy [sideA,sideB,sideC] [1,1,0] (414,414) :=
  ⟨by decide,endpoint_path (by decide),endpoint_path (by decide)⟩

private theorem reducing_edge {m n : Int} (h : m ∣ n) (w : Pair) :
    joined m (reduce m w) (reduce n w) = true := by
  simp [joined,reduce,Int.emod_emod_of_dvd _ h]

private theorem quotient_observation {L M : Int} (h : (26:Int) ∣ M-L) :
    inverseDigit (reduce 728 (L,M)) = ((M-L)/26)%7 := by
  obtain ⟨a,ha⟩ := h
  have hL := Int.emod_add_mul_ediv L 728
  have hM := Int.emod_add_mul_ediv M 728
  have hu : M%728-L%728 = 26*(a+28*(L/728-M/728)) := by omega
  unfold inverseDigit reduce
  dsimp only
  rw [Int.ediv_eq_of_eq_mul_right (by decide) hu,Int.ediv_eq_of_eq_mul_right (by decide) ha]
  omega

def originalWord (L M : Int) : List Int := [L%7,M%7,((M-L)/26)%7]

theorem original_roots_project {u k L M : Int} (hu : u ∈ points) (hQ : (E*u)*k = N)
    (h : ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M) :
    Path dummy [sideA,sideB,sideC] (originalWord L M) (reduce 728 (L,M)) := by
  have hr := original_scales.2.2.2.1
  have ha := exact_roots_mem (by decide : 0 < (7:Nat)) hr h
  have hb := exact_roots_mem (by decide : 0 < (14:Nat)) hr h
  have hc := exact_roots_mem (by decide : 0 < (28:Nat)) hr h
  rw [read_literal_quotient (by decide : (rootMod 7:Int) ∣ 728) hu hQ] at ha
  rw [read_literal_quotient (by decide : (rootMod 14:Int) ∣ 728) hu hQ] at hb
  rw [read_literal_quotient (by decide : (rootMod 28:Int) ∣ 728) hu hQ] at hc
  change reduce 182 (L,M) ∈ shortlist 7 (localInput 7) at ha
  change reduce 364 (L,M) ∈ shortlist 14 (localInput 14) at hb
  change reduce 728 (L,M) ∈ shortlist 28 (localInput 28) at hc
  rw [complete7] at ha
  rw [complete14] at hb
  rw [complete28] at hc
  have hLow : lowerDigit (reduce 182 (L,M)) = L%7 :=
    Int.emod_emod_of_dvd L (by decide)
  have hUp : upperDigit (reduce 364 (L,M)) = M%7 :=
    Int.emod_emod_of_dvd M (by decide)
  exact .next ha hLow rfl (.next hb hUp (reducing_edge (by decide) (L,M))
    (.next hc (quotient_observation h.aIntegral) (reducing_edge (by decide) (L,M)) .stop))

/-- Excludes this observation on the literal source slice. Other observations
and stock membership are separate, and the first address has nonzero remainder. -/
theorem original_forbidden_word {u k L M : Int} (hu : u ∈ points) (hQ : (E*u)*k = N)
    (hw : originalWord L M = forbidden) :
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M := by
  intro h
  have hp := original_roots_project hu hQ h
  rw [hw] at hp
  obtain ⟨s,hDrive,hBad⟩ := native_shortest_missing.1
  have h' := ((bad_is_concrete hDrive).mp hBad).2
  exact h' ⟨dummy,List.mem_cons_self,reduce 728 (L,M),hp⟩

end Native222241

#print axioms Native222241.original_scales
#print axioms Native222241.physical_membership
#print axioms Native222241.endpoints
#print axioms Native222241.signed_cut
#print axioms Native222241.literal_trace
#print axioms Native222241.quotient_projection_control
#print axioms Native222241.read_literal_quotient
#print axioms Native222241.complete7
#print axioms Native222241.complete14
#print axioms Native222241.complete28
#print axioms Native222241.marginal_alphabets
#print axioms Native222241.bounded_frontier_counts
#print axioms Native222241.word_only_controls
#print axioms Native222241.native_shortest_missing
#print axioms Native222241.two_concrete_paths
#print axioms Native222241.original_roots_project
#print axioms Native222241.original_forbidden_word
#print axioms Native222241.shorter_controls
