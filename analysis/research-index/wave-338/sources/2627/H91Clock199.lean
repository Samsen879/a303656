import H91
import OddValuation
import ClockPower

open MovingOffset MovingOffset.ClockLift

namespace H91Clock199

abbrev p : Nat := 199
abbrev j : Nat := 99
abbrev n₀ : Nat := 35101060
abbrev S : Nat := 157081129293072600000
abbrev d : Int := 31^(2*j)
abbrev gamma : Int × Int := (7969,2520)
abbrev beta : Int × Int := (39480499,12484830)

def native (n : Nat) : Int × Int := pairMul 10 (power 10 gamma j) (power 10 beta n)
def stride : Int × Int := power 10 beta S
def raw (t : Nat) : Int × Int := state 10 (native n₀) stride t
def a (t : Nat) : Int := (raw t).1
def b (t : Nat) : Int := (raw t).2 / 5

theorem raw_eq_native (t : Nat) : raw t = native (n₀+S*t) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    have he : n₀+S*(t+1) = (n₀+S*t)+S := by rw [Nat.mul_succ, Nat.add_assoc]
    calc
      raw (t+1) = pairMul 10 (raw t) stride := rfl
      _ = pairMul 10 (native (n₀+S*t)) stride := congrArg (fun z => pairMul 10 z stride) ih
      _ = native ((n₀+S*t)+S) := by
        simp only [native, stride, power_add]
        apply Prod.ext <;> simp only [pairMul] <;> grind only
      _ = _ := congrArg native he.symm

private theorem state_second_dvd5 (base step : Int × Int)
    (hb : (5 : Int) ∣ base.2) (hs : (5 : Int) ∣ step.2) (t : Nat) :
    (5 : Int) ∣ (state 10 base step t).2 := by
  induction t with
  | zero => exact hb
  | succ t ih =>
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right hs) (Int.dvd_mul_of_dvd_left ih)

theorem raw_second (t : Nat) : (raw t).2 = 5*b t := by
  have hbase : (5 : Int) ∣ (native n₀).2 := by
    unfold native
    have hγ : (5 : Int) ∣ (power 10 gamma j).2 :=
      state_second_dvd5 (1,0) gamma (by decide) (by decide) j
    have hβ : (5 : Int) ∣ (power 10 beta n₀).2 :=
      state_second_dvd5 (1,0) beta (by decide) (by decide) n₀
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right hβ) (Int.dvd_mul_of_dvd_left hγ)
  have hstride : (5 : Int) ∣ stride.2 :=
    state_second_dvd5 (1,0) beta (by decide) (by decide) S
  exact (Int.mul_ediv_cancel_of_dvd (state_second_dvd5 _ _ hbase hstride t)).symm

theorem discriminant (t : Nat) : h91D (a t) (b t) = d := by
  have hγ : pairNorm 10 gamma = 31^2 := by decide
  have hβ : pairNorm 10 beta = 1 := by decide
  have hnorm : pairNorm 10 (raw t) = d := by
    rw [raw_eq_native, native, pairNorm_mul, power_norm, power_norm, hγ, hβ]
    rw [← Int.pow_mul, Int.one_pow, Int.mul_one]
  unfold pairNorm at hnorm
  rw [raw_second] at hnorm
  unfold h91D a
  calc
    _ = (raw t).1^2 - 10*(5*b t)^2 := by grind only
    _ = _ := hnorm

def V (t : Nat) : Int := h91V (h91D (a t) (b t)) (b t)
def phi (d x : Int) : Int := evenQuartic 100 (900*d) (3125*d^2) x

theorem target_scale (t : Nat) : 625*V t = phi d (raw t).2 := by
  unfold V phi evenQuartic h91V
  rw [discriminant, raw_second]
  grind only

private theorem phi_congr {m d d' x x' : Int} (hd : Congruent m d d')
    (hx : Congruent m x x') : Congruent m (phi d x) (phi d' x') := by
  unfold phi evenQuartic
  have hxx := hx.mul hx
  have hdd := hd.mul hd
  have hfirst := ((Congruent.refl m 100).mul hxx).mul hxx
  have hsecond := ((Congruent.refl m 900).mul hd).mul hxx
  have hthird := (Congruent.refl m 3125).mul hdd
  simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using (hfirst.add hsecond).add hthird

private theorem base_mod : PairCongruent 39601 (native n₀) (3673,1871) := by
  have hγ := powerMod_correct 10 39601 gamma j 7 (by decide)
  have hβ := powerMod_correct 10 39601 beta n₀ 26 (by decide)
  have h := pair_congr_mul 10 hγ hβ
  rw [show powerMod 10 39601 gamma j 7 = (13732,8955) by decide +kernel,
    show powerMod 10 39601 beta n₀ 26 = (25165,28935) by decide +kernel] at h
  exact pair_congr_trans h (by unfold PairCongruent; decide +kernel)

private theorem stride_mod : PairCongruent 39601 stride (1,39203) := by
  have h := powerMod_correct 10 39601 beta S 68 (by decide)
  rwa [show powerMod 10 39601 beta S 68 = (1,39203) by decide +kernel] at h

/-- This equality of congruence classes holds at every natural t on the
actual first 199 clock defined by the published Pell operands. -/
theorem affine199 (t : Nat) :
    Congruent 39601 (625*V t) (199*(82+178*(t : Int))) := by
  have hstate := state_congr 10 base_mod stride_mod t
  have hlocal := firstOrderState 199 10 (3673,1871) (1,39203) 0 197
    (by decide) (by decide) t
  have hx : Congruent 39601 (raw t).2 (1871+199*((t : Int)*(197*3673))) := by
    have h := hstate.2.trans hlocal.2
    simpa only [Int.zero_mul, Int.zero_add, Int.mul_assoc] using h
  have hd : Congruent 39601 d 27463 := by decide +kernel
  rw [target_scale]
  have first := phi_congr hd hx
  have second := firstOrderQuartic 199 100 (900*27463) (3125*27463^2)
    1871 ((t : Int)*(197*3673))
  refine first.trans (second.trans ?_)
  have h0 : Congruent 39601 (phi 27463 1871) (199*82) := by decide +kernel
  let slope : Int := 199*(197*3673)*(4*100*(1871 : Int)^3+2*(900*27463)*1871)
  have h1 : Congruent 39601 slope (199*178) := by decide +kernel
  have h := h0.add (h1.mul (Congruent.refl 39601 (t : Int)))
  change Congruent 39601 (phi 27463 1871 + (199*((t : Int)*(197*3673)))*
    (4*100*(1871 : Int)^3+2*(900*27463)*1871)) _
  rw [show (199*((t : Int)*(197*3673)))*
      (4*100*(1871 : Int)^3+2*(900*27463)*1871) = slope*(t : Int) by dsimp [slope]; grind only]
  rw [show (199 : Int)*(82+178*(t : Int)) = 199*82 + (199*178)*(t : Int) by grind only]
  exact h

private theorem cancel625 (m z : Int) (h : Int.gcd m 625 = 1) :
    (m ∣ 625*z) ↔ m ∣ z := by
  have hh := Int.dvd_gcd_mul_iff_dvd_mul (k := m) (n := 625) (m := z)
  simpa [h] using hh.symm

theorem liftDigit199 (t : Nat) : (39601 : Int) ∣ V t ↔ (199 : Int) ∣ (t : Int)-165 := by
  have hn := nextDigit 199 1 (by decide) 82 178 180 (t : Int) (625*V t)
    (by decide) (affine199 t)
  have hr : Congruent 199 ((t : Int)+180*82) ((t : Int)-165) := by
    exact ⟨75,by grind only⟩
  exact ((cancel625 39601 (V t) (by decide)).symm.trans hn).trans hr.dvd_iff

theorem valuationOne199 (t : Nat) (ht : ¬ (199 : Int) ∣ (t : Int)-165) :
    ExactPower 199 1 (V t) := by
  constructor
  · change (199 : Int) ∣ V t
    rw [← cancel625 199 (V t) (by decide)]
    have hmod : Congruent 199 (625*V t) (199*(82+178*(t : Int))) :=
      Int.dvd_trans (by decide : (199 : Int) ∣ 39601) (affine199 t)
    exact hmod.dvd_iff.mpr (Int.dvd_mul_right _ _)
  · intro h
    exact ht ((liftDigit199 t).mp h)

private theorem prime199 : PrimeByDivisors 199 :=
  primeOfTrial 199 15 (by decide) (by decide) (by decide +kernel)

private theorem inert199 (r : Int) : r^2 % 199 ≠ (11 : Int) % 199 :=
  noRootOfBlock 199 11 (by decide) 8 (by decide) (by decide +kernel) r

/-- A first-digit veto for every t except the surviving class 165 mod 199. -/
theorem rejectsOffset199 (t : Nat) (ht : ¬ (199 : Int) ∣ (t : Int)-165) :
    ¬ ∃ w y, Ordinate (h91 (a t) (b t)) w y := by
  have veto := rejectOddIntegralTarget 199 (by decide) 11 (V t)
    prime199 inert199 1 (valuationOne199 t ht) (by decide)
  rintro ⟨w,y,h⟩
  exact veto ⟨_,_,h91_forward (a t) (b t) h⟩

example : ¬ ∃ w y, Ordinate (h91 (a 0) (b 0)) w y := rejectsOffset199 0 (by decide)
example : (39601 : Int) ∣ V 165 := (liftDigit199 165).mpr (by decide)
example (n : Nat) : ¬ ∃ w y, Ordinate (h91 (a (199*n)) (b (199*n))) w y :=
  rejectsOffset199 (199*n) (by omega)

theorem evenControl : ExactPower 199 2 (V 165) := by
  have hγ := powerMod_correct 10 7880599 gamma j 7 (by decide)
  have hβ := powerMod_correct 10 7880599 beta (n₀+S*165) 75 (by decide)
  have h := pair_congr_mul 10 hγ hβ
  rw [show powerMod 10 7880599 gamma j 7 = (6785503,7137135) by decide +kernel,
    show powerMod 10 7880599 beta (n₀+S*165) 75 = (7603483,1418751) by decide +kernel] at h
  have hn : PairCongruent 7880599 (native (n₀+S*165)) (5522739,2698520) :=
    pair_congr_trans h (by unfold PairCongruent; decide +kernel)
  have hr : Congruent 7880599 (raw 165).2 2698520 := by rw [raw_eq_native]; exact hn.2
  have hd : Congruent 7880599 d 6997239 := by decide +kernel
  have hres : Congruent 7880599 (phi 6997239 2698520) (625*(45*39601)) := by decide +kernel
  have hv : Congruent 7880599 (625*V 165) (625*(45*39601)) := by
    rw [target_scale]
    exact (phi_congr hd hr).trans hres
  have hdiv : (7880599 : Int) ∣ V 165 - 45*39601 := by
    apply (cancel625 7880599 _ (by decide)).mp
    rw [Int.mul_sub]
    exact hv
  exact (exactPower_congr 199 2 hdiv).mpr (by decide)

example : power 10 (3,1) 10 = beta := by decide +kernel
example : S = Nat.lcm 4760034221002200000 99 := by decide +kernel

#print axioms H91Clock199.affine199
#print axioms H91Clock199.liftDigit199
#print axioms H91Clock199.rejectsOffset199
#print axioms H91Clock199.evenControl

end H91Clock199
