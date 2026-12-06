import ShortestBlock
import ClippedCRT
import NativeF34Data
import Native443713Data
import ReceiverReconstruction

namespace Native443713Block

open ShortestBlock ReceiverReconstruction
open Native443713Data
open NativeF34Data (A S B g U N F G L0 L1)

set_option maxHeartbeats 15000000
set_option maxRecDepth 16000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*443713
def K : Int := g*N
def J : Int := 13*(F*G)
def trace (u k : Int) : Int := g*k-J*(E*u)

def state (u : Int) : Int := E*u%1681
def chart (u : Int) : Prop := uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo
def sliceStep : Int := 41*stride
def points : List Int := ClippedCRT.clip first sliceStep uLo uHi

def poly (a b c t : Int) : Int := a*(t*t)*(t*t)+b*(t*t)+c

private def Cong (m x y : Int) : Prop := x%m = y%m

private instance (m x y : Int) : Decidable (Cong m x y) := by
  unfold Cong
  infer_instance

private theorem addC {m x y z w : Int} (h : Cong m x y) (j : Cong m z w) :
    Cong m (x+z) (y+w) := by
  unfold Cong at *
  rw [Int.add_emod x z m,Int.add_emod y w m,h,j]

private theorem mulC {m x y z w : Int} (h : Cong m x y) (j : Cong m z w) :
    Cong m (x*z) (y*w) := by
  unfold Cong at *
  rw [Int.mul_emod x z m,Int.mul_emod y w m,h,j]

private theorem cong_dvd {m x y : Int} : Cong m x y ↔ m ∣ x-y := by
  unfold Cong
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero,Int.dvd_iff_emod_eq_zero]

theorem original_scales :
    E = 19615334005438512228282604395074881 ∧ U%4294967296 = 1694572635 ∧
    E ∣ N ∧ S = g*(F*G)*N ∧ receiver.balanced ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 17 := by unfold E receiver Receiver.balanced; decide

theorem chart_physical {u : Int} (h : chart u) :
    eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17 := by
  have hE := Int.le_of_lt original_scales.2.2.2.2.2.1
  have hc : Cong 32 u uLo := cong_dvd.mpr (Int.dvd_trans (by decide : (32:Int) ∣ stride) h.2.2)
  have hp : E*u%32 = E*uLo%32 := mulC (m := 32) (x := E) rfl hc
  exact ⟨Int.le_trans original_scales.2.2.2.2.2.2.2.1
      (Int.mul_le_mul_of_nonneg_left h.1 hE),
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h.2.1 hE)
      original_scales.2.2.2.2.2.2.2.2.1,
    hp.trans original_scales.2.2.2.2.2.2.2.2.2.2⟩

theorem exact_slice (u : Int) : u ∈ points ↔ chart u ∧ E*u%41 = 1 := by
  have align : stride ∣ first-uLo := by decide
  have inv : Cong 41 (3*E) 1 := by decide
  have phase : E*first%41 = 1 := by decide
  have hu : Cong 41 u first ↔ E*u%41 = 1 := by
    constructor
    · intro h
      exact (mulC (x := E) rfl h).trans phase
    · intro h
      have hh : Cong 41 (E*u) (E*first) := h.trans phase.symm
      have h' := mulC (x := 3) rfl hh
      rw [← Int.mul_assoc,← Int.mul_assoc] at h'
      have hleft := mulC inv (z := u) rfl
      have hright := mulC inv (z := first) rfl
      simpa only [Int.one_mul] using hleft.symm.trans (h'.trans hright)
  have j := ClippedCRT.congruences_iff (x := u) align
    (show (41:Int) ∣ first-first by simp)
  rw [show (Int.lcm stride 41:Int) = sliceStep by decide] at j
  unfold points chart
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep),← hu,cong_dvd]
  constructor
  · rintro ⟨hl,hh,hd⟩
    exact ⟨⟨hl,hh,(j.mpr hd).1⟩,(j.mpr hd).2⟩
  · rintro ⟨⟨hl,hh,hd⟩,he⟩
    exact ⟨hl,hh,j.mp ⟨hd,he⟩⟩

theorem endpoints :
    ClippedCRT.lowIndex first sliceStep uLo = 0 ∧
    first + sliceStep*ClippedCRT.highIndex first sliceStep uHi = last ∧
    (points.length : Int) = count := by
  unfold points
  rw [ClippedCRT.clip_length]
  decide

theorem last_omission :
    last ∈ points ∧ last ∉ ClippedCRT.clip first sliceStep uLo (last-1) := by
  unfold points
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep),
    ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep)]
  decide

def start : List Int := (List.range 41).map (fun i : Nat => 1+41*(i:Int))
def lower : List Int := start.filter fun t => decide (poly a b0 c t%1681 = 0)
def upper : List Int := start.filter fun t => decide (poly a b1 c t%1681 = 0)
def gates : List (List Int) := [lower,upper]
def edge (x y : Int) : Bool := decide (x = y)

private theorem state_mod {u : Int} (h : E*u%41 = 1) : state u%41 = 1 := by
  unfold state
  rwa [Int.emod_emod_of_dvd _ (by decide : (41:Int) ∣ 1681)]

theorem initial_covers {u : Int} (h : E*u%41 = 1) : state u ∈ start := by
  have h0 : 0 ≤ state u := Int.emod_nonneg _ (by decide)
  have h1 : state u < 1681 := Int.emod_lt_of_pos _ (by decide)
  obtain ⟨k,hk⟩ := cong_dvd.mp (show Cong 41 (state u) 1 from state_mod h)
  have hp : 0 ≤ k := by omega
  have hi : k.toNat < 41 := by omega
  unfold start
  exact List.mem_map.mpr ⟨k.toNat,List.mem_range.mpr hi,by rw [Int.toNat_of_nonneg hp]; omega⟩

/-- Clear the exact complementary quotient before asking for a receiver digit. -/
theorem cleared {u k C z : Int} (hQ : (E*u)*k = N)
    (hS : z*z = C-trace u k*trace u k) :
    ((E*u)*z)*((E*u)*z) = poly (-(J*J)) (C+2*K*J) (-(K*K)) (E*u) := by
  have eT : (E*u)*trace u k = K-J*((E*u)*(E*u)) := by
    unfold trace K
    calc
      (E*u)*(g*k-J*(E*u)) = g*((E*u)*k)-J*((E*u)*(E*u)) := by grind
      _ = _ := by rw [hQ]
  calc
    _ = (E*u)*(E*u)*(z*z) := by ac_rfl
    _ = C*((E*u)*(E*u))-((E*u)*trace u k)*((E*u)*trace u k) := by rw [hS]; grind
    _ = _ := by rw [eT]; unfold poly; grind

private theorem values :
    Cong 1681 (-(J*J)) a ∧ Cong 1681 (-(K*K)) c ∧
    Cong 1681 (receiver.sigma+2*K*J) b0 ∧
    Cong 1681 (receiver.sigma+52*A+2*K*J) b1 ∧
    poly a b0 c 1%41 = 0 ∧ poly a b1 c 1%41 = 0 := by
  unfold Cong receiver Receiver.sigma J K
  decide

private theorem square_cancels {z : Int} (h : (z*z)%41 = 0) : z%41 = 0 := by
  have test : ∀ r : Fin 41, (r.val*r.val)%41 = 0 → r.val = 0 := by decide +kernel
  let r := z%41
  have hn : 0 ≤ r := Int.emod_nonneg _ (by decide)
  have hl : r < 41 := Int.emod_lt_of_pos _ (by decide)
  have hr : (r*r)%41 = 0 := (Int.mul_emod z z 41).symm.trans h
  have hN : (r.toNat*r.toNat)%41 = 0 := by
    have eq : (↑((r.toNat*r.toNat)%41):Int) = (r*r)%41 := by
      rw [← Int.ofNat_mod_ofNat,Int.natCast_mul,Int.toNat_of_nonneg hn]
      rfl
    omega
  have h0 := test ⟨r.toNat,by omega⟩ hN
  change r.toNat = 0 at h0
  omega

private theorem polyC {m a b c a' b' c' s t : Int}
    (ha : Cong m a a') (hb : Cong m b b') (hc : Cong m c c') (ht : Cong m s t) :
    Cong m (poly a b c s) (poly a' b' c' t) :=
  let h := mulC ht ht
  addC (addC (mulC (mulC ha h) h) (mulC hb h)) hc

private theorem forced_zero {u k C z b : Int} (hQ : (E*u)*k = N)
    (hs : z*z = C-trace u k*trace u k) (hu : E*u%41 = 1)
    (hB : Cong 1681 (C+2*K*J) b) (hP : poly a b c 1%41 = 0) :
    poly a b c (state u)%1681 = 0 := by
  have hstate : Cong 1681 (E*u) (state u) := by unfold Cong state; rw [Int.emod_emod]
  have h := polyC values.1 hB values.2.1 hstate
  rw [← cleared hQ hs] at h
  have hm : Cong 41 (state u) 1 := by unfold Cong; exact state_mod hu
  have h0 : Cong 41 (poly a b c (state u)) 0 :=
    (polyC rfl rfl rfl hm).trans hP
  have hd : Cong 41 (((E*u)*z)*((E*u)*z)) (poly a b c (state u)) :=
    cong_dvd.mpr (Int.dvd_trans (by decide : (41:Int) ∣ 1681) (cong_dvd.mp h))
  have hZ : ((E*u)*z)%41 = 0 := square_cancels (hd.trans h0)
  obtain ⟨i,hi⟩ := Int.dvd_iff_emod_eq_zero.mpr hZ
  have hZ2 : (1681:Int) ∣ ((E*u)*z)*((E*u)*z) := ⟨i*i,by rw [hi]; grind⟩
  exact h.symm.trans (Int.dvd_iff_emod_eq_zero.mp hZ2)

theorem true_roots_project {u k L M : Int} (hQ : (E*u)*k = N) (hu : E*u%41 = 1)
    (hL : L*L = TwoRadicand.lower receiver.sigma (trace u k))
    (hM : M*M = TwoRadicand.upper receiver.A receiver.sigma (trace u k)) :
    state u ∈ start ∧ state u ∈ lower ∧ state u ∈ upper := by
  have hm := initial_covers hu
  have hw : M*M = (receiver.sigma+52*A)-trace u k*trace u k := by
    unfold TwoRadicand.upper TwoRadicand.lower at hM
    change _ = _ - _ * _ + 52*A at hM
    omega
  refine ⟨hm,List.mem_filter.mpr ⟨hm,decide_eq_true_eq.mpr
    (forced_zero hQ hL hu values.2.2.1 values.2.2.2.2.1)⟩,
    List.mem_filter.mpr ⟨hm,decide_eq_true_eq.mpr
    (forced_zero hQ hw hu values.2.2.2.1 values.2.2.2.2.2)⟩⟩

def cert : Certificate Int := ⟨[start,[1354],[]],[1354,1354]⟩

theorem exact_certificate :
    lower = [1354] ∧ upper = [1] ∧
    extract edge start gates = some cert ∧
    check edge start gates cert = true := by decide

theorem shortest_native_block :
    cert.horizon = 2 ∧ ¬ Admits edge start gates ∧
    Admits edge start [lower] ∧ Admits edge start [upper] := by
  have h := check_sound exact_certificate.2.2.2
  refine ⟨rfl,h.2.1,h.2.2 1 (by decide),?_⟩
  rw [exact_certificate.2.1]
  exact checked_path (path := [1,1]) (by decide)

theorem original_slice_excludes {u k L M : Int} (hu : u ∈ points)
    (hQ : (E*u)*k = N) :
    (eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17) ∧
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (trace u k) L M := by
  obtain ⟨hc,hp⟩ := (exact_slice u).mp hu
  refine ⟨chart_physical hc,?_⟩
  intro h
  obtain ⟨h0,h1,h2⟩ := true_roots_project hQ hp h.lowerSquare h.upperSquare
  exact shortest_native_block.2.1 ⟨state u,h0,[state u,state u],
    .next h1 (by simp [edge]) (.next h2 (by simp [edge]) .stop)⟩

/-- Mask projections lifted back to exact physical addresses, with the
opposite gate failing on each. They are controls for the projected digit model. -/
theorem two_real_one_gate_controls :
    lowerAddress ∈ points ∧ upperAddress ∈ points ∧
    state lowerAddress ∈ lower ∧ state lowerAddress ∉ upper ∧
    state upperAddress ∈ upper ∧ state upperAddress ∉ lower := by
  unfold points
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep),
    ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep)]
  decide

end Native443713Block

#print axioms Native443713Block.original_scales
#print axioms Native443713Block.chart_physical
#print axioms Native443713Block.exact_slice
#print axioms Native443713Block.endpoints
#print axioms Native443713Block.last_omission
#print axioms Native443713Block.initial_covers
#print axioms Native443713Block.cleared
#print axioms Native443713Block.true_roots_project
#print axioms Native443713Block.exact_certificate
#print axioms Native443713Block.shortest_native_block
#print axioms Native443713Block.original_slice_excludes
#print axioms Native443713Block.two_real_one_gate_controls
