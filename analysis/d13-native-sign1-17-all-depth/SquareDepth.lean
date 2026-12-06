import Marked17

namespace D13AllDepth

open D13Eligibility

set_option maxRecDepth 7000
set_option maxHeartbeats 5500000

def SquareAt (depth n : Nat) : Prop := ∃ x, (x*x)%(17^depth)=n%(17^depth)

private theorem split_remainder (r q t : Nat) (hr : r<q) :
    (r+q*t)%(q*17)=r+q*(t%17) := by
  have hLE : q ≤ q*17 := by
    simpa only [Nat.mul_one] using Nat.mul_le_mul_left q (by decide : 1≤17)
  have hd : t%17+1≤17 := Nat.mod_lt _ (by decide)
  have hBound := Nat.mul_le_mul_left q hd
  rw [Nat.mul_add,Nat.mul_one] at hBound
  have hR : r+q*(t%17)<q*17 := by omega
  rw [Nat.add_mod (r) (q*t) (q*17),
    Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le hr hLE),Nat.mul_mod_mul_left]
  exact Nat.mod_eq_of_lt hR

theorem shift_digit (x q t : Nat) (hq : 0<q) :
    (x+q*t)%(q*17)=x%q+q*((x/q+t)%17) := by
  have he : x+q*t = x%q+q*(x/q+t) := by
    rw [Nat.mul_add,←Nat.add_assoc,Nat.mod_add_div]
  rw [he,split_remainder _ _ _ (Nat.mod_lt _ hq)]

private theorem checked_digits :
    (List.range 17).all (fun c => (List.range 17).all (fun d =>
      decide (c≠0 → (List.range 17).any (fun j => (c*j)%17==d)=true))) = true := by
  decide +kernel

theorem unit_digit {c d : Nat} (hc : c%17≠0) (hd : d<17) :
    ∃ j<17, (c*j)%17=d := by
  have hC := List.all_eq_true.mp checked_digits (c%17)
    (List.mem_range.mpr (Nat.mod_lt _ (by decide)))
  have hD := of_decide_eq_true (List.all_eq_true.mp hC d (List.mem_range.mpr hd)) hc
  obtain ⟨j,hj,hEq⟩ := List.any_eq_true.mp hD
  exact ⟨j,List.mem_range.mp hj,(Nat.mod_mul_mod c j 17).symm.trans (beq_iff_eq.mp hEq)⟩

/-- Hensel's one-variable square step. The chosen root extends y
within its existing class, at any positive depth. -/
theorem square_unit_step {n y d : Nat} (hd : 0<d) (unit : y%17≠0)
    (base : (y*y)%(17^d)=n%(17^d)) :
    ∃ j<17, ((y+17^d*j)*(y+17^d*j))%(17^(d+1))=n%(17^(d+1)) := by
  let q := 17^d
  let target := ((n/q)%17+17-((y*y/q)%17))%17
  have hq : 0<q := Nat.pow_pos (by decide)
  have hDvd : 17∣q := Nat.pow_dvd_pow_iff_le_right (by decide : 1<17) |>.mpr hd
  have hc : (2*y)%17≠0 := by
    have h := Nat.mul_mod 2 y 17
    have hB : y%17<17 := Nat.mod_lt _ (by decide)
    change (2*y)%17=(2*(y%17))%17 at h
    rw [h]
    omega
  obtain ⟨j,hj,hDigit⟩ := unit_digit hc (Nat.mod_lt target (by decide))
  have hWant : ((y*y/q)+2*y*j)%17 = (n/q)%17 := by
    rw [Nat.add_mod,hDigit]
    unfold target
    have hx : (y*y/q)%17<17 := Nat.mod_lt _ (by decide)
    have hy : (n/q)%17<17 := Nat.mod_lt _ (by decide)
    omega
  have hExpand : (y+q*j)*(y+q*j)=y*y+q*(2*y*j)+(q*j)*(q*j) := by
    rw [Nat.add_mul y (q*j) (y+q*j), Nat.mul_add y y (q*j),
      Nat.mul_add (q*j) y (q*j),Nat.two_mul,Nat.add_mul y y j,Nat.mul_add q (y*j) (y*j)]
    ac_rfl
  have hZero : ((q*j)*(q*j))%(q*17)=0 :=
    Nat.mod_eq_zero_of_dvd (Nat.mul_dvd_mul (Nat.dvd_mul_right q j)
      (Nat.dvd_mul_right_of_dvd hDvd j))
  refine ⟨j,hj,?_⟩
  change ((y+q*j)*(y+q*j))%(q*17)=n%(q*17)
  rw [hExpand,Nat.add_mod _ ((q*j)*(q*j)) _,hZero,Nat.add_zero,Nat.mod_mod,
    shift_digit _ _ _ hq,hWant,base]
  have hs := shift_digit n q 0 hq
  simpa only [Nat.mul_zero,Nat.add_zero] using hs.symm

theorem unit_square_at_each_depth {n : Nat} (unit : n%17≠0) (square : square17 (n%17)=true)
    (d : Nat) : SquareAt d n := by
  have h : ∀ j, SquareAt (j+1) n := by
    intro j
    induction j with
    | zero =>
      obtain ⟨x,_,hx⟩ := List.any_eq_true.mp square
      exact ⟨x,beq_iff_eq.mp hx⟩
    | succ j ih =>
      obtain ⟨y,hy⟩ := ih
      have div : 17∣17^(j+1) :=
        Nat.pow_dvd_pow 17 (m := 1) (n := j+1) (by omega)
      have hm := congrArg (·%17) hy
      change (((y*y)%17^(j+1))%17)=((n%17^(j+1))%17) at hm
      rw [Nat.mod_mod_of_dvd _ div,Nat.mod_mod_of_dvd _ div] at hm
      have hyUnit : y%17≠0 := by
        intro hy0
        rw [Nat.mul_mod y y 17,hy0,Nat.zero_mul,Nat.zero_mod] at hm
        exact unit hm.symm
      obtain ⟨j',_,hp⟩ := square_unit_step (by omega : 0<j+1) hyUnit hy
      exact ⟨y+17^(j+1)*j',hp⟩
  cases d with
  | zero => exact ⟨0,by simp only [Nat.pow_zero,Nat.mod_one]⟩
  | succ d => exact h d

private theorem scaled_square_step (q w : Nat) :
    ((17*w)*(17*w))%(289*q)=289*((w*w)%q) := by
  have he : (17*w)*(17*w)=289*(w*w) := by
    change (17*w)*(17*w)=(17*17)*(w*w)
    ac_rfl
  rw [he,Nat.mul_mod_mul_left]

theorem square_at_strip {d n : Nat} (marked : n%17=0) :
    SquareAt (d+2) n ↔ 289∣n ∧ SquareAt d (n/289) := by
  have hMod : 17^(d+2)=289*17^d := by rw [Nat.pow_add,Nat.mul_comm]
  constructor
  · rintro ⟨x,hx⟩
    have hDiv : 17∣17^(d+2) :=
      Nat.pow_dvd_pow 17 (m := 1) (n := d+2) (by omega)
    have hm := congrArg (·%17) hx
    change (((x*x)%17^(d+2))%17)=((n%17^(d+2))%17) at hm
    rw [Nat.mod_mod_of_dvd _ hDiv,Nat.mod_mod_of_dvd _ hDiv,marked] at hm
    obtain ⟨w,hw⟩ := seventeen_dvd_of_square_zero hm
    rw [hw,hMod,scaled_square_step] at hx
    have hDiv' : 289∣289*17^d := Nat.dvd_mul_right _ _
    have hz := congrArg (·%289) hx
    change (289*((w*w)%17^d))%289=(n%(289*17^d))%289 at hz
    rw [Nat.mul_mod_right,Nat.mod_mod_of_dvd _ hDiv'] at hz
    have hd := Nat.dvd_of_mod_eq_zero hz.symm
    refine ⟨hd,w,?_⟩
    conv at hx => rhs; rw [←Nat.mul_div_cancel' hd,Nat.mul_mod_mul_left]
    exact Nat.eq_of_mul_eq_mul_left (by decide : 0<289) hx
  · rintro ⟨hd,w,hw⟩
    refine ⟨17*w,?_⟩
    rw [hMod,scaled_square_step,hw]
    conv => rhs; rw [←Nat.mul_div_cancel' hd,Nat.mul_mod_mul_left]

/-- Exact finite-depth square test. The zero branch strips one square
power, so no growing table of native residues is involved. -/
def squareGate : Nat → Nat → Prop
  | 0, _ => True
  | 1, n => square17 (n%17)=true
  | d+2, n =>
      if n%17=0 then 289∣n ∧ squareGate d (n/289)
      else square17 (n%17)=true

private theorem square_at_first {d n : Nat} (hd : 0<d) (h : SquareAt d n) :
    square17 (n%17)=true := by
  obtain ⟨x,hx⟩ := h
  have hm := congrArg (·%17) hx
  change (((x*x)%17^d)%17)=((n%17^d)%17) at hm
  have hD : 17∣17^d := Nat.pow_dvd_pow_iff_le_right (by decide : 1<17) |>.mpr hd
  rw [Nat.mod_mod_of_dvd _ hD,Nat.mod_mod_of_dvd _ hD] at hm
  exact List.any_eq_true.mpr ⟨x%17,List.mem_range.mpr (Nat.mod_lt _ (by decide)),
    beq_iff_eq.mpr ((Nat.mul_mod x x 17).symm.trans hm)⟩

theorem square_gate_iff (d n : Nat) : SquareAt d n ↔ squareGate d n := by
  induction d using Nat.strongRecOn generalizing n with
  | ind d ih =>
    cases d with
    | zero =>
      exact ⟨fun _ => trivial,fun _ => ⟨0,by simp only [Nat.pow_zero,Nat.mod_one]⟩⟩
    | succ d =>
      cases d with
      | zero =>
        refine ⟨square_at_first (by decide),?_⟩
        intro h
        obtain ⟨x,_,hx⟩ := List.any_eq_true.mp h
        exact ⟨x,beq_iff_eq.mp hx⟩
      | succ d =>
        change SquareAt (d+2) n ↔
          (if n%17=0 then 289∣n ∧ squareGate d (n/289) else square17 (n%17)=true)
        by_cases h : n%17=0
        · rw [if_pos h,square_at_strip h,ih d (by omega)]
        · rw [if_neg h]
          exact ⟨square_at_first (by omega),fun hs => unit_square_at_each_depth h hs (d+2)⟩

/-- Units lift their inverse by one digit at a time. -/
theorem unit_inverse_every_depth {a : Nat} (unit : a%17≠0) (d : Nat) :
    ∃ c, (a*c)%17^d=1%17^d := by
  induction d with
  | zero => exact ⟨0,by simp only [Nat.pow_zero,Nat.mod_one]⟩
  | succ d ih =>
    obtain ⟨c,hc⟩ := ih
    let q := 17^d
    let target := ((1/q)%17+17-((a*c/q)%17))%17
    have hq : 0<q := Nat.pow_pos (by decide)
    obtain ⟨j,_,hj⟩ := unit_digit unit (Nat.mod_lt target (by decide))
    have hMatch : (a*c/q+a*j)%17=(1/q)%17 := by
      rw [Nat.add_mod,hj]
      unfold target
      have hl : (a*c/q)%17<17 := Nat.mod_lt _ (by decide)
      have hr : (1/q)%17<17 := Nat.mod_lt _ (by decide)
      omega
    refine ⟨c+q*j,?_⟩
    change (a*(c+q*j))%(q*17)=1%(q*17)
    rw [Nat.mul_add,Nat.mul_left_comm a q j,shift_digit _ _ _ hq,hMatch,hc]
    have h := shift_digit 1 q 0 hq
    simpa only [Nat.mul_zero,Nat.add_zero] using h.symm

/-- When the first nonzero 17-adic digit is visible, the exact rule is
even valuation and a square leading unit. -/
theorem square_at_visible_valuation {v d u : Nat} (unit : u%17≠0) (seen : v<d) :
    SquareAt d (17^v*u) ↔ v%2=0 ∧ square17 (u%17)=true := by
  induction v using Nat.strongRecOn generalizing d with
  | ind v ih =>
    cases v with
    | zero =>
      simp only [Nat.pow_zero,Nat.one_mul,Nat.zero_mod,true_and]
      exact ⟨square_at_first seen,fun hs => unit_square_at_each_depth unit hs d⟩
    | succ v =>
      cases v with
      | zero =>
        have hd : d=(d-2)+2 := by omega
        have hn : 17^(0+1)*u=17*u := by simp only [Nat.zero_add,Nat.pow_one]
        rw [hn,hd,square_at_strip (Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_right 17 u))]
        constructor
        · rintro ⟨h,_⟩
          have hz : 17∣u := Nat.dvd_of_mul_dvd_mul_left (by decide : 0<17) h
          exact False.elim (unit (Nat.mod_eq_zero_of_dvd hz))
        · intro h
          exact False.elim ((by decide : ¬ (1:Nat)%2=0) h.1)
      | succ v =>
        let j := d-2
        have hd : d=j+2 := by dsimp [j]; omega
        have hs : v<j := by dsimp [j]; omega
        have hn : 17^(v+2)*u=289*(17^v*u) := by
          rw [Nat.pow_add]
          change (17^v*(17*17))*u=(17*17)*(17^v*u)
          ac_rfl
        change SquareAt d (17^(v+2)*u) ↔ (v+2)%2=0 ∧ square17 (u%17)=true
        have hm : (289*(17^v*u))%17=0 := Nat.mod_eq_zero_of_dvd
          (Nat.dvd_mul_right_of_dvd (by decide : 17∣289) _)
        rw [hn,hd,square_at_strip hm,Nat.mul_div_cancel_left _ (by decide : 0<289)]
        simp only [Nat.dvd_mul_right,true_and,Nat.add_mod_right]
        exact ih v (by omega) hs

end D13AllDepth
