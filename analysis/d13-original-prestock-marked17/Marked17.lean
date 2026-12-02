import Std
import AnchorData
import StockData

namespace D13Eligibility

open D13Gaussian.Native

set_option maxRecDepth 7000
set_option maxHeartbeats 5000000

def sigma : Nat := 26*(U-B)
def upperSigma : Nat := sigma+52*A
def N0 : Nat := originalN/289

/-- The original equalities before any stock-membership or route filter. -/
structure RawEquations (e k T L M : Nat) : Prop where
  quotient : e*k=originalN
  height : T+13*H*e=C*k
  left : L*L+T*T=sigma
  right : M*M+T*T=upperSigma

theorem native_mark_constants :
    originalN=289*N0 ∧ N0%17=1 ∧ C%17=9 ∧ (13*H)%17=13 ∧
      sigma%17=9 ∧ upperSigma%17=0 ∧ upperSigma%4913=289 ∧
      upperSigma=289*(upperSigma/289) ∧ (upperSigma/289)%17=1 ∧ 17 ∣ knownP := by
  decide +kernel

def square17 (n : Nat) : Bool :=
  (List.range 17).any (fun x => (x*x)%17 == n)

def traceResidue (lhs rhs : Nat) : Nat := (rhs+17-lhs)%17

def acceptsOnce (a b : Nat) : Bool :=
  ((a*b)%17 == 1) &&
    square17 ((18-(traceResidue ((13*a)%17) ((9*b)%17))^2%17)%17)

def onceMask : List Nat :=
  (List.range 17).filter (fun a => (List.range 17).any (acceptsOnce a))

theorem once_mask_exact :
    onceMask = [1,2,4,6,8,9,11,13,15,16] := by
  decide +kernel

private theorem coprime17_of_residue_ne {a : Nat} (ha : a%17 ≠ 0) : a.Coprime 17 := by
  have hCheck : (List.range 17).all
      (fun r => decide (r ≠ 0 → r.Coprime 17)) = true := by decide +kernel
  have hm : a%17 ∈ List.range 17 := List.mem_range.mpr (Nat.mod_lt _ (by decide))
  have hc := of_decide_eq_true (List.all_eq_true.mp hCheck _ hm) ha
  show a.gcd 17=1
  rw [Nat.gcd_comm,Nat.gcd_rec]
  exact hc

theorem seventeen_dvd_of_square_zero {a : Nat} (ha : (a*a)%17=0) : 17 ∣ a := by
  have hCheck : (List.range 17).all
      (fun r => decide ((r*r)%17=0 → r=0)) = true := by decide +kernel
  have hm : a%17 ∈ List.range 17 := List.mem_range.mpr (Nat.mod_lt _ (by decide))
  have hSq : ((a%17)*(a%17))%17=0 := by
    rw [←Nat.mul_mod]
    exact ha
  exact Nat.dvd_of_mod_eq_zero (of_decide_eq_true (List.all_eq_true.mp hCheck _ hm) hSq)

private theorem trace_of_sum {t a b : Nat} (ht : t<17) (ha : a<17) (hb : b<17)
    (h : (t+a)%17=b) : t=traceResidue a b := by
  unfold traceResidue
  omega

private theorem square17_of_residue (x : Nat) : square17 ((x*x)%17)=true := by
  apply List.any_eq_true.mpr
  refine ⟨x%17,List.mem_range.mpr (Nat.mod_lt _ (by decide)),?_⟩
  exact beq_iff_eq.mpr (Nat.mul_mod x x 17).symm

private theorem once_acceptance {a b t m : Nat}
    (unitProduct : (a*b)%17=1) (height : t+13*H*a=C*b)
    (right : (m*m+t*t)%17=1) :
    acceptsOnce (a%17) (b%17)=true := by
  have hC := native_mark_constants.2.2.1
  have hD := native_mark_constants.2.2.2.1
  have hHeight : ((t%17)+(13*(a%17))%17)%17=(9*(b%17))%17 := by
    have hh := congrArg (·%17) height
    simpa only [Nat.add_mod,Nat.mul_mod (13*H) a 17,Nat.mul_mod C b 17,
      hC,hD,Nat.mod_mod] using hh
  have hTrace : t%17=traceResidue ((13*(a%17))%17) ((9*(b%17))%17) :=
    trace_of_sum (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide))
      (Nat.mod_lt _ (by decide)) hHeight
  have hSquarePlus : (((m*m)%17)+((t*t)%17))%17=1 := by
    rwa [← Nat.add_mod]
  have hM : (m*m)%17=traceResidue ((t*t)%17) 1 :=
    trace_of_sum (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) (by decide)
      hSquarePlus
  have hTraceSq : (t*t)%17=(traceResidue ((13*(a%17))%17) ((9*(b%17))%17))^2%17 := by
    rw [Nat.mul_mod t t 17,hTrace,Nat.pow_two]
  simp only [acceptsOnce,Bool.and_eq_true_iff,beq_iff_eq,←Nat.mul_mod a b 17]
  refine ⟨unitProduct,?_⟩
  rw [←hTraceSq]
  change square17 (traceResidue ((t*t)%17) 1)=true
  rw [←hM]
  exact square17_of_residue m

/-- A marked, stock-free implication of the actual quotient and two
integer-square equations. It implements the branch v17(e)=1. -/
theorem once_gate_before_stock {e k T L M : Nat} (raw : RawEquations e k T L M)
    (marked : 17 ∣ e) (unit : e/17%17 ≠ 0) :
    ∃ b t m, k=17*b ∧ T=17*t ∧ M=17*m ∧
      (e/17)*b=N0 ∧ t+13*H*(e/17)=C*b ∧ (L*L)%17=9 ∧
      m*m+t*t=upperSigma/289 ∧ e/17%17 ∈ onceMask := by
  let a := e/17
  have he : e=17*a := (Nat.mul_div_cancel' marked).symm
  have hn := native_mark_constants.1
  have hc : a*k=17*N0 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<17)
    calc
      17*(a*k)=e*k := by rw [he,Nat.mul_assoc]
      _ = 17*(17*N0) := raw.quotient.trans (by rw [hn]; ac_rfl)
  have hkDiv : 17 ∣ k := (coprime17_of_residue_ne unit).symm.dvd_of_dvd_mul_left ⟨N0,hc⟩
  obtain ⟨b,hk⟩ := hkDiv
  have hab : a*b=N0 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<17)
    calc
      17*(a*b)=a*k := by rw [hk]; ac_rfl
      _ = 17*N0 := hc
  have hHeight : T+17*(13*H*a)=17*(C*b) := by
    calc
      T+17*(13*H*a)=T+13*H*e := by rw [he]; ac_rfl
      _ = 17*(C*b) := by rw [raw.height,hk]; ac_rfl
  have hTD : 17 ∣ T := by
    have hd : 17 ∣ T+17*(13*H*a) := ⟨C*b,hHeight⟩
    have he := Nat.dvd_sub hd (Nat.dvd_mul_right 17 (13*H*a))
    simpa only [Nat.add_sub_cancel] using he
  obtain ⟨t,ht⟩ := hTD
  have hTrace : t+13*H*a=C*b := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<17)
    simpa only [ht,Nat.mul_add] using hHeight
  have hT2 : 17 ∣ T*T := Nat.dvd_mul_right_of_dvd ⟨t,ht⟩ T
  have hM2 : 17 ∣ M*M := by
    have hFull : 17 ∣ M*M+T*T := by
      rw [raw.right]
      exact Nat.dvd_of_mod_eq_zero native_mark_constants.2.2.2.2.2.1
    have hd := Nat.dvd_sub hFull hT2
    simpa only [Nat.add_sub_cancel] using hd
  obtain ⟨m,hm⟩ := seventeen_dvd_of_square_zero (Nat.mod_eq_zero_of_dvd hM2)
  have hLeft : (L*L)%17=9 := by
    have hL := congrArg (·%17) raw.left
    change (L*L+T*T)%17=sigma%17 at hL
    rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd hT2,Nat.add_zero,Nat.mod_mod] at hL
    exact hL.trans native_mark_constants.2.2.2.2.1
  have hRight : m*m+t*t=upperSigma/289 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<289)
    calc
      289*(m*m+t*t)=M*M+T*T := by
        rw [hm,ht]
        change (17*17)*(m*m+t*t)=(17*m)*(17*m)+(17*t)*(17*t)
        rw [Nat.mul_add]
        ac_rfl
      _ = 289*(upperSigma/289) := raw.right.trans native_mark_constants.2.2.2.2.2.2.2.1
  have hAccept := once_acceptance
    ((congrArg (·%17) hab).trans native_mark_constants.2.1) hTrace
    ((congrArg (·%17) hRight).trans native_mark_constants.2.2.2.2.2.2.2.2.1)
  refine ⟨b,t,m,hk,ht,hm,hab,hTrace,hLeft,hRight,?_⟩
  apply List.mem_filter.mpr
  exact ⟨List.mem_range.mpr (Nat.mod_lt _ (by decide)),List.any_eq_true.mpr
    ⟨b%17,List.mem_range.mpr (Nat.mod_lt _ (by decide)),hAccept⟩⟩

theorem marked_once_local_controls :
    acceptsOnce 1 1 = true ∧ acceptsOnce 3 6 = false ∧
      (1 : Nat) ∈ onceMask ∧ (3 : Nat) ∉ onceMask := by
  decide +kernel

/-- For the unnormalized square reads, cf. the 0 and 2 marks. -/
def acceptsUnscaled (coefE coefK a b : Nat) : Bool :=
  let trace := traceResidue ((coefE*a)%17) ((coefK*b)%17)
  ((a*b)%17 == 1) &&
    square17 (traceResidue (trace^2%17) 9) &&
    square17 (traceResidue (trace^2%17) 0)

def unscaledMask (coefE coefK : Nat) : List Nat :=
  (List.range 17).filter (fun a => (List.range 17).any (acceptsUnscaled coefE coefK a))

theorem unscaled_masks_exact :
    unscaledMask 13 0=[2,3,4,5,12,13,14,15] ∧
    unscaledMask 0 9=[1,3,5,8,9,12,14,16] := by
  decide +kernel

private theorem square_read {x t r : Nat} (hr : r<17)
    (h : (x*x+t*t)%17=r) : square17 (traceResidue ((t*t)%17) r)=true := by
  have hsum : (((x*x)%17)+((t*t)%17))%17=r := by rwa [←Nat.add_mod]
  rw [←trace_of_sum (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) hr hsum]
  exact square17_of_residue x

private theorem unscaled_acceptance {e k T L M a b ce ck : Nat}
    (raw : RawEquations e k T L M) (unitProduct : a*b=N0)
    (height : ((T%17)+(ce*(a%17))%17)%17=(ck*(b%17))%17) :
    a%17 ∈ unscaledMask ce ck := by
  have hTrace : T%17=traceResidue ((ce*(a%17))%17) ((ck*(b%17))%17) :=
    trace_of_sum (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide))
      (Nat.mod_lt _ (by decide)) height
  have hTraceSq : (T*T)%17=(traceResidue ((ce*(a%17))%17) ((ck*(b%17))%17))^2%17 := by
    rw [Nat.mul_mod T T 17,hTrace,Nat.pow_two]
  have hl : (L*L+T*T)%17=9 := by rw [raw.left,native_mark_constants.2.2.2.2.1]
  have hm : (M*M+T*T)%17=0 := by rw [raw.right,native_mark_constants.2.2.2.2.2.1]
  have hProd : ((a%17)*(b%17))%17=1 := by
    rw [←Nat.mul_mod,unitProduct,native_mark_constants.2.1]
  have hGood : acceptsUnscaled ce ck (a%17) (b%17)=true := by
    simp only [acceptsUnscaled, Bool.and_eq_true_iff,beq_iff_eq,←hTraceSq]
    exact ⟨⟨hProd,square_read (by decide) hl⟩,square_read (by decide) hm⟩
  apply List.mem_filter.mpr
  exact ⟨List.mem_range.mpr (Nat.mod_lt _ (by decide)),List.any_eq_true.mpr
    ⟨b%17,List.mem_range.mpr (Nat.mod_lt _ (by decide)),hGood⟩⟩

theorem zero_gate_before_stock {e k T L M : Nat} (raw : RawEquations e k T L M)
    (unit : e%17 ≠ 0) : e%17 ∈ unscaledMask 13 0 := by
  have hCoprime : Nat.Coprime 289 e := (coprime17_of_residue_ne unit).symm.pow_left 2
  have hK := hCoprime.dvd_of_dvd_mul_left (show 289∣e*k from
    ⟨N0,raw.quotient.trans native_mark_constants.1⟩)
  obtain ⟨b,hb⟩ := hK
  have he : e*b=N0 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<289)
    calc
      289*(e*b)=e*k := by rw [hb]; ac_rfl
      _ = 289*N0 := raw.quotient.trans native_mark_constants.1
  have hkz : k%17=0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (by decide : 17∣289) (show 289∣k from ⟨b,hb⟩))
  have hh := congrArg (·%17) raw.height
  have height : ((T%17)+(13*(e%17))%17)%17=(0*(b%17))%17 := by
    simpa only [Nat.add_mod,Nat.mul_mod (13*H) e 17,Nat.mul_mod C k 17,
      native_mark_constants.2.2.2.1,hkz,Nat.mul_zero,Nat.zero_mul,Nat.zero_mod,Nat.mod_mod] using hh
  exact unscaled_acceptance raw he height

theorem twice_gate_before_stock {e k T L M : Nat} (raw : RawEquations e k T L M)
    (mark : 289 ∣ e) : e/289%17 ∈ unscaledMask 0 9 := by
  let a := e/289
  have ha : e=289*a := (Nat.mul_div_cancel' mark).symm
  have hk : a*k=N0 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<289)
    calc
      289*(a*k)=e*k := by rw [ha,Nat.mul_assoc]
      _ = 289*N0 := raw.quotient.trans native_mark_constants.1
  have hez : e%17=0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (by decide : 17∣289) mark)
  have hh := congrArg (·%17) raw.height
  have height : ((T%17)+(0*(a%17))%17)%17=(9*(k%17))%17 := by
    simpa only [Nat.add_mod,Nat.mul_mod (13*H) e 17,Nat.mul_mod C k 17,
      native_mark_constants.2.2.1,hez,Nat.mul_zero,Nat.zero_mul,Nat.zero_mod,Nat.mod_mod] using hh
  exact unscaled_acceptance raw hk height

/-- Select the local test by the actual mark of e, independent of whether
a residual-stock factorization has been supplied. -/
def prestockGate17 (e : Nat) : Prop :=
  if e%17=0 then
    if e%289=0 then e/289%17 ∈ unscaledMask 0 9 else e/17%17 ∈ onceMask
  else e%17 ∈ unscaledMask 13 0

theorem all_marks_before_stock {e k T L M : Nat} (raw : RawEquations e k T L M) :
    prestockGate17 e := by
  by_cases h17 : e%17=0
  · by_cases h289 : e%289=0
    · simpa only [prestockGate17,h17,h289,if_true] using
        twice_gate_before_stock raw (Nat.dvd_of_mod_eq_zero h289)
    · have hD : 17∣e := Nat.dvd_of_mod_eq_zero h17
      have hUnit : e/17%17≠0 := by
        intro hz
        apply h289
        have hh : 289∣17*(e/17) := Nat.mul_dvd_mul_left 17 (Nat.dvd_of_mod_eq_zero hz)
        rw [Nat.mul_div_cancel' hD] at hh
        exact Nat.mod_eq_zero_of_dvd hh
      rcases once_gate_before_stock raw hD hUnit with ⟨_,_,_,_,_,_,_,_,_,_,h⟩
      simpa only [prestockGate17,h17,h289,if_true,if_false] using h
  · simpa only [prestockGate17,h17,if_false] using zero_gate_before_stock raw h17

theorem raw_mark_is_at_most_two {e k T L M : Nat} (raw : RawEquations e k T L M) :
    ¬ 4913∣e := by
  intro hd
  have hN : 4913∣originalN := by
    rw [←raw.quotient]
    exact Nat.dvd_mul_right_of_dvd hd _
  have hn := Nat.mod_eq_zero_of_dvd hN
  have hNat : originalN%4913=289 := by decide +kernel
  omega

theorem ordinary_qp3_gate_of_raw_unit {u k T L M : Nat}
    (raw : RawEquations (F*u) k T L M) (unit : u%17≠0) :
    u%17 ∈ [2,3,4,5,12,13,14,15] := by
  have hF : F%17=1 := by decide +kernel
  have he : (F*u)%17=u%17 := by rw [Nat.mul_mod F u 17,hF,Nat.one_mul,Nat.mod_mod]
  have h := zero_gate_before_stock raw (he.symm ▸ unit)
  simpa only [he,unscaled_masks_exact.1] using h

theorem local_nonzero_marks_survive :
    prestockGate17 17 ∧ prestockGate17 289 ∧ ¬prestockGate17 51 ∧ ¬prestockGate17 578 := by
  unfold prestockGate17
  decide +kernel

end D13Eligibility
