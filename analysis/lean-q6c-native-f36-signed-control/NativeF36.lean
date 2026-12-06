import SignedStockWindow
import NativeF34Data
import NativeF36Data

namespace TernaryWindow

open SignedStockWindow

theorem scaled_strong_iff (sg : Branch) (δ s : Nat) (z w : Int) :
    Strong sg (δ+s) ((3:Int)^δ*z) ((3:Int)^δ*w) ↔ Strong sg s z w := by
  have hf : near sg ((3:Int)^δ*z) ((3:Int)^δ*w) = (3:Int)^δ * near sg z w := by
    cases sg <;> simp only [near] <;> grind
  have hp : (3:Int)^δ ≠ 0 := Int.ne_of_gt (Int.pow_pos (by decide : 0 < (3:Int)))
  unfold Strong
  rw [Int.pow_add,hf]
  exact ⟨Int.dvd_of_mul_dvd_mul_left hp,Int.mul_dvd_mul (Int.dvd_refl _)⟩

/-- This direction accounts for all raw addresses, including those that
could otherwise disappear during the change to divided coordinates. -/
theorem strong_has_scaled {sg : Branch} {δ s : Nat} {V T w : Int}
    (hT : T = (3:Int)^δ*w) (h : Strong sg (δ+s) V T) :
    ∃ z : Int, V = (3:Int)^δ*z ∧ Strong sg s z w := by
  have hdepth : (3:Int)^δ ∣ near sg V T := by
    apply Int.dvd_trans _ h
    rw [Int.pow_add]
    exact Int.dvd_mul_right _ _
  have htrace : (3:Int)^δ ∣ T := ⟨w,hT⟩
  have hV : (3:Int)^δ ∣ V := by
    cases sg with
    | plus =>
      change (3:Int)^δ ∣ V-T at hdepth
      simpa only [show V-T+T = V by omega] using Int.dvd_add hdepth htrace
    | minus =>
      change (3:Int)^δ ∣ V+T at hdepth
      simpa only [show V+T-T = V by omega] using Int.dvd_sub hdepth htrace
  obtain ⟨z,hz⟩ := hV
  exact ⟨z,hz,(scaled_strong_iff sg δ s z w).mp (by simpa only [← hz,← hT] using h)⟩

theorem scaled_stock_iff {J K T S i c z w : Int}
    (hunit : Int.gcd (stockPeriod J K) c = 1)
    (hroot : StockSigns J K T S i (c*w)) :
    StockSigns J K T S i (c*z) ↔ stockPeriod J K ∣ z-w := by
  have hk : K*K ∣ c*w-(-center T S i) := by
    simpa only [Int.sub_eq_add_neg,Int.neg_neg] using hroot.2
  have h := ClippedCRT.congruences_iff (x := c*z) hroot.1 hk
  have he : StockSigns J K T S i (c*z) ↔ stockPeriod J K ∣ c*z-c*w := by
    simpa only [StockSigns,stockPeriod,Int.sub_eq_add_neg,Int.neg_neg] using h
  rw [he,← Int.mul_sub]
  have hh := Int.dvd_gcd_mul_iff_dvd_mul (k := stockPeriod J K) (n := c) (m := z-w)
  rw [hunit,Int.natCast_one,Int.one_mul] at hh
  exact hh.symm

def phase (sg : Branch) (w : Int) : Int :=
  match sg with
  | .plus => w
  | .minus => -w

theorem first_digit (sg : Branch) (z w : Int) :
    Strong sg 1 z w ↔ (3:Int) ∣ z-phase sg w := by
  cases sg <;> simp only [Strong,near,phase,Int.pow_one,Int.sub_eq_add_neg,Int.neg_neg]

end TernaryWindow

namespace NativeF36

open NativeF34Data (F G N A S sigma L0 L1 V0 V1 t0 t1)
open NativeF36Data SignedStockWindow TernaryWindow

set_option maxHeartbeats 2000000
set_option maxRecDepth 2048
set_option exponentiation.threshold 100000

def H : Int := F*G
def P : Int := H*H
def scale : Int := (3:Int)^4701
def e : Int := 26226987237313
def k : Int := N/e
def d : Int := scale*G*e
def t : Int := (3:Int)^17909*F*k
def T : Int := t-13*d
def tq : Int := T/scale
def vq : Int := rawV/scale
def period : Int := Int.lcm P 3

theorem original_f36 :
    0 < d ∧ 0 < t ∧ 0 < T ∧ t+13*d = rawV ∧
    d*t = S ∧ e*k = N ∧ Int.gcd d H = G ∧ Int.gcd t H = F ∧
    t0 ≤ t ∧ t ≤ t1 ∧ L0 ≤ L1 ∧ L1 < 0 := by
  unfold H d t T k e scale
  decide

theorem stamped_raw_endpoints :
    0 < V0 ∧ (V0-1)*(V0-1) < sigma-L0*L0+52*S ∧
    sigma-L0*L0+52*S ≤ V0*V0 ∧
    V1*V1 ≤ sigma-L1*L1+52*S ∧
    sigma-L1*L1+52*S < (V1+1)*(V1+1) := by decide

theorem reduced_endpoints :
    scale*(reducedLo-1) < V0 ∧ V0 ≤ scale*reducedLo ∧
    scale*reducedHi ≤ V1 ∧ V1 < scale*(reducedHi+1) ∧
    reducedLo = ClippedCRT.lowIndex 0 scale V0 ∧
    reducedHi = ClippedCRT.highIndex 0 scale V1 := by
  unfold scale
  decide

theorem reduced_window_iff (z : Int) :
    (reducedLo ≤ z ∧ z ≤ reducedHi) ↔ V0 ≤ scale*z ∧ scale*z ≤ V1 := by
  rw [reduced_endpoints.2.2.2.2.1,reduced_endpoints.2.2.2.2.2]
  simpa only [Int.zero_add] using
    ClippedCRT.signed_clip_iff (r := 0) (d := scale) (lo := V0) (hi := V1) (j := z)
      (by unfold scale; decide)

theorem common_ternary_coordinates :
    T = scale*tq ∧ rawV = scale*vq ∧ tq%3 = 2 ∧ vq%3 = 1 ∧
    ExactPower 3 4701 T := by
  have ht : T = scale*tq := by unfold T t d tq k e scale; decide
  refine ⟨ht,?_,?_,?_,⟨tq,ht,?_⟩⟩
  · unfold vq scale
    decide
  · unfold tq T t d k e scale
    decide
  · unfold vq scale
    decide
  · unfold tq T t d k e scale
    decide

theorem literal_inverse :
    P ∣ T*inverse-1 ∧ 0 ≤ inverse ∧ inverse < P ∧ Int.gcd T H = 1 := by
  unfold P H T t d k e scale
  decide

theorem exact_factor_depths : ExactPower 3 4701 d ∧ ExactPower 3 17909 t := by
  refine ⟨⟨G*e,?_,?_⟩,⟨F*k,?_,?_⟩⟩
  · unfold d scale
    ac_rfl
  · unfold e
    decide
  · unfold t
    ac_rfl
  · unfold k e
    decide

theorem signed_f36 :
    StockSigns G F T S inverse rawV ∧
    Strong .minus 4702 rawV T ∧ Weak .minus 4701 rawV T ∧
    ¬ Strong .plus 4702 rawV T := by
  have hm : Strong .minus 4702 rawV T := by
    unfold Strong near T t d k e scale
    decide
  refine ⟨?_,hm,weak_depth common_ternary_coordinates.2.2.2.2 (by decide) hm,?_⟩
  · unfold StockSigns center T t d k e scale
    decide
  · unfold Strong near T t d k e scale
    decide

theorem stock_and_ternary_periods :
    stockPeriod G F = P ∧ stockPeriod F G = P ∧ Int.gcd P scale = 1 ∧ period = 3*P := by
  unfold stockPeriod P H scale period
  decide

def reducedLifts (r : Int) : List Int := ClippedCRT.clip r period reducedLo reducedHi

/-- One checked reduced CRT representative describes every lift in the
original physical window after the exact ternary change of coordinates. -/
theorem reduced_signed_lifts {J K z stockRoot joinedRoot : Int} {sg : Branch}
    (hP : stockPeriod J K = P)
    (hstock : StockSigns J K T S inverse (scale*stockRoot))
    (hrStock : P ∣ joinedRoot-stockRoot) (hrSign : Strong sg 1 joinedRoot tq) :
    z ∈ reducedLifts joinedRoot ↔
      V0 ≤ scale*z ∧ scale*z ≤ V1 ∧ StockSigns J K T S inverse (scale*z) ∧
        Strong sg 4702 (scale*z) T := by
  have hUnit : Int.gcd (stockPeriod J K) scale = 1 := hP ▸ stock_and_ternary_periods.2.2.1
  have hStock := scaled_stock_iff (z := z) hUnit hstock
  rw [hP] at hStock
  have hT := common_ternary_coordinates.1
  have hstrong : Strong sg 4702 (scale*z) T ↔ Strong sg 1 z tq := by
    rw [hT]
    exact scaled_strong_iff sg 4701 1 z tq
  have hj := ClippedCRT.congruences_iff (x := z) hrStock ((first_digit sg _ _).mp hrSign)
  rw [← first_digit] at hj
  change (P ∣ z-stockRoot ∧ Strong sg 1 z tq) ↔ period ∣ z-joinedRoot at hj
  have hPeriod : 0 < period := by unfold period P H; decide
  rw [reducedLifts,ClippedCRT.mem_clip_iff hPeriod,← and_assoc,reduced_window_iff,← hj,
    ← hStock,← hstrong]
  exact and_assoc

theorem raw_swapped_root :
    StockSigns F G T S inverse (P-rawV) ∧ V1 < P-rawV ∧ ¬ (3:Int) ∣ P-rawV := by
  unfold StockSigns center P H T t d k e scale
  decide

theorem reduced_swapped_root :
    StockSigns F G T S inverse (scale*(P-vq)) ∧ reducedHi < P-vq := by
  unfold StockSigns center P H vq T t d k e scale
  decide

theorem canonical_representatives :
    0 ≤ vq ∧ vq < period ∧ 0 ≤ vq+P ∧ vq+P < period ∧
    0 ≤ 3*P-vq ∧ 3*P-vq < period := by
  unfold period P H vq scale
  decide

theorem computed_signed_classes :
    reducedLifts vq = [vq] ∧ reducedLifts (vq+P) = [] ∧
    reducedLifts (3*P-vq) = [] := by
  unfold reducedLifts period P H vq scale
  decide

theorem reduced_f36_minus (z : Int) :
    (V0 ≤ scale*z ∧ scale*z ≤ V1 ∧ StockSigns G F T S inverse (scale*z) ∧
      Strong .minus 4702 (scale*z) T) ↔ z = vq := by
  have hStock : StockSigns G F T S inverse (scale*vq) :=
    common_ternary_coordinates.2.1 ▸ signed_f36.1
  have h := reduced_signed_lifts (z := z) stock_and_ternary_periods.1 hStock
    (by unfold P H vq scale; decide)
    (by unfold Strong near tq vq T t d k e scale; decide : Strong .minus 1 vq tq)
  simpa only [computed_signed_classes.1,List.mem_singleton] using h.symm

theorem raw_f36_minus (v : Int) :
    (V0 ≤ v ∧ v ≤ V1 ∧ StockSigns G F T S inverse v ∧ Strong .minus 4702 v T) ↔
      v = rawV := by
  constructor
  · rintro ⟨hl,hu,hs,ht⟩
    obtain ⟨z,hz,_⟩ := strong_has_scaled (δ := 4701) (s := 1) common_ternary_coordinates.1 ht
    rw [hz] at hl hu hs ht
    have he := (reduced_f36_minus z).mp ⟨hl,hu,hs,ht⟩
    exact hz.trans ((congrArg (scale* ·) he).trans common_ternary_coordinates.2.1.symm)
  · intro hv
    rw [hv,common_ternary_coordinates.2.1]
    exact (reduced_f36_minus vq).mpr rfl

theorem raw_f36_wrong_sign (v : Int)
    (hl : V0 ≤ v) (hu : v ≤ V1) (hs : StockSigns G F T S inverse v)
    (ht : Strong .plus 4702 v T) : False := by
  obtain ⟨z,hz,_⟩ := strong_has_scaled (δ := 4701) (s := 1) common_ternary_coordinates.1 ht
  rw [hz] at hl hu hs ht
  have hStock : StockSigns G F T S inverse (scale*vq) :=
    common_ternary_coordinates.2.1 ▸ signed_f36.1
  have h := (reduced_signed_lifts (z := z) (joinedRoot := vq+P)
    stock_and_ternary_periods.1 hStock (by unfold P H vq scale; decide)
    (by unfold Strong near P H tq vq T t d k e scale; decide : Strong .plus 1 (vq+P) tq)).mpr
      ⟨hl,hu,hs,ht⟩
  rw [computed_signed_classes.2.1] at h
  exact List.not_mem_nil h

theorem raw_f34_swapped_sign (v : Int)
    (hl : V0 ≤ v) (hu : v ≤ V1) (hs : StockSigns F G T S inverse v)
    (ht : Strong .plus 4702 v T) : False := by
  obtain ⟨z,hz,_⟩ := strong_has_scaled (δ := 4701) (s := 1) common_ternary_coordinates.1 ht
  rw [hz] at hl hu hs ht
  have h := (reduced_signed_lifts (z := z) (joinedRoot := 3*P-vq)
    stock_and_ternary_periods.2.1 reduced_swapped_root.1 (by unfold P H vq scale; decide)
    (by unfold Strong near P H tq vq T t d k e scale; decide : Strong .plus 1 (3*P-vq) tq)).mpr
      ⟨hl,hu,hs,ht⟩
  rw [computed_signed_classes.2.2] at h
  exact List.not_mem_nil h

private theorem mod37_not_square (z : Int) : (z*z)%37 ≠ 8 := by
  have finite : ∀ v : Fin 37, ((v.val : Int)*(v.val : Int))%37 ≠ 8 := by decide
  have hl : 0 ≤ z%37 := Int.emod_nonneg _ (by decide)
  have hu : z%37 < 37 := Int.emod_lt_of_pos _ (by decide)
  let v : Fin 37 := ⟨(z%37).toNat,by omega⟩
  have hv : (v.val : Int) = z%37 := by
    change ((z%37).toNat : Int) = z%37
    omega
  simpa only [hv,← Int.mul_emod] using finite v

theorem original_square_obstructions :
    (sigma-T*T)%37 = 8 ∧ (sigma-T*T+52*A)%37 = 8 ∧
    (¬ ∃ L : Int, L*L = sigma-T*T) ∧ (¬ ∃ M : Int, M*M = sigma-T*T+52*A) := by
  have hL : (sigma-T*T)%37 = 8 := by unfold T t d k e scale; decide
  have hM : (sigma-T*T+52*A)%37 = 8 := by unfold T t d k e scale; decide
  refine ⟨hL,hM,?_,?_⟩
  · rintro ⟨L,h⟩
    exact mod37_not_square L (h ▸ hL)
  · rintro ⟨M,h⟩
    exact mod37_not_square M (h ▸ hM)

end NativeF36

#print axioms TernaryWindow.scaled_strong_iff
#print axioms TernaryWindow.strong_has_scaled
#print axioms TernaryWindow.scaled_stock_iff
#print axioms TernaryWindow.first_digit
#print axioms NativeF36.original_f36
#print axioms NativeF36.stamped_raw_endpoints
#print axioms NativeF36.reduced_endpoints
#print axioms NativeF36.reduced_window_iff
#print axioms NativeF36.common_ternary_coordinates
#print axioms NativeF36.signed_f36
#print axioms NativeF36.stock_and_ternary_periods
#print axioms NativeF36.reduced_signed_lifts
#print axioms NativeF36.raw_swapped_root
#print axioms NativeF36.reduced_swapped_root
#print axioms NativeF36.computed_signed_classes
#print axioms NativeF36.reduced_f36_minus
#print axioms NativeF36.raw_f36_minus
#print axioms NativeF36.raw_f36_wrong_sign
#print axioms NativeF36.raw_f34_swapped_sign
#print axioms NativeF36.original_square_obstructions
#print axioms NativeF36.canonical_representatives
#print axioms NativeF36.literal_inverse
#print axioms NativeF36.exact_factor_depths
