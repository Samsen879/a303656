import ClippedCRT

namespace SignedStockWindow

def ExactPower (p : Int) (a : Nat) (n : Int) : Prop :=
  ∃ u : Int, n = p^a*u ∧ ¬p ∣ u

/-- For exact local depths a and b, the common power is p^min(a,b).
Peeling it from both factors subtracts both copies from the stock exponent. -/
theorem peel_prime_power {p d t : Int} {a b : Nat}
    (ha : ExactPower p a d) (hb : ExactPower p b t) :
    let m := min a b
    ∃ d₁ t₁ : Int,
      d = p^m*d₁ ∧ t = p^m*t₁ ∧
      ExactPower p (a-m) d₁ ∧ ExactPower p (b-m) t₁ ∧
      p^(a+b) = (p^m*p^m)*(p^(a-m)*p^(b-m)) ∧ (a-m = 0 ∨ b-m = 0) := by
  dsimp
  let m := min a b
  have hma : m ≤ a := by simpa [m] using Nat.min_le_left a b
  have hmb : m ≤ b := by simpa [m] using Nat.min_le_right a b
  obtain ⟨u,hu,hnu⟩ := ha
  obtain ⟨v,hv,hnv⟩ := hb
  have hpA : p^a = p^m*p^(a-m) := by rw [← Int.pow_add]; congr 1; omega
  have hpB : p^b = p^m*p^(b-m) := by rw [← Int.pow_add]; congr 1; omega
  refine ⟨p^(a-m)*u,p^(b-m)*v,?_,?_,⟨u,rfl,hnu⟩,⟨v,rfl,hnv⟩,?_,?_⟩
  · rw [hu,hpA,Int.mul_assoc]
  · rw [hv,hpB,Int.mul_assoc]
  · rw [Int.pow_add,hpA,hpB]
    ac_rfl
  · by_cases h : a ≤ b
    · left; simp [Nat.min_eq_left h]
    · right; simp [Nat.min_eq_right (by omega : b ≤ a)]

theorem peel_form {c d t d₁ t₁ : Int} (hd : d = c*d₁) (ht : t = c*t₁) :
    d*t = (c*c)*(d₁*t₁) ∧
    t-13*d = c*(t₁-13*d₁) ∧ t+13*d = c*(t₁+13*d₁) := by
  rw [hd,ht]
  grind

theorem peeled_trace_gcd {c T T₁ H H₁ : Int}
    (hc : 0 < c) (ht : T = c*T₁) (hh : H = (c*c)*H₁)
    (hunit : Int.gcd T₁ H₁ = 1) : (Int.gcd (T*T) H : Int) = c*c := by
  have hsq : Int.gcd (T₁*T₁) H₁ = 1 := by
    simpa [Int.pow_succ] using (Int.gcd_pow_left_of_gcd_eq_one (k := 2) hunit)
  rw [ht,hh,show c*T₁*(c*T₁) = (c*c)*(T₁*T₁) by ac_rfl,
    Int.gcd_mul_left,hsq,Nat.mul_one,
    Int.natAbs_of_nonneg (Int.mul_nonneg (Int.le_of_lt hc) (Int.le_of_lt hc))]

def center (T S i : Int) : Int := T+26*S*i
def residual (T V S : Int) : Int := V*V-T*T-52*S

def StockSigns (J K T S i V : Int) : Prop :=
  (J*J) ∣ V-center T S i ∧ (K*K) ∣ V+center T S i

def stockPeriod (J K : Int) : Int := (Int.lcm (J*J) (K*K) : Int)

theorem stock_period_sq {J K : Int} (hJ : 0 ≤ J) (hK : 0 ≤ K)
    (hc : Int.gcd J K = 1) : stockPeriod J K = (J*K)*(J*K) := by
  have hsq : Int.gcd (J*J) (K*K) = 1 := by
    simpa [Int.pow_succ] using
      (Int.gcd_pow_left_of_gcd_eq_one (k := 2) (Int.gcd_pow_right_of_gcd_eq_one (k := 2) hc))
  have h := congrArg (fun n : Nat => (n : Int)) (Int.gcd_mul_lcm (J*J) (K*K))
  simp only [hsq,Nat.one_mul,Int.natCast_mul,Int.natAbs_of_nonneg (Int.mul_nonneg hJ hJ),
    Int.natAbs_of_nonneg (Int.mul_nonneg hK hK)] at h
  simpa [stockPeriod,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] using h

theorem stock_root_exists {J K T S i : Int} (hc : Int.gcd J K = 1) :
    ∃ root, StockSigns J K T S i root := by
  have hsq : Int.gcd (J*J) (K*K) = 1 := by
    simpa [Int.pow_succ] using
      (Int.gcd_pow_left_of_gcd_eq_one (k := 2) (Int.gcd_pow_right_of_gcd_eq_one (k := 2) hc))
  have h := (ClippedCRT.compatible_iff (center T S i) (-center T S i) (J*J) (K*K)).2
    (by rw [hsq,Int.natCast_one]; exact Int.one_dvd _)
  simpa only [StockSigns,Int.sub_eq_add_neg,Int.neg_neg] using h

/-- Forward signed square-modulus CRT. The inverse is supplied by
actual modular congruences on the two square moduli. -/
theorem stock_forward {J K d t i : Int}
    (hd : J ∣ d) (ht : K ∣ t)
    (hiJ : (J*J) ∣ (t-13*d)*i-1) (hiK : (K*K) ∣ (t-13*d)*i-1) :
    StockSigns J K (t-13*d) (d*t) i (t+13*d) := by
  let T := t-13*d
  let V := t+13*d
  let S := d*t
  have h1 : (J*J) ∣ T*(V-T)-26*S := by
    rw [show T*(V-T)-26*S = -338*(d*d) by dsimp [T,V,S]; grind]
    exact Int.dvd_mul_of_dvd_right (Int.mul_dvd_mul hd hd)
  have h2 : (K*K) ∣ T*(V+T)+26*S := by
    rw [show T*(V+T)+26*S = 2*(t*t) by dsimp [T,V,S]; grind]
    exact Int.dvd_mul_of_dvd_right (Int.mul_dvd_mul ht ht)
  change StockSigns J K T S i V
  constructor
  · rw [show V-center T S i = i*(T*(V-T)-26*S) - (T*i-1)*(V-T) by unfold center; grind]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_right h1) (Int.dvd_mul_of_dvd_left hiJ)
  · rw [show V+center T S i = i*(T*(V+T)+26*S) - (T*i-1)*(V+T) by unfold center; grind]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_right h2) (Int.dvd_mul_of_dvd_left hiK)

/-- Both directions of the normalized physical window. No restriction
to the least representative is made. -/
theorem all_scaled_lifts {J K T S i root c rawLo rawHi v : Int}
    (hc : 0 < c) (hp : 0 < stockPeriod J K)
    (hroot : StockSigns J K T S i root) :
    v ∈ ClippedCRT.clip root (stockPeriod J K)
      (ClippedCRT.lowIndex 0 c rawLo) (ClippedCRT.highIndex 0 c rawHi) ↔
    rawLo ≤ c*v ∧ c*v ≤ rawHi ∧ StockSigns J K T S i v := by
  have hw := ClippedCRT.signed_clip_iff (r := 0) (d := c) (lo := rawLo)
    (hi := rawHi) (j := v) hc
  simp only [Int.zero_add] at hw
  have hk : (K*K) ∣ root-(-center T S i) := by simpa only [Int.sub_eq_add_neg,Int.neg_neg] using hroot.2
  have hj := ClippedCRT.congruences_iff (x := v) hroot.1 hk
  have hsigns : StockSigns J K T S i v ↔ stockPeriod J K ∣ v-root := by
    simpa only [StockSigns,stockPeriod,Int.sub_eq_add_neg,Int.neg_neg] using hj
  rw [ClippedCRT.mem_clip_iff hp,← and_assoc,hw,← hsigns]
  exact and_assoc

theorem all_scaled_lifts_nodup {J K root c rawLo rawHi : Int} (hp : 0 < stockPeriod J K) :
    (ClippedCRT.clip root (stockPeriod J K)
      (ClippedCRT.lowIndex 0 c rawLo) (ClippedCRT.highIndex 0 c rawHi)).Nodup :=
  ClippedCRT.clip_nodup hp

inductive Branch
  | plus
  | minus
  deriving DecidableEq

def near (sign : Branch) (V T : Int) : Int :=
  match sign with
  | .plus => V-T
  | .minus => V+T

def far (sign : Branch) (V T : Int) : Int :=
  match sign with
  | .plus => V+T
  | .minus => V-T

def Strong (sign : Branch) (s : Nat) (V T : Int) : Prop :=
  (3:Int)^s ∣ near sign V T

def Weak (sign : Branch) (δ : Nat) (V T : Int) : Prop :=
  ExactPower 3 δ (far sign V T)

theorem strong_of_factor {d t : Int} {s : Nat} (sg : Branch)
    (h : (3:Int)^s ∣ match sg with | .plus => d | .minus => t) :
    Strong sg s (t+13*d) (t-13*d) := by
  cases sg with
  | plus =>
    unfold Strong near
    rw [show t+13*d-(t-13*d) = 26*d by omega]
    exact Int.dvd_mul_of_dvd_right h
  | minus =>
    unfold Strong near
    rw [show t+13*d+(t-13*d) = 2*t by omega]
    exact Int.dvd_mul_of_dvd_right h

private theorem weak_plus {δ s : Nat} {V T : Int}
    (hδ : ExactPower 3 δ T) (hs : δ < s) (hdeep : (3:Int)^s ∣ V-T) :
    ExactPower 3 δ (V+T) := by
  obtain ⟨u,hu,hnu⟩ := hδ
  obtain ⟨k,hk⟩ := hdeep
  have hp : (3:Int)^s = (3:Int)^δ*(3:Int)^(s-δ) := by
    rw [← Int.pow_add]
    congr 1
    omega
  have hd : (3:Int) ∣ (3:Int)^(s-δ)*k := by
    rw [show s-δ = (s-δ-1)+1 by omega,Int.pow_succ']
    exact Int.dvd_mul_of_dvd_left (Int.dvd_mul_right _ _)
  have hn : ¬ (3:Int) ∣ 2*u := by
    rw [Int.dvd_iff_emod_eq_zero] at hnu ⊢
    omega
  refine ⟨(3:Int)^(s-δ)*k+2*u,?_,?_⟩
  · rw [hp] at hk
    grind
  · intro h
    have hh := Int.dvd_sub h hd
    rw [show (3:Int)^(s-δ)*k+2*u-(3:Int)^(s-δ)*k = 2*u by omega] at hh
    exact hn hh

/-- Deep agreement on the chosen sign fixes the opposite factor at
the exact shallow depth. This requires s > δ. -/
theorem weak_depth {sign : Branch} {δ s : Nat} {V T : Int}
    (hδ : ExactPower 3 δ T) (hs : δ < s) (hdeep : Strong sign s V T) :
    Weak sign δ V T := by
  cases sign with
  | plus => exact weak_plus hδ hs hdeep
  | minus =>
    obtain ⟨u,hu,hnu⟩ := hδ
    have hn : ExactPower 3 δ (-T) := ⟨-u,by rw [hu,Int.mul_neg],by simpa using hnu⟩
    have hdp : (3:Int)^s ∣ V-(-T) := by
      simpa only [Strong,near,Int.sub_eq_add_neg,Int.neg_neg] using hdeep
    change ExactPower 3 δ (V-T)
    simpa only [← Int.sub_eq_add_neg] using weak_plus hn hs hdp

theorem branch_power {sign : Branch} {δ s : Nat} {V T : Int}
    (hδ : ExactPower 3 δ T) (hs : δ < s) (hdeep : Strong sign s V T) :
    (3:Int)^(s+δ) ∣ V*V-T*T := by
  obtain ⟨u,hu,_⟩ := weak_depth hδ hs hdeep
  have hw : (3:Int)^δ ∣ far sign V T := ⟨u,hu⟩
  rw [Int.pow_add]
  have h := Int.mul_dvd_mul hdeep hw
  have hprod : near sign V T * far sign V T = V*V-T*T := by
    cases sign <;> simp only [near,far] <;> grind
  exact hprod ▸ h

private theorem difference_dvd {D r a b : Int}
    (ha : D ∣ a-r) (hb : D ∣ b-r) : D ∣ a-b := by
  have h := Int.dvd_sub ha hb
  rwa [show (a-r)-(b-r)=a-b by omega] at h

private theorem unique_from_difference {P lo hi a b : Int} (hwidth : hi-lo < P)
    (haL : lo ≤ a) (haU : a ≤ hi) (hbL : lo ≤ b) (hbU : b ≤ hi) (hd : P ∣ a-b) :
    a = b := by
  by_cases he : a = b
  · exact he
  · by_cases h : b < a
    · have h1 := Int.le_of_dvd (by omega : 0 < a-b) hd
      omega
    · have hn : P ∣ b-a := by
        rw [show b-a = -(a-b) by omega,Int.dvd_neg]
        exact hd
      have h1 := Int.le_of_dvd (by omega : 0 < b-a) hn
      omega

/-- Uniqueness in one ordered stock allocation and one strong branch.
The actual LCM supplies the spacing, even without an extra coprimality claim. -/
theorem unique_stock_branch {J K T S i a b lo hi : Int} {sg : Branch} {s : Nat}
    (haL : lo ≤ a) (haU : a ≤ hi) (hbL : lo ≤ b) (hbU : b ≤ hi)
    (sa : StockSigns J K T S i a) (sb : StockSigns J K T S i b)
    (a3 : Strong sg s a T) (b3 : Strong sg s b T)
    (hw : hi-lo < (Int.lcm (stockPeriod J K) ((3:Int)^s) : Int)) : a = b := by
  have hJ := difference_dvd sa.1 sb.1
  have hK : K*K ∣ a-b := difference_dvd (r := -center T S i)
    (by simpa only [Int.sub_eq_add_neg,Int.neg_neg] using sa.2)
    (by simpa only [Int.sub_eq_add_neg,Int.neg_neg] using sb.2)
  have hP : stockPeriod J K ∣ a-b := Int.coe_lcm_dvd hJ hK
  have hh : (3:Int)^s ∣ a-b := by
    cases sg with
    | plus => exact difference_dvd a3 b3
    | minus =>
      apply difference_dvd (r := -T)
      · simpa only [Int.sub_eq_add_neg,Int.neg_neg] using a3
      · simpa only [Int.sub_eq_add_neg,Int.neg_neg] using b3
  exact unique_from_difference hw haL haU hbL hbU (Int.coe_lcm_dvd hP hh)

private theorem block_residual {J T V S i : Int} (hS : J ∣ S)
    (hi : (J*J) ∣ T*i-1) (hV : (J*J) ∣ V-center T S i) :
    (J*J) ∣ residual T V S := by
  let A := center T S i
  have h1 : (J*J) ∣ (V-A)*(V+A) := Int.dvd_mul_of_dvd_left hV
  have h2 : (J*J) ∣ 52*S*(T*i-1) := Int.dvd_mul_of_dvd_right hi
  have h3 : (J*J) ∣ (26*i)*(26*i)*(S*S) :=
    Int.dvd_mul_of_dvd_right (Int.mul_dvd_mul hS hS)
  rw [show residual T V S = ((V-A)*(V+A)+52*S*(T*i-1))+(26*i)*(26*i)*(S*S)
      by dsimp [A]; unfold residual center; grind]
  exact Int.dvd_add (Int.dvd_add h1 h2) h3

theorem stock_residual {J K T V S i : Int}
    (hJ : J ∣ S) (hK : K ∣ S)
    (iJ : (J*J) ∣ T*i-1) (iK : (K*K) ∣ T*i-1)
    (hv : StockSigns J K T S i V) : stockPeriod J K ∣ residual T V S := by
  apply Int.coe_lcm_dvd (block_residual hJ iJ hv.1)
  have hk := block_residual (V := -V) hK iK
    (by rw [show -V-center T S i = -(V+center T S i) by omega,Int.dvd_neg]; exact hv.2)
  simpa [residual,Int.neg_mul,Int.mul_neg] using hk

theorem residual_zero {P Q T V S W : Int}
    (hP : P ∣ residual T V S) (hQ : Q ∣ residual T V S)
    (hL : -W ≤ residual T V S) (hU : residual T V S ≤ W)
    (hw : W < (Int.lcm P Q : Int)) : residual T V S = 0 := by
  have hd := Int.coe_lcm_dvd hP hQ
  by_cases he : residual T V S = 0
  · exact he
  · by_cases hp : 0 < residual T V S
    · have h := Int.le_of_dvd hp hd
      omega
    · have hpos : 0 < -(residual T V S) := by omega
      have h := Int.le_of_dvd hpos (Int.dvd_neg.2 hd)
      omega

/-- A strong branch proves the needed residual precision only when
the stock term has enough 3-adic depth as well. -/
theorem exact_residual_of_width {J K T V S i W : Int} {sg : Branch} {s δ : Nat}
    (hJ : J ∣ S) (hK : K ∣ S)
    (iJ : (J*J) ∣ T*i-1) (iK : (K*K) ∣ T*i-1) (hstock : StockSigns J K T S i V)
    (hδ : ExactPower 3 δ T) (hs : δ < s) (hdeep : Strong sg s V T)
    (hS : (3:Int)^(s+δ) ∣ 52*S)
    (hL : -W ≤ residual T V S) (hU : residual T V S ≤ W)
    (hw : W < (Int.lcm (stockPeriod J K) ((3:Int)^(s+δ)) : Int)) :
    residual T V S = 0 :=
  residual_zero (stock_residual hJ hK iJ iK hstock)
    (Int.dvd_sub (branch_power hδ hs hdeep) hS) hL hU hw

/-- The exact residual and two literal divisibilities recover the positive
S-side factors. A-side conditions are a separate interface. -/
theorem reconstruct_S {T V S : Int} (hT : 0 < T) (hV : T < V)
    (h26 : 26 ∣ V-T) (h2 : 2 ∣ V+T) (he : residual T V S = 0) :
    ∃ d t : Int, 0 < d ∧ 0 < t ∧ T = t-13*d ∧ V = t+13*d ∧ d*t = S := by
  obtain ⟨d,hd⟩ := h26
  obtain ⟨t,ht⟩ := h2
  refine ⟨d,t,by omega,by omega,by omega,by omega,?_⟩
  apply Int.eq_of_mul_eq_mul_left (by decide : 52 ≠ (0:Int))
  unfold residual at he
  grind

theorem physical_error_bounds {T V S a b : Int}
    (ht₀ : a ≤ T*T) (ht₁ : T*T ≤ b)
    (hv₀ : a+52*S ≤ V*V) (hv₁ : V*V ≤ b+52*S) :
    -(b-a) ≤ residual T V S ∧ residual T V S ≤ b-a := by
  unfold residual
  omega

/-- With the exact S equality and unit coefficients, the sign equations
recover the actual block divisibilities, including the exponents in J and K. -/
theorem stock_backward {J K d t i : Int}
    (hiJ : (J*J) ∣ (t-13*d)*i-1) (hiK : (K*K) ∣ (t-13*d)*i-1)
    (hcoeffJ : Int.gcd (J*J) (-338) = 1) (hcoeffK : Int.gcd (K*K) 2 = 1)
    (hv : StockSigns J K (t-13*d) (d*t) i (t+13*d)) :
    J ∣ d ∧ K ∣ t := by
  let T := t-13*d
  let V := t+13*d
  let S := d*t
  change StockSigns J K T S i V at hv
  have h1 : (J*J) ∣ T*(V-center T S i)+26*S*(T*i-1) :=
    Int.dvd_add (Int.dvd_mul_of_dvd_right hv.1) (Int.dvd_mul_of_dvd_right hiJ)
  have h2 : (K*K) ∣ T*(V+center T S i)-26*S*(T*i-1) :=
    Int.dvd_sub (Int.dvd_mul_of_dvd_right hv.2) (Int.dvd_mul_of_dvd_right hiK)
  rw [show T*(V-center T S i)+26*S*(T*i-1)= -338*(d*d) by
    dsimp [T,V,S,center]; grind] at h1
  rw [show T*(V+center T S i)-26*S*(T*i-1)= 2*(t*t) by
    dsimp [T,V,S,center]; grind] at h2
  rw [← Int.dvd_gcd_mul_iff_dvd_mul,hcoeffJ,Int.natCast_one,Int.one_mul] at h1
  rw [← Int.dvd_gcd_mul_iff_dvd_mul,hcoeffK,Int.natCast_one,Int.one_mul] at h2
  exact ⟨(Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp (by simpa [Int.pow_succ] using h1),
    (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp (by simpa [Int.pow_succ] using h2)⟩

/-- For an exact unitary normalized stock JK, the sign recovery gives
the whole allocation, since no residual factor can carry any of that stock. -/
theorem stock_factorization {J K d t N : Int}
    (hJ : 0 < J) (hK : 0 < K) (hN : Int.gcd N (J*K) = 1)
    (hd : J ∣ d) (ht : K ∣ t) (hdt : d*t = (J*K)*N) :
    ∃ e k : Int, d = J*e ∧ t = K*k ∧ e*k = N ∧
      (Int.gcd d (J*K) : Int) = J ∧ (Int.gcd t (J*K) : Int) = K := by
  obtain ⟨e,he⟩ := hd
  obtain ⟨k,hk⟩ := ht
  have hen : e*k = N := by
    apply Int.eq_of_mul_eq_mul_left (Int.ne_of_gt (Int.mul_pos hJ hK))
    calc
      (J*K)*(e*k) = (J*e)*(K*k) := by ac_rfl
      _ = d*t := by rw [← he,← hk]
      _ = (J*K)*N := hdt
  have hde : Int.gcd e K = 1 := by
    apply Nat.dvd_one.mp
    rw [← hN]
    exact Int.dvd_gcd (Int.dvd_trans (Int.gcd_dvd_left _ _) ⟨k,hen.symm⟩)
      (Int.dvd_trans (Int.gcd_dvd_right _ _) (Int.dvd_mul_left _ _))
  have hdk : Int.gcd k J = 1 := by
    apply Nat.dvd_one.mp
    rw [← hN]
    exact Int.dvd_gcd (Int.dvd_trans (Int.gcd_dvd_left _ _) ⟨e,by rw [← hen,Int.mul_comm]⟩)
      (Int.dvd_trans (Int.gcd_dvd_right _ _) (Int.dvd_mul_right _ _))
  refine ⟨e,k,he,hk,hen,?_,?_⟩
  · rw [he,Int.gcd_mul_left,hde,Nat.mul_one,Int.natAbs_of_nonneg (Int.le_of_lt hJ)]
  · rw [hk,show J*K = K*J by ac_rfl,Int.gcd_mul_left,hdk,Nat.mul_one,
      Int.natAbs_of_nonneg (Int.le_of_lt hK)]

/-- A bounded residual certificate plus the literal divisibilities is
sufficient for the exact S-side stock reconstruction. -/
theorem recover_exact_stock {J K T V S i N a b : Int} {sg : Branch} {s δ : Nat}
    (hJ : 0 < J) (hK : 0 < K) (hSN : S = (J*K)*N) (hN : Int.gcd N (J*K) = 1)
    (hcoeffJ : Int.gcd (J*J) (-338) = 1) (hcoeffK : Int.gcd (K*K) 2 = 1)
    (iJ : (J*J) ∣ T*i-1) (iK : (K*K) ∣ T*i-1) (hstock : StockSigns J K T S i V)
    (hδ : ExactPower 3 δ T) (hs : δ < s) (hdeep : Strong sg s V T)
    (hS : (3:Int)^(s+δ) ∣ 52*S)
    (ht₀ : a ≤ T*T) (ht₁ : T*T ≤ b)
    (hv₀ : a+52*S ≤ V*V) (hv₁ : V*V ≤ b+52*S)
    (hw : b-a < (Int.lcm (stockPeriod J K) ((3:Int)^(s+δ)) : Int))
    (hT : 0 < T) (hV : T < V) (h26 : 26 ∣ V-T) (h2 : 2 ∣ V+T) :
    ∃ d t e k : Int, 0 < d ∧ 0 < t ∧ T = t-13*d ∧ V = t+13*d ∧ d*t = S ∧
      d = J*e ∧ t = K*k ∧ e*k = N ∧
      (Int.gcd d (J*K) : Int) = J ∧ (Int.gcd t (J*K) : Int) = K := by
  have hJS : J ∣ S := ⟨K*N,by rw [hSN,Int.mul_assoc]⟩
  have hKS : K ∣ S := ⟨J*N,by rw [hSN]; ac_rfl⟩
  obtain ⟨hL,hU⟩ := physical_error_bounds ht₀ ht₁ hv₀ hv₁
  have hz := exact_residual_of_width hJS hKS iJ iK hstock hδ hs hdeep hS hL hU hw
  obtain ⟨d,t,hd,ht,hTd,hVd,hdt⟩ := reconstruct_S hT hV h26 h2 hz
  have hsdt : StockSigns J K (t-13*d) (d*t) i (t+13*d) := by
    rwa [← hTd,← hVd,hdt]
  obtain ⟨hj,hk⟩ := stock_backward (hTd ▸ iJ) (hTd ▸ iK) hcoeffJ hcoeffK hsdt
  obtain ⟨e,k,he,hek,heq,hgd,hgt⟩ := stock_factorization hJ hK hN hj hk (hdt.trans hSN)
  exact ⟨d,t,e,k,hd,ht,hTd,hVd,hdt,he,hek,heq,hgd,hgt⟩

end SignedStockWindow

#print axioms SignedStockWindow.peel_prime_power
#print axioms SignedStockWindow.peel_form
#print axioms SignedStockWindow.stock_period_sq
#print axioms SignedStockWindow.stock_forward
#print axioms SignedStockWindow.all_scaled_lifts
#print axioms SignedStockWindow.weak_depth
#print axioms SignedStockWindow.branch_power
#print axioms SignedStockWindow.unique_stock_branch
#print axioms SignedStockWindow.exact_residual_of_width
#print axioms SignedStockWindow.reconstruct_S
#print axioms SignedStockWindow.physical_error_bounds
#print axioms SignedStockWindow.stock_backward
#print axioms SignedStockWindow.stock_root_exists
#print axioms SignedStockWindow.stock_factorization
#print axioms SignedStockWindow.strong_of_factor
#print axioms SignedStockWindow.recover_exact_stock
#print axioms SignedStockWindow.peeled_trace_gcd
#print axioms SignedStockWindow.all_scaled_lifts_nodup
