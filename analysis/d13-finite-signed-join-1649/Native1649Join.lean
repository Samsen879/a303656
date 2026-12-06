import FiniteSignedJoin
import NativeF34Data
import Native1649Data

namespace Native1649Join

open FiniteSignedJoin SignedDigitCRT JointReceiverCut ReceiverReconstruction
open NativeF34Data (A S B g U N F G L0 L1)
open Native1649Data

set_option maxHeartbeats 15000000
set_option maxRecDepth 16000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator * 1649
def J : Int := 13*(F*G)
def K : Int := g*N
def trace (u k : Int) : Int := g*k-J*(E*u)

def chart (u : Int) : Prop :=
  uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo

def singular (u : Int) : Prop := E*u%4297 = 1339 ∨ E*u%4297 = 2958

theorem original_metadata :
    E = 72897764489586977763640043558513 ∧
    E ∣ N ∧ S = g*(F*G)*N ∧ receiver.balanced ∧
    eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ E*uLo%32 = 17 ∧ 0 < E := by
  unfold E receiver Receiver.balanced
  decide

theorem physical_signed {u : Int} (h : chart u) :
    eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17 := by
  have he := Int.le_of_lt original_metadata.2.2.2.2.2.2.2
  refine ⟨Int.le_trans original_metadata.2.2.2.2.1 (Int.mul_le_mul_of_nonneg_left h.1 he),
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h.2.1 he) original_metadata.2.2.2.2.2.1, ?_⟩
  have hc : Cong 32 u uLo := cong_iff_dvd.mpr (Int.dvd_trans (by decide : (32:Int) ∣ stride) h.2.2)
  unfold Cong at hc
  rw [Int.mul_emod E u 32,hc,← Int.mul_emod]
  exact original_metadata.2.2.2.2.2.2.1

private theorem cadd {n a b c d : Int} (h : Cong n a b) (j : Cong n c d) :
    Cong n (a+c) (b+d) := by
  unfold Cong at *
  rw [Int.add_emod a c n,Int.add_emod b d n,h,j]

private theorem cmul {n a b c d : Int} (h : Cong n a b) (j : Cong n c d) :
    Cong n (a*c) (b*d) := by
  unfold Cong at *
  rw [Int.mul_emod a c n,Int.mul_emod b d n,h,j]

private theorem down {m n a b : Int} (h : m ∣ n) (g : Cong n a b) :
    Cong m a b := cong_iff_dvd.mpr (Int.dvd_trans h (cong_iff_dvd.mp g))

def quartic (a b c e : Int) : Int := a*(e*e)*(e*e)+b*(e*e)+c

/-- A vanishing first derivative makes the whole residue class constant at depth two. -/
theorem quartic_frozen {p a b c r e : Int}
    (he : Cong p e r) (hd : p ∣ 4*a*r*r*r+2*b*r) :
    Cong (p*p) (quartic a b c e) (quartic a b c r) := by
  obtain ⟨i,hi⟩ := cong_iff_dvd.mp he
  obtain ⟨d,hd⟩ := hd
  apply cong_iff_dvd.mpr
  refine ⟨i*d+i*i*(6*a*r*r+4*a*r*(p*i)+a*(p*i)*(p*i)+b), ?_⟩
  have he' : e = r+p*i := by omega
  rw [he']
  calc
    quartic a b c (r+p*i)-quartic a b c r =
      p*i*(4*a*r*r*r+2*b*r)+(p*p)*(i*i*(6*a*r*r+4*a*r*(p*i)+a*(p*i)*(p*i)+b)) := by
        unfold quartic
        grind
    _ = _ := by rw [hd]; grind

private theorem coeffs :
    Cong 18464209 (-(J*J)) 14264149 ∧
    Cong 18464209 (NativeF34Data.sigma+2*K*J) 13391685 ∧
    Cong 18464209 (-(K*K)) 3422387 := by
  unfold Cong J K
  decide

theorem exact_quotient_clears {u k : Int} (h : (E*u)*k = N) :
    Cong 18464209 ((E*u)*(E*u)*TwoRadicand.lower receiver.sigma (trace u k))
      (quartic 14264149 13391685 3422387 (E*u)) := by
  have eT : (E*u)*trace u k = K-J*((E*u)*(E*u)) := by
    unfold trace K
    calc
      (E*u)*(g*k-J*(E*u)) = g*((E*u)*k)-J*((E*u)*(E*u)) := by grind
      _ = _ := by rw [h]
  have eq : (E*u)*(E*u)*TwoRadicand.lower receiver.sigma (trace u k) =
      quartic (-(J*J)) (NativeF34Data.sigma+2*K*J) (-(K*K)) (E*u) := by
    change (E*u)*(E*u)*(NativeF34Data.sigma-trace u k*trace u k) = _
    rw [show (E*u)*(E*u)*(NativeF34Data.sigma-trace u k*trace u k) =
        NativeF34Data.sigma*((E*u)*(E*u))-((E*u)*trace u k)*((E*u)*trace u k) by grind,eT]
    unfold quartic
    grind
  rw [eq]
  unfold quartic
  exact cadd (cadd (cmul (cmul coeffs.1 rfl) rfl) (cmul coeffs.2.1 rfl)) coeffs.2.2

theorem singular_value {u : Int} (h : singular u) :
    Cong 18464209 (quartic 14264149 13391685 3422387 (E*u)) 7420919 := by
  have transfer (r : Int) (he : Cong 4297 (E*u) r)
      (hd : (4297:Int) ∣ 4*14264149*r*r*r+2*13391685*r)
      (v : Cong 18464209 (quartic 14264149 13391685 3422387 r) 7420919) :=
    (quartic_frozen he hd).trans v
  rcases h with hl | hr
  · exact transfer 1339 hl (by decide) (by decide)
  · exact transfer 2958 hr (by decide) (by decide)

private theorem divisors4297 {a : Nat} (h : a ∣ 4297) : a = 1 ∨ a = 4297 := by
  have small : ∀ j : Fin 66, j.val ∣ 4297 → j.val = 1 := by decide +kernel
  obtain ⟨b,hb⟩ := h
  by_cases ha : a < 66
  · exact Or.inl (small ⟨a,ha⟩ ⟨b,hb⟩)
  by_cases hs : b < 66
  · have h1 := small ⟨b,hs⟩ ⟨a,by rw [Nat.mul_comm]; exact hb⟩
    change b = 1 at h1
    rw [h1,Nat.mul_one] at hb
    exact Or.inr hb.symm
  have hbig : 66*66 ≤ a*b :=
    Nat.mul_le_mul (Nat.le_of_not_gt ha) (Nat.le_of_not_gt hs)
  omega

theorem cancel_square4297 {z : Int} (h : (4297:Int) ∣ z*z) : (4297:Int) ∣ z := by
  have hD := Int.ofNat_dvd.mp (Int.gcd_dvd_right z 4297)
  rcases divisors4297 hD with h1 | hP
  · obtain ⟨u,v,he⟩ := ClippedCRT.bezout z 4297
    rw [h1] at he
    obtain ⟨a,ha⟩ := h
    exact ⟨a*u+z*v,by
      calc
        z = z*(z*u+4297*v) := by rw [← he]; simp
        _ = (z*z)*u+4297*(z*v) := by grind
        _ = _ := by rw [ha]; grind⟩
  · simpa only [hP] using Int.gcd_dvd_left z 4297

theorem no_square_depth_two {p value z : Int}
    (cancel : ∀ x : Int, p ∣ x*x → p ∣ x)
    (h0 : p ∣ value) (h1 : ¬ p*p ∣ value) (sq : Cong (p*p) (z*z) value) : False := by
  have hd := cong_iff_dvd.mp sq
  have hp : p ∣ p*p := ⟨p,rfl⟩
  have hz : p ∣ z*z := by
    have hh := Int.dvd_add (Int.dvd_trans hp hd) h0
    rwa [Int.sub_add_cancel] at hh
  obtain ⟨j,hj⟩ := cancel z hz
  have hzz : p*p ∣ z*z := ⟨j*j,by rw [hj]; ac_rfl⟩
  have bad := Int.dvd_sub hzz hd
  exact h1 (by rwa [Int.sub_sub_self] at bad)

theorem local_empty {u k : Int} (hQ : (E*u)*k = N) (hs : singular u) :
    Covers (rawInput receiver (trace u k)) 18464209 [] := by
  apply empty_cover_iff.mpr
  rintro ⟨w,hw⟩
  have hp : (18464209:Int) ∣ (rootMod 18464209:Int) := by decide
  have hh : Cong 18464209 (w.L*w.L) (TwoRadicand.lower receiver.sigma (trace u k)) :=
    down hp hw.1
  have hmul : Cong 18464209 (((E*u)*w.L)*((E*u)*w.L))
      ((E*u)*(E*u)*TwoRadicand.lower receiver.sigma (trace u k)) := by
    rw [show ((E*u)*w.L)*((E*u)*w.L) = ((E*u)*(E*u))*(w.L*w.L) by ac_rfl]
    exact cmul rfl hh
  exact no_square_depth_two (fun _ => cancel_square4297)
    (by decide : (4297:Int) ∣ 7420919) (by decide : ¬ (4297:Int)*4297 ∣ 7420919)
    ((hmul.trans (exact_quotient_clears hQ)).trans (singular_value hs))

def panel : List Nat := [4913,323,18464209]

theorem panel_empty_on_native_slice {u k : Int} (hQ : (E*u)*k = N) (hs : singular u) :
    ¬ ∃ w, At (period 4297 panel) (rawInput receiver (trace u k)) w :=
  empty_cover_iff.mp (panel_empty_local (Or.inr (by decide : 18464209 ∈ panel)) (local_empty hQ hs))

theorem no_original_signed_roots {u k L M : Int}
    (hq : (E*u)*k = N) (hs : singular u) :
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (trace u k) L M := by
  intro hr
  have h := exact_roots_mem (q := period 4297 panel) (by decide)
    original_metadata.2.2.2.1 hr
  rw [project_eq] at h
  obtain ⟨w,_,_,hw⟩ := lift_member h
  exact panel_empty_on_native_slice hq hs ⟨w,hw⟩

/-- At the coarse precision both original scalar radicands allow roots. -/
theorem coarse_control :
    let t : Int := 13
    (1339*t)%4297 = (K-J*(1339*1339))%4297 ∧
    TwoRadicand.lower receiver.sigma t%4297 = 0 ∧
    TwoRadicand.upper receiver.A receiver.sigma t%4297 = 1765*1765%4297 := by
  unfold K J receiver
  decide

def sliceStep : Int := stride*4297
def points (i : Int × Int × Nat) : List Int :=
  ClippedCRT.clip i.1 sliceStep uLo uHi

private theorem slice_iff {u first phase : Int}
    (hAlign : stride ∣ first-uLo) (hPhase : E*first%4297 = phase) :
    u ∈ ClippedCRT.clip first sliceStep uLo uHi ↔ chart u ∧ E*u%4297 = phase := by
  have inv : Cong 4297 (4145*E) 1 := by decide
  have huPhase : Cong 4297 u first ↔ E*u%4297 = phase := by
    constructor
    · intro h
      exact (cmul (a := E) rfl h).trans hPhase
    · intro h
      have hm : Cong 4297 (E*u) (E*first) := h.trans hPhase.symm
      have he := cmul (a := 4145) rfl hm
      rw [← Int.mul_assoc,← Int.mul_assoc] at he
      have hleft := cmul inv (b := 1) (c := u) rfl
      have hright := cmul inv (b := 1) (c := first) rfl
      simpa only [Int.one_mul] using hleft.symm.trans (he.trans hright)
  have hJoin := ClippedCRT.congruences_iff (x := u) hAlign
    (show (4297:Int) ∣ first-first by simp)
  rw [show (Int.lcm stride 4297:Int) = sliceStep by decide] at hJoin
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep)]
  unfold chart
  rw [← huPhase,cong_iff_dvd]
  constructor
  · rintro ⟨hL,hU,hD⟩
    obtain ⟨hA,hP⟩ := hJoin.mpr hD
    exact ⟨⟨hL,hU,hA⟩,hP⟩
  · rintro ⟨⟨hL,hU,hA⟩,hP⟩
    exact ⟨hL,hU,hJoin.mp ⟨hA,hP⟩⟩

theorem exact_chart_slices (u : Int) :
    (u ∈ points slice1339 ↔ chart u ∧ E*u%4297 = 1339) ∧
    (u ∈ points slice2958 ↔ chart u ∧ E*u%4297 = 2958) :=
  ⟨slice_iff (by decide) (by decide),slice_iff (by decide) (by decide)⟩

theorem exact_slice_endpoints :
    ClippedCRT.lowIndex slice1339.1 sliceStep uLo = 0 ∧
    ClippedCRT.lowIndex slice2958.1 sliceStep uLo = 0 ∧
    slice1339.1 + sliceStep * ClippedCRT.highIndex slice1339.1 sliceStep uHi = slice1339.2.1 ∧
    slice2958.1 + sliceStep * ClippedCRT.highIndex slice2958.1 sliceStep uHi = slice2958.2.1 ∧
    (points slice1339).length = slice1339.2.2 ∧ (points slice2958).length = slice2958.2.2 := by
  unfold points
  rw [ClippedCRT.clip_length,ClippedCRT.clip_length]
  decide

theorem slices_disjoint (u : Int) :
    ¬ (u ∈ points slice1339 ∧ u ∈ points slice2958) := by
  rintro ⟨h1,h2⟩
  have h3 := ((exact_chart_slices u).1.mp h1).2
  rw [((exact_chart_slices u).2.mp h2).2] at h3
  exact (by decide : ¬ (2958:Int) = 1339) h3

theorem exact_excluded_address_count :
    ((points slice1339) ++ (points slice2958)).length = 2977998064066634 := by
  rw [List.length_append,exact_slice_endpoints.2.2.2.2.1,exact_slice_endpoints.2.2.2.2.2]
  decide

theorem native_scope {u k L M : Int}
    (h : u ∈ points slice1339 ∨ u ∈ points slice2958)
    (hQ : (E*u)*k = N) :
    (eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17) ∧
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (trace u k) L M := by
  have hs : chart u ∧ singular u := by
    rcases h with h | h
    · obtain ⟨hc,hr⟩ := (exact_chart_slices u).1.mp h
      exact ⟨hc,Or.inl hr⟩
    · obtain ⟨hc,hr⟩ := (exact_chart_slices u).2.mp h
      exact ⟨hc,Or.inr hr⟩
  exact ⟨physical_signed hs.1,no_original_signed_roots hQ hs.2⟩

theorem omitted_endpoint :
    slice1339.2.1 ∈ points slice1339 ∧
    slice1339.2.1 ∉ ClippedCRT.clip slice1339.1 sliceStep uLo (slice1339.2.1-1) := by
  unfold points
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep),
    ClippedCRT.mem_clip_iff (by decide : 0 < sliceStep)]
  decide

end Native1649Join

#print axioms Native1649Join.original_metadata
#print axioms Native1649Join.physical_signed
#print axioms Native1649Join.quartic_frozen
#print axioms Native1649Join.exact_quotient_clears
#print axioms Native1649Join.singular_value
#print axioms Native1649Join.cancel_square4297
#print axioms Native1649Join.no_square_depth_two
#print axioms Native1649Join.local_empty
#print axioms Native1649Join.panel_empty_on_native_slice
#print axioms Native1649Join.no_original_signed_roots
#print axioms Native1649Join.coarse_control
#print axioms Native1649Join.exact_chart_slices
#print axioms Native1649Join.exact_slice_endpoints
#print axioms Native1649Join.slices_disjoint
#print axioms Native1649Join.native_scope
#print axioms Native1649Join.omitted_endpoint
#print axioms Native1649Join.exact_excluded_address_count
