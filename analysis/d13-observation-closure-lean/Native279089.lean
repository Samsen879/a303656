import ObservationClosure
import JointReceiverCut
import ClippedCRT
import NativeF34Data
import Native279089Data

namespace Native279089

open ObservationClosure ObservationPowerset JointReceiverCut ReceiverReconstruction
open Native279089Data
open NativeF34Data (A S B U N g F G L0 L1)

set_option maxHeartbeats 30000000
set_option maxRecDepth 24000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*279089
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def D : Int := Int.lcm stride 520
def points : List Int := ClippedCRT.clip first D uLo uHi

theorem original_scales :
    E = 12337758759026282617996686547423793 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 17 := by
  unfold E Q receiver Receiver.balanced
  decide

theorem physical_membership (u : Int) :
    u ∈ points ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ (520:Int) ∣ u-anchor := by
  have joins := ClippedCRT.congruences_iff (x := u)
    (by decide : stride ∣ first-uLo) (by decide : (520:Int) ∣ first-anchor)
  unfold points D
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < (Int.lcm stride 520:Int)),← joins]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex first D uLo = 0 ∧
    first+D*ClippedCRT.highIndex first D uHi = last ∧
    (points.length : Int) = count ∧ D = 18139680 ∧ count = 581599933973484 := by
  unfold points
  rw [ClippedCRT.clip_length]
  decide

theorem anchor_in_slice : anchor ∈ points :=
  (physical_membership anchor).mpr (by decide)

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
    T u k%520 = traceDigit := by
  have hprod : u*k = Q := by
    have hp : 0 < E := original_scales.2.2.2.2.2.1
    rw [original_scales.2.1,Int.mul_assoc] at hk
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hk
  have hm : u%520 = anchor%520 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp ((physical_membership u).mp hu).2)
  have hInv : (inverse*u)%520 = 1 := by
    rw [Int.mul_emod inverse u,hm,← Int.mul_emod]
    decide
  have hd : k%520 = quotientDigit := by
    calc
      k%520 = ((inverse*u)*k)%520 := by
        rw [Int.mul_emod (inverse*u) k,hInv,Int.one_mul,Int.emod_emod]
      _ = (inverse*Q)%520 := by rw [Int.mul_assoc,hprod]
      _ = quotientDigit := by decide
  unfold T
  rw [Int.sub_emod,Int.mul_emod g k, hd,Int.mul_emod (13*(F*G)*E) u,hm]
  decide

theorem quotient_projection_control :
    (anchor*quotientDigit)%520 = Q%520 ∧
    T anchor quotientDigit%520 = traceDigit ∧
    N%(E*anchor) = remainder ∧ remainder ≠ 0 := by decide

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
    (hq : (rootMod q:Int) ∣ 520) (hu : u ∈ points) (hk : (E*u)*k = N) :
    project q receiver (T u k) = project q receiver traceDigit := by
  apply project_eq_of_trace
  have h := congrArg (fun z : Int => z%(rootMod q:Int)) (literal_trace hu hk)
  change (T u k%520)%(rootMod q:Int) = traceDigit%(rootMod q:Int) at h
  rwa [Int.emod_emod_of_dvd _ hq] at h

def localInput (q : Nat) : Input := project q receiver traceDigit

private theorem square5 :
    squareLabels (rootMod 5) (localInput 5).radL = squareL5 ∧
    squareLabels (rootMod 5) (localInput 5).radM = squareM5 := by decide

private theorem square20 :
    squareLabels (rootMod 20) (localInput 20).radL = squareL20 ∧
    squareLabels (rootMod 20) (localInput 20).radM = squareM20 := by decide

theorem complete5 : shortlist 5 (localInput 5) = rows5 := by
  unfold shortlist
  rw [square5.1,square5.2]
  decide

theorem complete20 : shortlist 20 (localInput 20) = rows20 := by
  unfold shortlist
  rw [square20.1,square20.2]
  decide

abbrev Pair := Int × Int

def reduce (m : Int) (w : Pair) : Pair := (w.1%m,w.2%m)
def joined (a b : Pair) : Bool := decide (reduce 130 b = a)
def lowerDigit (w : Pair) : Int := w.1%5
def upperDigit (w : Pair) : Int := w.2%5
def inverseDigit (w : Pair) : Int := ((w.2-w.1)/26)%5
def sideA : Side Pair Int := ⟨rows5,lowerDigit,fun _ _ => true⟩
def sideB : Side Pair Int := ⟨rows20,upperDigit,joined⟩

def free (letters : List Int) : Side Pair Int :=
  ⟨letters.map fun a => (a,0),Prod.fst,fun _ _ => true⟩

def plan : List (Layer Pair Int) :=
  [⟨[2,3],free [2,3],sideA⟩,⟨[2,3],free [2,3],sideB⟩]

def dummy : Pair := (0,0)
def start : State Pair := ([dummy],[dummy])

theorem native_certificate :
    verify start plan 2 certificate = true ∧
      (certificate.map List.length) = [1,2,4] := by decide

theorem no_missing_two : NoMissing start plan 2 :=
  verify_sound native_certificate.1

theorem omission_and_extra_controls :
    let early := certificate.take 2
    let final := certificate[2]!
    let omitted := early ++ [final.dropLast]
    let extra := early ++ [final ++ [start]]
    let row := final.getLast!
    drive start plan [3,3] = some row ∧ row ∉ final.dropLast ∧ bad row = false ∧
      verify start plan 2 omitted = false ∧ verify start plan 2 extra = false ∧
      verify start plan 2 early = false := by decide

def alteredPlan : List (Layer Pair Int) :=
  [⟨[2,3],free [2,3],sideA⟩,
    ⟨[0,1,4],free [0,1,4],⟨rows20,inverseDigit,joined⟩⟩]

theorem altered_reader_control :
    (rows20.map inverseDigit).contains 4 = true ∧ Missing start alteredPlan [2,4] := by
  exact ⟨by decide,([(4,0)],[]),by decide,by decide⟩

theorem altered_cannot_pass : ¬ ∃ c, verify start alteredPlan 2 c = true := by
  rintro ⟨c,h⟩
  exact verify_sound h [2,4] (by decide) altered_reader_control.2

private theorem endpoint_path {b : Pair} (hb : b ∈ follow [dummy] [sideA,sideB] [2,2]) :
    Path dummy [sideA,sideB] [2,2] b := by
  obtain ⟨a,ha,hp⟩ := follow_iff.mp hb
  have : a = dummy := by simpa using ha
  exact this ▸ hp

theorem one_word_two_paths :
    (142,142) ≠ ((402,402) : Pair) ∧
      Path dummy [sideA,sideB] [2,2] (142,142) ∧
      Path dummy [sideA,sideB] [2,2] (402,402) :=
  ⟨by decide,endpoint_path (by decide),endpoint_path (by decide)⟩

/-- Ideal roots for the exact original quotient enter the observer at their
literal residue observations. This gives a necessary local model. -/
theorem original_roots_project {u k L M : Int} (hu : u ∈ points) (hQ : (E*u)*k = N)
    (h : ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M) :
    Path dummy [sideA,sideB] [L%5,M%5] (reduce 520 (L,M)) := by
  have hr := original_scales.2.2.2.1
  have ha := exact_roots_mem (by decide : 0 < (5:Nat)) hr h
  have hb := exact_roots_mem (by decide : 0 < (20:Nat)) hr h
  rw [read_literal_quotient (by decide : (rootMod 5:Int) ∣ 520) hu hQ] at ha
  rw [read_literal_quotient (by decide : (rootMod 20:Int) ∣ 520) hu hQ] at hb
  change reduce 130 (L,M) ∈ shortlist 5 (localInput 5) at ha
  change reduce 520 (L,M) ∈ shortlist 20 (localInput 20) at hb
  rw [complete5] at ha
  rw [complete20] at hb
  have hlo : lowerDigit (reduce 130 (L,M)) = L%5 :=
    Int.emod_emod_of_dvd L (by decide)
  have hhi : upperDigit (reduce 520 (L,M)) = M%5 :=
    Int.emod_emod_of_dvd M (by decide)
  have hj : joined (reduce 130 (L,M)) (reduce 520 (L,M)) = true := by
    simp [joined,reduce,Int.emod_emod_of_dvd _ (by decide : (130:Int) ∣ 520)]
  exact .next ha hlo rfl (.next hb hhi hj .stop)

end Native279089

#print axioms Native279089.original_scales
#print axioms Native279089.physical_membership
#print axioms Native279089.endpoints
#print axioms Native279089.signed_cut
#print axioms Native279089.literal_trace
#print axioms Native279089.quotient_projection_control
#print axioms Native279089.read_literal_quotient
#print axioms Native279089.complete5
#print axioms Native279089.complete20
#print axioms Native279089.native_certificate
#print axioms Native279089.no_missing_two
#print axioms Native279089.omission_and_extra_controls
#print axioms Native279089.altered_reader_control
#print axioms Native279089.altered_cannot_pass
#print axioms Native279089.one_word_two_paths
#print axioms Native279089.original_roots_project
#print axioms Native279089.anchor_in_slice
