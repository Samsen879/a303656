import StationaryObserver
import JointReceiverCut
import ClippedCRT
import NativeF34Data
import Native55969Data

namespace Native55969

open ObservationPowerset JointReceiverCut ReceiverReconstruction
open Native55969Data
open NativeF34Data (A S B U N g F G L0 L1)

set_option maxHeartbeats 30000000
set_option maxRecDepth 24000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*55969
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def D : Int := Int.lcm stride 1430
def points : List Int := ClippedCRT.clip uLo D uLo uHi

theorem original_scales :
    E = 2474235888852452127624723831368353 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 1 := by
  unfold E Q receiver Receiver.balanced
  decide

theorem physical_membership (u : Int) :
    u ∈ points ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ (1430:Int) ∣ u-uLo := by
  unfold points D
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < (Int.lcm stride 1430:Int)),Int.coe_lcm_dvd_iff]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex uLo D uLo = 0 ∧
    uLo+D*ClippedCRT.highIndex uLo D uHi = last ∧
    (points.length : Int) = count ∧ D = 199536480 ∧ count = 263649429266406 := by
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
    T u k%1430 = traceDigit := by
  have hprod : u*k = Q := by
    have hp : 0 < E := original_scales.2.2.2.2.2.1
    rw [original_scales.2.1,Int.mul_assoc] at hk
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hk
  have hm : u%1430 = uLo%1430 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp ((physical_membership u).mp hu).2)
  have hInv : (inverse*u)%1430 = 1 := by
    rw [Int.mul_emod inverse u,hm,← Int.mul_emod]
    decide
  have hd : k%1430 = quotientDigit := by
    calc
      k%1430 = ((inverse*u)*k)%1430 := by
        rw [Int.mul_emod (inverse*u) k,hInv,Int.one_mul,Int.emod_emod]
      _ = (inverse*Q)%1430 := by rw [Int.mul_assoc,hprod]
      _ = quotientDigit := by decide
  unfold T
  rw [Int.sub_emod,Int.mul_emod g k, hd,Int.mul_emod (13*(F*G)*E) u,hm]
  decide

theorem quotient_projection_control :
    (uLo*quotientDigit)%1430 = Q%1430 ∧
    T uLo quotientDigit%1430 = traceDigit ∧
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
    (hq : (rootMod q:Int) ∣ 1430) (hu : u ∈ points) (hk : (E*u)*k = N) :
    project q receiver (T u k) = project q receiver traceDigit := by
  apply project_eq_of_trace
  have h := congrArg (fun z : Int => z%(rootMod q:Int)) (literal_trace hu hk)
  change (T u k%1430)%(rootMod q:Int) = traceDigit%(rootMod q:Int) at h
  rwa [Int.emod_emod_of_dvd _ hq] at h

def localInput (q : Nat) : Input := project q receiver traceDigit

private theorem square5 :
    squareLabels (rootMod 5) (localInput 5).radL = squareL5 ∧
    squareLabels (rootMod 5) (localInput 5).radM = squareM5 := by decide

theorem complete5 : shortlist 5 (localInput 5) = rows5 := by
  unfold shortlist
  rw [square5.1,square5.2]
  decide

theorem original_roots_enter_coarse {u k L M : Int} (hu : u ∈ points) (hk : (E*u)*k = N)
    (h : ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M) :
    (L%130,M%130) ∈ rows5 := by
  have hm := exact_roots_mem (q := 5) (by decide) original_scales.2.2.2.1 h
  rw [read_literal_quotient (by decide : (rootMod 5:Int) ∣ 1430) hu hk] at hm
  change (L%130,M%130) ∈ shortlist 5 (localInput 5) at hm
  simpa only [complete5] using hm

private theorem nonsquare2 (z : Int) : z*z%11 ≠ 2 := by
  let r := z%11
  have h0 : 0 ≤ r := Int.emod_nonneg _ (by decide)
  have h1 : r < 11 := Int.emod_lt_of_pos _ (by decide)
  have test : ∀ a : Fin 11, (a.val*a.val)%11 ≠ 2 := by decide
  intro h
  have h2 : (r*r)%11 = 2 := (Int.mul_emod z z 11).symm.trans h
  have h3 : (↑((r.toNat*r.toNat)%11) : Int) = (r*r)%11 := by
    rw [← Int.ofNat_mod_ofNat, Int.natCast_mul, Int.toNat_of_nonneg h0]
    rfl
  exact test ⟨r.toNat,by omega⟩ (by
    change (r.toNat*r.toNat)%11 = 2
    omega)

theorem fine_empty : shortlist 55 (localInput 55) = [] := by
  apply List.eq_nil_iff_forall_not_mem.mpr
  rintro ⟨l,m⟩ h
  have hs := (mem_squareLabels.mp (mem_shortlist.mp h).1).2.2
  have hn := congrArg (fun x : Int => x%11) hs
  change (l*l%(rootMod 55:Int))%11 = ((localInput 55).radL%(rootMod 55:Int))%11 at hn
  rw [Int.emod_emod_of_dvd _ (by decide : (11:Int) ∣ (rootMod 55:Int)),
      Int.emod_emod_of_dvd _ (by decide : (11:Int) ∣ (rootMod 55:Int))] at hn
  exact nonsquare2 l (hn.trans (by decide))

theorem fine_rules_out_original_roots {u k L M : Int} (hu : u ∈ points) (hk : (E*u)*k = N) :
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M := by
  intro h
  have hmem := exact_roots_mem (q := 55) (by decide) original_scales.2.2.2.1 h
  rw [read_literal_quotient (by decide : (rootMod 55:Int) ∣ 1430) hu hk] at hmem
  change _ ∈ shortlist 55 (localInput 55) at hmem
  rw [fine_empty] at hmem
  exact List.not_mem_nil hmem

inductive Probe where
  | lower (a : Int)
  | upper (a : Int)
  deriving DecidableEq, Repr

abbrev Pair := Int × Int
abbrev Node := Pair × Probe

open StationaryObserver ObservationPowerset

def alphabet : List Probe := [.lower 2,.lower 3,.upper 2,.upper 3]
def referencePairs : List Pair := [(2,2),(2,3),(3,2),(3,3)]

def rows (pairs : List Pair) : List Node :=
  pairs.flatMap (fun p => [(p,.lower (p.1%5)),(p,.upper (p.2%5))])

def stationarySide (pairs : List Pair) : Side Node Probe :=
  ⟨rows pairs,Prod.snd,fun a b => decide (a.1 = b.1)⟩

def initials (pairs : List Pair) : List Node :=
  pairs.map (fun p => (p,.lower (p.1%5)))

def start : State Node := (initials referencePairs,initials rows5)
def model : Layer Node Probe := ⟨alphabet,stationarySide referencePairs,stationarySide rows5⟩
def pool : Pool Node := discover model start 2

theorem fixed_observer_certificate :
    pool.length = 14 ∧ StationaryObserver.check model start pool = true ∧
      StationaryObserver.check model start (discover model start 1) = false := by decide

theorem native_fixed_precision_inclusion {word : List Probe} {endState : State Node}
    (hr : run model start word = some endState)
    (ha : ∃ a ∈ start.1, ∃ b, Path a (List.replicate word.length model.ref) word b) :
    ∃ a ∈ start.2, ∃ b, Path a (List.replicate word.length model.target) word b :=
  language_inclusion fixed_observer_certificate.2.1 hr ha

def followup : Layer Node Probe :=
  ⟨alphabet,stationarySide referencePairs,
    ⟨rows (shortlist 55 (localInput 55)),Prod.snd,
      fun a b => decide ((b.1.1%130,b.1.2%130) = a.1)⟩⟩

def word : List Probe := [.lower 2,.upper 2]

theorem refinement_changes_language :
    (run model start word).any (fun s => !s.2.isEmpty) = true ∧
      Missing start [model,followup] word := by
  refine ⟨by decide,([((2,2),.upper 2)],[]),?_,by decide⟩
  unfold followup
  rw [fine_empty]
  decide

theorem recovered_path_control :
    let p : Node := ((102,102),.lower 2)
    recover model.target start.2 word = some [p,p,((102,102),.upper 2)] := by decide

end Native55969

#print axioms Native55969.original_scales
#print axioms Native55969.physical_membership
#print axioms Native55969.endpoints
#print axioms Native55969.signed_cut
#print axioms Native55969.literal_trace
#print axioms Native55969.quotient_projection_control
#print axioms Native55969.read_literal_quotient
#print axioms Native55969.complete5
#print axioms Native55969.fine_empty
#print axioms Native55969.fine_rules_out_original_roots
#print axioms Native55969.fixed_observer_certificate
#print axioms Native55969.native_fixed_precision_inclusion
#print axioms Native55969.refinement_changes_language
#print axioms Native55969.recovered_path_control
#print axioms Native55969.original_roots_enter_coarse
