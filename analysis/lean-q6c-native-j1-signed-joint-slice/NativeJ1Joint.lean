import JointReceiverCut
import ClippedCRT
import NativeF34Data
import NativeBandData

namespace NativeJ1Joint

open ReceiverReconstruction JointReceiverCut
open NativeF34Data (A S B g U N F G L0 L1)
open NativeBandData

set_option maxHeartbeats 5000000
set_option maxRecDepth 16000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def lWindow : Bounds := ⟨L0,L1⟩
def scaleE : Int := originalDenominator*key
def stockScale : Int := F*G
def stockQuotient : Int := N/scaleE
def trace (u k : Int) : Int := g*k-13*stockScale*scaleE*u
def originalChart (u : Int) : Prop :=
  eLo ≤ scaleE*u ∧ scaleE*u ≤ eHi ∧ stride ∣ u-uLo

def chart (u : Int) : Prop := uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo

/-- Closed product-height clipping for a single residue class. -/
theorem clipped_height_iff {d E lo hi low high u : Int} (hE : 0 < E)
    (hAlign : d ∣ hi-lo) (hPrev : E*(lo-d) < low)
    (hLo : low ≤ E*lo) (hHi : E*hi ≤ high) (hNext : high < E*(hi+d))
    (hres : d ∣ u-lo) : (low ≤ E*u ∧ E*u ≤ high) ↔ lo ≤ u ∧ u ≤ hi := by
  constructor
  · rintro ⟨hUL,hUU⟩
    constructor
    · by_cases h : lo ≤ u
      · exact h
      · have hh : d ∣ lo-u := by
          rw [show lo-u = -(u-lo) by omega,Int.dvd_neg]
          exact hres
        have hd' := Int.le_of_dvd (by omega : 0 < lo-u) hh
        have hBound := Int.mul_le_mul_of_nonneg_left
          (by omega : u ≤ lo-d) (Int.le_of_lt hE)
        omega
    · by_cases h : u ≤ hi
      · exact h
      · have hh := Int.dvd_sub hres hAlign
        rw [show (u-lo)-(hi-lo) = u-hi by omega] at hh
        have hd' := Int.le_of_dvd (by omega : 0 < u-hi) hh
        have hBound := Int.mul_le_mul_of_nonneg_left
          (by omega : hi+d ≤ u) (Int.le_of_lt hE)
        omega
  · rintro ⟨hl,hU⟩
    exact ⟨Int.le_trans hLo (Int.mul_le_mul_of_nonneg_left hl (Int.le_of_lt hE)),
      Int.le_trans (Int.mul_le_mul_of_nonneg_left hU (Int.le_of_lt hE)) hHi⟩

theorem original_scales :
    scaleE = 3297551817205434464719952558617441 ∧
    N = scaleE*stockQuotient ∧ S = g*stockScale*N ∧
    Int.gcd stockQuotient 2288 = 1 ∧ receiver.balanced := by
  unfold scaleE stockScale stockQuotient receiver Receiver.balanced
  decide

theorem original_chart_iff (u : Int) : originalChart u ↔ chart u := by
  unfold originalChart chart
  constructor
  · rintro ⟨hl,hu,hs⟩
    have h := (clipped_height_iff (by unfold scaleE; decide)
      (by decide : stride ∣ uHi-uLo) (by unfold scaleE; decide : scaleE*(uLo-stride) < eLo)
      (by unfold scaleE; decide : eLo ≤ scaleE*uLo) (by unfold scaleE; decide : scaleE*uHi ≤ eHi)
      (by unfold scaleE; decide : eHi < scaleE*(uHi+stride)) hs).mp ⟨hl,hu⟩
    exact ⟨h.1,h.2,hs⟩
  · rintro ⟨hl,hu,hs⟩
    have h := (clipped_height_iff (by unfold scaleE; decide)
      (by decide : stride ∣ uHi-uLo) (by unfold scaleE; decide : scaleE*(uLo-stride) < eLo)
      (by unfold scaleE; decide : eLo ≤ scaleE*uLo) (by unfold scaleE; decide : scaleE*uHi ≤ eHi)
      (by unfold scaleE; decide : eHi < scaleE*(uHi+stride)) hs).mpr ⟨hl,hu⟩
    exact ⟨h.1,h.2,hs⟩

theorem preserves_signed_phase {u : Int} (h : originalChart u) : (scaleE*u)%32 = 17 := by
  have hr : (32:Int) ∣ u-uLo :=
    Int.dvd_trans (by decide : (32:Int) ∣ stride) h.2.2
  have hm := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp hr)
  rw [Int.mul_emod,hm]
  decide

/-- Transfer the exact complementary quotient to one coherent residue. -/
theorem quotient_mod {u k Q a i m : Int} (h : u*k = Q)
    (hu : u%m = a%m) (hi : (i*a)%m = 1) :
    k%m = (i*Q)%m := by
  have hinv : (i*u)%m = 1 := by
    rw [Int.mul_emod i u m,hu,← Int.mul_emod]
    exact hi
  calc
    k%m = ((i*u)*k)%m := by rw [Int.mul_emod (i*u) k m,hinv,Int.one_mul,Int.emod_emod]
    _ = (i*Q)%m := by rw [Int.mul_assoc,h]

theorem trace_mod_of_residues {m u k r v : Int} (hu : u%m = r%m) (hk : k%m = v%m) :
    trace u k%m = trace r v%m := by
  unfold trace
  rw [Int.sub_emod (g*k) _ m, Int.sub_emod (g*v) _ m]
  rw [Int.mul_emod g k m,Int.mul_emod g v m,hk]
  rw [Int.mul_emod (13*stockScale*scaleE) u m,Int.mul_emod (13*stockScale*scaleE) r m,hu]

theorem exact_chart_tie {u k : Int} (h : u*k = stockQuotient) :
    (scaleE*u)*k = N := by
  rw [Int.mul_assoc,h,← original_scales.2.1]

theorem exact_S_of_chart_quotient {u k : Int} (h : u*k = stockQuotient) :
    (stockScale*scaleE*u)*(g*k) = S := by
  calc
    (stockScale*scaleE*u)*(g*k) = g*stockScale*((scaleE*u)*k) := by ac_rfl
    _ = S := by rw [exact_chart_tie h,← original_scales.2.2.1]

def q : Nat := 88
def padded : Int := rootMod q

theorem joint_project_same_trace {q' : Nat} (r : Receiver) {T1 T2 : Int}
    (h : T1%(rootMod q':Int) = T2%(rootMod q':Int)) :
    project q' r T1 = project q' r T2 := by
  have hSq : (T1*T1)%(rootMod q':Int) = (T2*T2)%(rootMod q':Int) := by
    rw [Int.mul_emod T1 T1,Int.mul_emod T2 T2,h]
  have hL : TwoRadicand.lower r.sigma T1%(rootMod q':Int) =
      TwoRadicand.lower r.sigma T2%(rootMod q':Int) := by
    unfold TwoRadicand.lower
    rw [Int.sub_emod r.sigma (T1*T1),Int.sub_emod r.sigma (T2*T2),hSq]
  unfold project
  rw [TwoRadicand.reducedResidues_exact,TwoRadicand.reducedResidues_exact,h,hL]
  unfold TwoRadicand.upper
  rw [Int.add_emod (TwoRadicand.lower r.sigma T1),Int.add_emod (TwoRadicand.lower r.sigma T2),hL]

theorem uOne_empty :
    project q receiver 1356 = ⟨1356,1492,452,114,162⟩ ∧
      shortlist q (project q receiver 1356) = [] := by decide

/-- The entire physical CRT slice u=1 mod 2288 fails at its actual trace,
conditional only on the original exact quotient. -/
theorem reject_joint_slice {u k : Int} (hu : u%2288 = 1)
    (hk : u*k = stockQuotient) : ¬ ∃ L M : Int, FrameAt receiver lWindow (trace u k) L M := by
  have hm : k%2288 = (1*stockQuotient)%2288 :=
    quotient_mod (a := 1) hk hu (by decide)
  have hTrace := trace_mod_of_residues (r := 1) (v := 1*stockQuotient) hu hm
  have ht : trace u k%padded = 1356%padded := by
    exact hTrace.trans (by decide : trace 1 (1*stockQuotient)%2288 = 1356%2288)
  have hp := joint_project_same_trace (q' := q) receiver ht
  apply empty_shortlist_rejects (q := q) (by decide) original_scales.2.2.2.2
  rw [hp]
  exact uOne_empty.2

def rejected11 (u : Int) : Bool := ([1,3,4,7,8,10] : List Int).contains (u%11)

private theorem native_mod11_table :
    ∀ u k : Fin 11,
      ((u.val:Int)*(k.val:Int))%11 = 7 →
      rejected11 u.val = true →
      TwoRadicand.squareResidue 11 (5-((k.val:Int)-4*u.val)*((k.val:Int)-4*u.val)) = false := by
  decide

private theorem no_square_lower11 {u k : Int}
    (hu : rejected11 u = true) (hk : u*k = stockQuotient) :
    ¬ TwoRadicand.ModularSquare 11 (TwoRadicand.lower receiver.sigma (trace u k)) := by
  let x : Fin 11 := ⟨(u%11).toNat,by have := Int.emod_lt_of_pos u (by decide : 0 < (11:Int)); omega⟩
  let y : Fin 11 := ⟨(k%11).toNat,by have := Int.emod_lt_of_pos k (by decide : 0 < (11:Int)); omega⟩
  have hx : (x.val:Int) = u%11 := Int.toNat_of_nonneg (Int.emod_nonneg _ (by decide))
  have hy : (y.val:Int) = k%11 := Int.toNat_of_nonneg (Int.emod_nonneg _ (by decide))
  have hxy : ((x.val:Int)*(y.val:Int))%11 = 7 := by
    rw [hx,hy,← Int.mul_emod,hk]
    decide
  have hxBad : rejected11 x.val = true := by
    simpa only [rejected11,hx,Int.emod_emod] using hu
  have hTR : trace u k%11 = ((y.val:Int)-4*x.val)%11 := by
    unfold trace
    rw [Int.sub_emod,Int.mul_emod g k,Int.mul_emod (13*stockScale*scaleE) u]
    rw [show g%11 = 1 by decide,show (13*stockScale*scaleE)%11 = 4 by decide]
    rw [← hx,← hy,Int.one_mul,← Int.sub_emod]
  have hLower : TwoRadicand.lower receiver.sigma (trace u k)%11 =
      (5-((y.val:Int)-4*x.val)*((y.val:Int)-4*x.val))%11 := by
    unfold TwoRadicand.lower
    rw [Int.sub_emod receiver.sigma,Int.sub_emod (5:Int)]
    rw [Int.mul_emod (trace u k) (trace u k)]
    rw [hTR,← Int.mul_emod,show receiver.sigma%11 = 5%11 by decide]
  intro hs
  have hTrue := (TwoRadicand.squareResidue_spec (by decide : 0 < (11:Nat)) _).mpr
    (show TwoRadicand.ModularSquare 11
      (5-((y.val:Int)-4*x.val)*((y.val:Int)-4*x.val)) from by
        obtain ⟨z,hz⟩ := hs
        exact ⟨z,hz.trans hLower⟩)
  rw [native_mod11_table x y hxy hxBad] at hTrue
  contradiction

theorem reject_six_11_classes {u k : Int}
    (h : rejected11 u = true) (hQ : u*k = stockQuotient) :
    ¬ ∃ L M : Int, FrameAt receiver lWindow (trace u k) L M := by
  rintro ⟨L,M,hFrame⟩
  have hw := receiver_roots_iff_frameAt.mpr hFrame
  exact TwoRadicand.no_integer_square_of_local_obstruction (no_square_lower11 h hQ) ⟨L,hw.lowerSquare⟩

def rejectedLo : Int := 1835404339067241256936337
def rejectedHi : Int := 1874877200996097484460561
def survivorLo : Int := 1835404339067241286797041
def survivorHi : Int := 1874877200996097474413969
def sliceStep : Int := 39907296

theorem exact_crt_slices :
    sliceStep = (Int.lcm stride 2288 : Int) ∧
    chart rejectedLo ∧ chart rejectedHi ∧ rejectedLo%2288 = 1 ∧ rejectedHi%2288 = 1 ∧
    rejectedLo-sliceStep < uLo ∧ uHi < rejectedHi+sliceStep ∧
    (rejectedHi-rejectedLo)/sliceStep+1 = 989113918639245 ∧
    chart survivorLo ∧ chart survivorHi ∧ survivorLo%2288 = 17 ∧ survivorHi%2288 = 17 ∧
    survivorLo-sliceStep < uLo ∧ uHi < survivorHi+sliceStep ∧
    (survivorHi-survivorLo)/sliceStep+1 = 989113918639244 := by
  unfold chart rejectedLo rejectedHi survivorLo survivorHi sliceStep
  decide

theorem physical_slice_clip {u root residue : Int}
    (hroot : stride ∣ root-uLo)
    (hResidue : (2288:Int) ∣ root-residue) :
    (originalChart u ∧ u%2288 = residue%2288) ↔
      u ∈ ClippedCRT.clip root sliceStep uLo uHi := by
  have hCRT := ClippedCRT.congruences_iff (x := u) hroot hResidue
  rw [← exact_crt_slices.1] at hCRT
  rw [original_chart_iff,ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep)]
  unfold chart
  constructor
  · rintro ⟨⟨hl,hu,hs⟩,hm⟩
    have hm' : (2288:Int) ∣ u-residue :=
      Int.dvd_iff_emod_eq_zero.mpr (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hm)
    exact ⟨hl,hu,hCRT.mp ⟨hs,hm'⟩⟩
  · rintro ⟨hl,hu,hm⟩
    obtain ⟨hs,hr⟩ := hCRT.mpr hm
    exact ⟨⟨hl,hu,hs⟩,Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
      (Int.dvd_iff_emod_eq_zero.mp hr)⟩

theorem two_slice_counts :
    (ClippedCRT.clip rejectedLo sliceStep uLo uHi).length = 989113918639245 ∧
    (ClippedCRT.clip survivorLo sliceStep uLo uHi).length = 989113918639244 := by
  rw [ClippedCRT.clip_length,ClippedCRT.clip_length]
  decide

/-- These two labels are read on the same physical endpoint, with their
actual residues modulo the one padded common modulus. -/
theorem same_label_survivor :
    originalChart survivorLo ∧
    project q receiver 716 = ⟨716,532,1780,114,162⟩ ∧
    (86,190) ∈ shortlist q (project q receiver 716) ∧
    aAt 86 190 = 4 ∧ bAt 86 190 = 138 ∧ xAt 86 716 = 65 ∧ yAt 86 716 = 76 ∧
    lWindow.Contains (L0+(86-L0)%2288) ∧ L0+(86-L0)%2288 < 0 ∧
    (L0+(86-L0)%2288)%2288 = 86 := by
  refine ⟨(original_chart_iff _).mpr ?_,by decide,?_,by decide,by decide,by decide,by decide,?_,by decide,by decide⟩
  · unfold chart survivorLo
    decide
  · refine mem_shortlist.mpr ⟨mem_squareLabels.mpr ?_,mem_squareLabels.mpr ?_,?_,?_⟩
    · refine ⟨by decide,by decide,by decide⟩
    · refine ⟨by decide,by decide,by decide⟩
    · unfold divisions
      decide
    · unfold norms
      decide
  · exact ⟨by decide,by decide⟩

theorem survivor_conditions_if_quotient {k : Int} (hk : survivorLo*k = stockQuotient) :
    (86,190) ∈ shortlist q (project q receiver (trace survivorLo k)) := by
  have hU : survivorLo%2288 = (17:Int)%2288 := by unfold survivorLo; decide
  have hm : k%2288 = (673*stockQuotient)%2288 :=
    quotient_mod (a := 17) hk hU (by decide)
  have hTrace := trace_mod_of_residues (v := 673*stockQuotient) hU hm
  have ht : trace survivorLo k%padded = 716%padded := by
    exact hTrace.trans (by decide : trace 17 (673*stockQuotient)%2288 = 716%2288)
  rw [joint_project_same_trace (q' := q) receiver ht]
  exact same_label_survivor.2.2.1

theorem modular_quotient_survivor :
    (survivorLo*289)%2288 = stockQuotient%2288 ∧
    trace survivorLo 289%2288 = 716 ∧
    (86,190) ∈ shortlist q (project q receiver (trace survivorLo 289)) := by
  have hT : trace survivorLo 289%2288 = 716 := by decide
  refine ⟨by decide,hT,?_⟩
  have hProj := joint_project_same_trace (q' := q) receiver (show
    trace survivorLo 289%(rootMod q:Int) = 716%(rootMod q:Int) from hT)
  rw [hProj]
  exact same_label_survivor.2.2.1

theorem certified_physical_slice {u k : Int}
    (h : u ∈ ClippedCRT.clip rejectedLo sliceStep uLo uHi)
    (hk : u*k = stockQuotient) : ¬ ∃ L M : Int, FrameAt receiver lWindow (trace u k) L M := by
  have hx := (physical_slice_clip (root := rejectedLo) (residue := 1)
    (by decide) (by decide)).mpr h
  exact reject_joint_slice hx.2 hk

theorem compatible_survivor_projections :
    (86,190) ∈ shortlist 8 (project 8 receiver 716) ∧
    (86,190) ∈ shortlist 11 (project 11 receiver 716) ∧
    (2288:Int) = (Int.lcm 208 286:Int) := by
  refine ⟨?_,?_,by decide⟩
  · apply mem_shortlist.mpr
    refine ⟨mem_squareLabels.mpr ⟨by decide,by decide,by decide⟩,
      mem_squareLabels.mpr ⟨by decide,by decide,by decide⟩,?_,?_⟩
    · unfold divisions
      decide
    · unfold norms
      decide
  · apply mem_shortlist.mpr
    refine ⟨mem_squareLabels.mpr ⟨by decide,by decide,by decide⟩,
      mem_squareLabels.mpr ⟨by decide,by decide,by decide⟩,?_,?_⟩
    · unfold divisions
      decide
    · unfold norms
      decide

end NativeJ1Joint

#print axioms NativeJ1Joint.clipped_height_iff
#print axioms NativeJ1Joint.original_scales
#print axioms NativeJ1Joint.original_chart_iff
#print axioms NativeJ1Joint.quotient_mod
#print axioms NativeJ1Joint.trace_mod_of_residues
#print axioms NativeJ1Joint.exact_chart_tie
#print axioms NativeJ1Joint.exact_S_of_chart_quotient
#print axioms NativeJ1Joint.joint_project_same_trace
#print axioms NativeJ1Joint.uOne_empty
#print axioms NativeJ1Joint.reject_joint_slice
#print axioms NativeJ1Joint.reject_six_11_classes
#print axioms NativeJ1Joint.exact_crt_slices
#print axioms NativeJ1Joint.same_label_survivor
#print axioms NativeJ1Joint.survivor_conditions_if_quotient
#print axioms NativeJ1Joint.physical_slice_clip
#print axioms NativeJ1Joint.two_slice_counts
#print axioms NativeJ1Joint.compatible_survivor_projections
#print axioms NativeJ1Joint.preserves_signed_phase
#print axioms NativeJ1Joint.modular_quotient_survivor
#print axioms NativeJ1Joint.certified_physical_slice
