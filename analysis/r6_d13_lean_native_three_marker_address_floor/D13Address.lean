import Std

namespace D13Address

theorem pow_congr {q a b : Int} (h : q∣a-b) (j : Nat) :
    q∣a^j-b^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Int.pow_succ,Int.pow_succ]
    have e : a^j*a-b^j*b=(a^j-b^j)*a+b^j*(a-b) := by grind only
    rw [e]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_left ih) (Int.dvd_mul_of_dvd_right h)

theorem linear_power (p w : Int) (j : Nat) :
    p^2∣(1+p*w)^j-(1+p*(j:Int)*w) := by
  induction j with
  | zero => simp
  | succ j ih =>
    obtain ⟨v,h⟩ := ih
    have eq : (1+p*w)^j=1+p*(j:Int)*w+p^2*v := by omega
    refine ⟨(1+p*w)*v+(j:Int)*w^2, ?_⟩
    rw [Int.pow_succ,eq,Int.natCast_succ]
    grind only

theorem linear_inverse {p w a b : Int}
    (h : p^2∣a-(1+p*w)) (u : p^2∣a*b-1) :
    p^2∣b-(1-p*w) := by
  have e : b-(1-p*w)=(1-p*w)*(a*b-1)
    -(a-(1+p*w))*(b*(1-p*w))+p^2*(w^2*b) := by grind only
  rw [e]
  exact Int.dvd_add (Int.dvd_sub (Int.dvd_mul_of_dvd_right u)
    (Int.dvd_mul_of_dvd_left h)) (Int.dvd_mul_of_dvd_left (Int.dvd_refl _))

/-- For a two-term Laurent expression, each whole address class has just
one affine lift digit. This also retains the constant term exactly. -/
theorem address_digit {p w a b L R C : Int}
    (h : p^2∣a-(1+p*w)) (u : p^2∣a*b-1) (j : Nat) :
    p^2∣(L*a^j+R*b^j+C)-
      (L+R+C+p*(j:Int)*w*(L-R)) := by
  have j₁ := Int.dvd_add (pow_congr h j) (linear_power p w j)
  have j₂ := Int.dvd_add (pow_congr (linear_inverse h u) j) (linear_power p (-w) j)
  have e₁ : a^j-(1+p*(j:Int)*w)=
      (a^j-(1+p*w)^j)+((1+p*w)^j-(1+p*(j:Int)*w)) := by omega
  have e₂ : b^j-(1-p*(j:Int)*w)=
      (b^j-(1-p*w)^j)+((1+p*(-w))^j-(1+p*(j:Int)*(-w))) := by
    rw [show 1+p*(-w)=1-p*w by grind only]
    have e : 1+p*(j:Int)*(-w)=1-p*(j:Int)*w := by grind only
    rw [e]
    omega
  have e : (L*a^j+R*b^j+C)-(L+R+C+p*(j:Int)*w*(L-R))=
      L*(a^j-(1+p*(j:Int)*w))+ R*(b^j-(1-p*(j:Int)*w)) := by grind only
  rw [e,e₁,e₂]
  exact Int.dvd_add (Int.dvd_mul_of_dvd_right j₁) (Int.dvd_mul_of_dvd_right j₂)

/-- If coarse equality holds, the exact-square lift rejects precisely the
single linear congruence in the digit (or every/no digit at zero slope). -/
theorem fine_forbidden {p W h H j eta beta : Int} (pn : p≠0)
    (read : p^2∣W-(h+p*j*eta)) (target : H=h+p*beta) :
    (p^2∣W-H) ↔ (p∣j*eta-beta) := by
  have eq : W-H=(W-(h+p*j*eta))+p*(j*eta-beta) := by rw [target]; grind only
  have cancel : (p^2∣p*(j*eta-beta)) ↔ (p∣j*eta-beta) := by
    rw [Int.pow_succ,Int.pow_one,Int.mul_dvd_mul_iff_left pn]
  rw [eq]
  constructor
  · intro s
    have v := Int.dvd_sub s read
    rw [show W-(h+p*j*eta)+p*(j*eta-beta)-(W-(h+p*j*eta))=
      p*(j*eta-beta) by omega] at v
    exact cancel.mp v
  · intro s
    exact Int.dvd_add read (cancel.mpr s)

/-- Step sign for the native trace with fixed sum of the two exponents. -/
theorem height_step {P Q P' Q' : Int} (p : P'=9*P) (q : Q=9*Q') :
    P+Q≤P'+Q' ↔ Q≤9*P := by omega

/-- A short interval inside one period contains at most its first possible
lift. This lemma does not assume that the supplied period is prime. -/
theorem clip_first {L lo k next : Int} (Lpos : 0<L) (low : lo≤k)
    (span : next-lo<L) (cls : L∣k-next) : next≤k := by
  by_cases le : next≤k
  · exact le
  · obtain ⟨w,hw⟩ := cls
    have neg : L*w<0 := by omega
    have wn : w≤-1 := by
      by_cases h : w<0
      · omega
      · have z : 0≤L*w := Int.mul_nonneg (by omega) (by omega)
        omega
    have lim := Int.mul_le_mul_of_nonneg_left wn (by omega : 0≤L)
    rw [show L*(-1)= -L by grind only] at lim
    omega

theorem class_in_interval {L lo hi b : Int} (Lpos : 0<L) :
    (∃ k : Int, lo≤k ∧ k≤hi ∧ L∣k-b) ↔ -((b-lo)/L)≤(hi-b)/L := by
  constructor
  · rintro ⟨k,loK,hiK,w,hw⟩
    have a : -w≤(b-lo)/L := (Int.le_ediv_iff_mul_le Lpos).mpr (by
      rw [show (-w)*L= -(L*w) by grind only]
      omega)
    have z : w≤(hi-b)/L := (Int.le_ediv_iff_mul_le Lpos).mpr (by
      rw [Int.mul_comm w L]
      omega)
    omega
  · intro h
    let w := -((b-lo)/L)
    have lw : -w≤(b-lo)/L := by unfold w; omega
    have loW := (Int.le_ediv_iff_mul_le Lpos).mp lw
    have hiW := (Int.le_ediv_iff_mul_le Lpos).mp (show w≤(hi-b)/L from h)
    rw [show (-w)*L= -(L*w) by grind only] at loW
    rw [Int.mul_comm w L] at hiW
    exact ⟨b+L*w,by omega,by omega,⟨w,by omega⟩⟩

-- Scalar controls. The provenance of the heads is checked by address.py.
theorem scalar_controls :
    (2773 : Int)^2%73=1 ∧ (802 : Int)^2%73=1 ∧
    (73 : Int)∣2773^2-3724 ∧ ¬(73 : Int)^2∣2773^2-3724 ∧
    (73 : Int)^2∣802^2-3724 := by decide +kernel

end D13Address

#print axioms D13Address.address_digit
#print axioms D13Address.height_step
#print axioms D13Address.clip_first
#print axioms D13Address.scalar_controls

#print axioms D13Address.fine_forbidden
#print axioms D13Address.class_in_interval
