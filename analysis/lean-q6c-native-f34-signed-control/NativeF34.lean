import CommonStockRecovery
import NativeF34Data

namespace NativeF34

open NativeF34Data SignedStockWindow CommonStockRecovery
set_option maxHeartbeats 2000000
set_option maxRecDepth 2048
set_option exponentiation.threshold 100000

def H : Int := F*G
def P : Int := H*H
def Q : Int := (3:Int)^246
def Q0 : Int := sigma-L0*L0
def Q1 : Int := sigma-L1*L1
def W : Int := Q1-Q0
def bad : Int := P-V
def k : Int := 23229617
def e : Int := N/k

theorem source_encodings :
    g = (3:Int)^22610 ∧ B = (3:Int)^92378 ∧
    2*A = B-g ∧ 2*S = B+g ∧ sigma = 26*(U-B) ∧ U%(2^32) = 1694572635 ∧
    F > 0 ∧ G > 0 ∧ S = H*(g*N) ∧ Int.gcd F G = 1 ∧
    Int.gcd H (g*N) = 1 ∧ Int.gcd 13 H = 1 := by
  unfold H
  decide

theorem official_factor_form :
    d = (3:Int)^17893*F*e ∧ t = (3:Int)^4717*G*k ∧ e*k = N ∧
    d > 0 ∧ t > 0 ∧ T = t-13*d ∧ V = t+13*d := by
  unfold e k
  decide

theorem physical_endpoints :
    L0 ≤ L1 ∧ L1 < 0 ∧ 0 < Q0 ∧ Q0 ≤ Q1 ∧
    0 < V0 ∧ (V0-1)*(V0-1) < Q0+52*S ∧ Q0+52*S ≤ V0*V0 ∧
    V1*V1 ≤ Q1+52*S ∧ Q1+52*S < (V1+1)*(V1+1) := by
  unfold Q0 Q1
  decide

theorem physical_v_iff {v : Int} (hn : 0 ≤ v) :
    (V0 ≤ v ∧ v ≤ V1) ↔ (Q0+52*S ≤ v*v ∧ v*v ≤ Q1+52*S) := by
  obtain ⟨_,_,_,_,hPos,hPrev,hLow,hHigh,hNext⟩ := physical_endpoints
  constructor
  · rintro ⟨hl,hu⟩
    exact ⟨Int.le_trans hLow (Int.mul_self_le_mul_self (Int.le_of_lt hPos) hl),
      Int.le_trans (Int.mul_self_le_mul_self hn hu) hHigh⟩
  · rintro ⟨hl,hu⟩
    constructor
    · by_cases he : V0 ≤ v
      · exact he
      · have h := Int.mul_self_le_mul_self hn (by omega : v ≤ V0-1)
        omega
    · by_cases he : v ≤ V1
      · exact he
      · have hV1 : 0 ≤ V1 := by decide
        have ht := Int.mul_self_le_mul_self (by omega : 0 ≤ V1+1) (by omega : V1+1 ≤ v)
        omega

private def belowT (rad z : Int) : Prop :=
  0 < z ∧ (z*z-13*S < 0 ∨ (z*z-13*S)*(z*z-13*S) ≤ rad*z*z)

theorem t_endpoint_brackets :
    belowT Q0 (t0-1) ∧ ¬belowT Q0 t0 ∧ belowT Q1 t1 ∧ ¬belowT Q1 (t1+1) := by
  unfold belowT Q0 Q1
  decide

theorem original_window :
    0 < T ∧ T < V ∧ Q0 ≤ T*T ∧ T*T ≤ Q1 ∧
    V0 ≤ V ∧ V ≤ V1 ∧ t0 ≤ t ∧ t ≤ t1 := by
  unfold Q0 Q1
  decide

theorem width_and_spacing : P*(3:Int)^245 ≤ W ∧ W < P*Q ∧ 2*V1 < P := by
  unfold W Q0 Q1 P Q H
  decide

theorem literal_inverse : (F*F ∣ T*i-1) ∧ (G*G ∣ T*i-1) := by decide

theorem signed_f34 : StockSigns F G T S i V := by
  unfold StockSigns center
  decide

theorem exact_f34_lifts (v : Int) :
    (V0 ≤ v ∧ v ≤ V1 ∧ StockSigns F G T S i v) ↔ v = V := by
  have hclip : ClippedCRT.clip V (stockPeriod F G) (ClippedCRT.lowIndex 0 1 V0)
      (ClippedCRT.highIndex 0 1 V1) = [V] := by unfold stockPeriod; decide
  have h := all_scaled_lifts (c := 1) (rawLo := V0) (rawHi := V1) (v := v)
    (by decide) (by unfold stockPeriod; decide) signed_f34
  simpa only [hclip,List.mem_singleton,Int.one_mul] using h.symm

theorem depth_and_orientation :
    ExactPower 3 4717 T ∧ Strong .plus 4718 V T ∧ ¬Strong .minus 4718 V T ∧
    ExactPower 3 4717 t := by
  refine ⟨⟨traceUnit,by decide,by decide⟩,?_,?_,⟨G*k,by unfold k; decide,by unfold k; decide⟩⟩
  · unfold Strong near
    decide
  · unfold Strong near
    decide

theorem weak_f34 : Weak .plus 4717 V T :=
  weak_depth depth_and_orientation.1 (by decide) depth_and_orientation.2.1

private theorem modulusP : stockPeriod F G = P :=
  stock_period_sq (by decide) (by decide) (by decide)

private theorem modulusLCM : (Int.lcm P Q : Int) = P*Q := by
  have h : Int.gcd P Q = 1 := by unfold P Q H; decide
  have hP : 0 ≤ P := by unfold P H; decide
  have hQ : 0 ≤ Q := by unfold Q; decide
  have hh := congrArg (fun n : Nat => (n : Int)) (Int.gcd_mul_lcm P Q)
  simpa only [h,Nat.one_mul,Int.natCast_mul,Int.natAbs_of_nonneg hP,Int.natAbs_of_nonneg hQ] using hh

theorem recovered_original_allocation :
    ∃ d' t' : Int, 0 < d' ∧ 0 < t' ∧ T = t'-13*d' ∧ V = t'+13*d' ∧
      d'*t' = S ∧ d' = d ∧ t' = t ∧ (Int.gcd d' H : Int) = F ∧ (Int.gcd t' H : Int) = G ∧
      commonStock d' t' H = 1 ∧ t0 ≤ t' ∧ t' ≤ t1 := by
  have hP : P ∣ residual T V S := modulusP ▸
    stock_residual (by decide) (by decide) literal_inverse.1 literal_inverse.2 signed_f34
  have hDepth := branch_power depth_and_orientation.1 (by decide) depth_and_orientation.2.1
  have hQ : Q ∣ residual T V S := by
    apply Int.dvd_sub _ (by unfold Q; decide)
    exact Int.dvd_trans (by unfold Q; decide) hDepth
  have hVBounds := (physical_v_iff (v := V) (by decide)).mp
    ⟨original_window.2.2.2.2.1, original_window.2.2.2.2.2.1⟩
  obtain ⟨hlow,hhigh⟩ := physical_error_bounds original_window.2.2.1
    original_window.2.2.2.1 hVBounds.1 hVBounds.2
  obtain ⟨d',t',hd',ht',hT',hV',hS',hc⟩ :=
    bounded_recovery (W := W) (H := H) (N := g*N) hP hQ hlow hhigh
      (modulusLCM ▸ width_and_spacing.2.1) original_window.1 original_window.2.1
      (by decide) (by decide) (by unfold H; decide) (by unfold H; decide)
      (by unfold H; decide) (by unfold H; decide)
  have hT : T = t-13*d := by decide
  have hV : V = t+13*d := by decide
  have hd : d' = d := by omega
  have ht : t' = t := by omega
  have hunit : (Int.gcd (T*T) H : Int) = 1 := by unfold H; decide
  have hc' : commonStock d' t' H * commonStock d' t' H = 1 := hc.symm.trans hunit
  have hnonneg : 0 ≤ commonStock d' t' H := Int.natCast_nonneg _
  have hcOne : commonStock d' t' H = 1 := by
    apply Int.dvd_antisymm hnonneg (by decide)
    · have hdiv : commonStock d' t' H ∣ commonStock d' t' H * commonStock d' t' H :=
        Int.dvd_mul_left _ _
      rwa [hc'] at hdiv
    · exact Int.one_dvd _
  exact ⟨d',t',hd',ht',hT',hV',hS',hd,ht,hd ▸ (by unfold H; decide),ht ▸ (by unfold H; decide),hcOne,
    ht ▸ original_window.2.2.2.2.2.2.1,ht ▸ original_window.2.2.2.2.2.2.2⟩

theorem swapped_root : StockSigns G F T S i bad ∧ 0 < bad ∧ bad < P ∧ V1 < bad := by
  unfold StockSigns center bad P H
  decide

private theorem swapped_clipping :
    ClippedCRT.clip bad (stockPeriod G F)
      (ClippedCRT.lowIndex 0 1 V0) (ClippedCRT.highIndex 0 1 V1) = [] := by
  unfold bad P H stockPeriod
  decide

theorem swapped_all_lifts_excluded (v : Int) (hl : V0 ≤ v) (hu : v ≤ V1)
    (hs : StockSigns G F T S i v) : False := by
  have h := (all_scaled_lifts (c := 1) (by decide)
    (by unfold stockPeriod; decide) swapped_root.1).mpr
      ⟨by simpa using hl,by simpa using hu,hs⟩
  rw [swapped_clipping] at h
  exact List.not_mem_nil h

private theorem mod31_two_nonresidues (z : Int) :
    (z*z)%31 ≠ 11 ∧ (z*z)%31 ≠ 29 := by
  have finite : ∀ v : Fin 31, ((v.val : Int)*(v.val : Int))%31 ≠ 11 ∧
      ((v.val : Int)*(v.val : Int))%31 ≠ 29 := by decide
  have hl : 0 ≤ z%31 := Int.emod_nonneg _ (by decide)
  have hu : z%31 < 31 := Int.emod_lt_of_pos _ (by decide)
  let v : Fin 31 := ⟨(z%31).toNat,by omega⟩
  have hv : (v.val : Int) = z%31 := by
    change ((z%31).toNat : Int) = z%31
    omega
  simpa only [hv,← Int.mul_emod] using finite v

theorem original_square_obstructions :
    ((sigma-T*T)%31 = 11 ∧ (sigma-T*T+52*A)%31 = 29) ∧
    (¬ ∃ L : Int, L*L = sigma-T*T) ∧
    (¬ ∃ M_A : Int, M_A*M_A = sigma-T*T+52*A) := by
  have hr : (sigma-T*T)%31 = 11 := by decide
  have hs : (sigma-T*T+52*A)%31 = 29 := by decide
  refine ⟨⟨hr,hs⟩,?_,?_⟩
  · rintro ⟨L,hL⟩
    exact (mod31_two_nonresidues L).1 (hL ▸ hr)
  · rintro ⟨M_A,hM⟩
    exact (mod31_two_nonresidues M_A).2 (hM ▸ hs)

end NativeF34

#print axioms NativeF34.source_encodings
#print axioms NativeF34.official_factor_form
#print axioms NativeF34.physical_endpoints
#print axioms NativeF34.original_window
#print axioms NativeF34.width_and_spacing
#print axioms NativeF34.signed_f34
#print axioms NativeF34.depth_and_orientation
#print axioms NativeF34.recovered_original_allocation
#print axioms NativeF34.swapped_all_lifts_excluded
#print axioms NativeF34.original_square_obstructions
#print axioms NativeF34.t_endpoint_brackets
#print axioms NativeF34.exact_f34_lifts
#print axioms NativeF34.swapped_root
#print axioms NativeF34.weak_f34
#print axioms NativeF34.physical_v_iff
#print axioms NativeF34.literal_inverse
