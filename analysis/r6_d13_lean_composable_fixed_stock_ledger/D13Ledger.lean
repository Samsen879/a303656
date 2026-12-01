import Std

namespace D13Ledger

private theorem square_nonneg (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · have h' : 0≤-x := by omega
    have m := Int.mul_nonneg h' h'
    rw [Int.neg_mul_neg] at m
    exact m

theorem raw_product (a d s t : Int) :
    (169*a^2+t^2)*(169*d^2+s^2) =
      (13*(a*s+d*t))^2+(169*a*d-s*t)^2 := by grind only

/-- Two successive factor 3 jumps cannot both pass the native material gate
when 64 H > 9 S. The second gate is scaled to the same denominator. -/
theorem material_gap {z H S : Int} (hz : 0<z) (strict : 9*S<64*H)
    (h₀ : (z^2-H)^2 ≤ z^2*S)
    (h₂ : (81*z^2-H)^2 ≤ 81*z^2*S) : False := by
  let a := 9*(z^2-H)
  let b := 81*z^2-H
  have aCap : a^2 ≤ 81*z^2*S := by
    have m := Int.mul_le_mul_of_nonneg_left h₀ (by decide : (0:Int)≤81)
    dsimp [a]
    grind only
  have bCap : b^2 ≤ 81*z^2*S := h₂
  have upper : (b-a)^2 ≤ 324*z^2*S := by
    have sq : 0≤(b+a)^2 := by
      rw [Int.pow_succ,Int.pow_one]
      exact square_nonneg _
    have eq : (b-a)^2+(b+a)^2=2*a^2+2*b^2 := by grind only
    have bound : 2*a^2+2*b^2 ≤ 4*(81*z^2*S) := by omega
    rw [show (324:Int)*z^2*S=4*(81*z^2*S) by grind only]
    omega
  have lower : 2304*z^2*H ≤ (b-a)^2 := by
    have sq : 0≤(9*z^2-H)^2 := by
      rw [Int.pow_succ,Int.pow_one]
      exact square_nonneg _
    have mult := Int.mul_nonneg (by decide : (0:Int)≤64) sq
    have eq : (b-a)^2-2304*z^2*H=64*(9*z^2-H)^2 := by
      dsimp [a,b]
      grind only
    omega
  have hp : 0<36*z^2 := by
    have pos := Int.mul_pos hz hz
    have hzsq : 0<z^2 := by simpa [Int.pow_succ] using pos
    exact Int.mul_pos (by decide) hzsq
  have cmp : (36*z^2)*(64*H) ≤ (36*z^2)*(9*S) := by
    rw [show (36*z^2)*(64*H)=2304*z^2*H by grind only]
    rw [show (36*z^2)*(9*S)=324*z^2*S by grind only]
    exact Int.le_trans lower upper
  have bad := Int.le_of_mul_le_mul_left cmp hp
  omega

/-- The material objective at z and 3z, with a common squared denominator. -/
theorem material_step {z H : Int} (hz : 0<z) (hH : 0≤H) :
    9*(z^2-H)^2 ≤ (9*z^2-H)^2 ↔ H≤3*z^2 := by
  have zp : 0<z^2 := by simpa [Int.pow_succ] using Int.mul_pos hz hz
  have pos : 0<8*(3*z^2+H) := Int.mul_pos (by decide) (by omega)
  have eq : (9*z^2-H)^2 - 9*(z^2-H)^2 =
      (8*(3*z^2+H))*(3*z^2-H) := by grind only
  constructor
  · intro ok
    have m : (8*(3*z^2+H))*0 ≤ (8*(3*z^2+H))*(3*z^2-H) := by
      rw [Int.mul_zero,←eq]
      omega
    have t := Int.le_of_mul_le_mul_left m pos
    omega
  · intro ok
    have m := Int.mul_nonneg (by omega : 0≤8*(3*z^2+H)) (by omega : 0≤3*z^2-H)
    omega

theorem trace_step {P Q P' Q' : Int} (hP : P'=9*P) (hQ : Q=9*Q') :
    P+Q≤P'+Q' ↔ Q≤9*P := by omega

/-- Verify a clipped sublevel interval from endpoint acceptance and the two
neighbor failures after certifying the two monotone pieces. -/
theorem endpoint_window {f : Int → Int} {lo hi pivot l r cap : Int}
    (sl : ∀ x y, lo≤x → x≤y → y≤pivot → f y≤f x)
    (sr : ∀ x y, pivot≤x → x≤y → y≤hi → f x≤f y)
    (win : lo≤l ∧ l≤pivot ∧ pivot≤r ∧ r≤hi)
    (edges : f l≤cap ∧ f r≤cap)
    (pastl : lo<l → cap<f (l-1)) (pastr : r<hi → cap<f (r+1))
    {x : Int} (domain : lo≤x ∧ x≤hi) :
    f x≤cap ↔ l≤x ∧ x≤r := by
  constructor
  · intro good
    constructor
    · by_cases h : l≤x
      · exact h
      · have t := sl x (l-1) domain.1 (by omega) (by omega)
        have u := pastl (by omega)
        omega
    · by_cases h : x≤r
      · exact h
      · have t := sr (r+1) x (by omega) (by omega) domain.2
        have u := pastr (by omega)
        omega
  · intro good
    by_cases h : x≤pivot
    · exact Int.le_trans (sl l x win.1 good.1 h) edges.1
    · exact Int.le_trans (sr x r (by omega) good.2 win.2.2.2) edges.2

theorem endpoint_empty {f : Int → Int} {lo hi pivot cap x : Int}
    (sl : ∀ i j, lo≤i → i≤j → j≤pivot → f j≤f i)
    (sr : ∀ i j, pivot≤i → i≤j → j≤hi → f i≤f j)
    (bad : cap<f pivot) (domain : lo≤x ∧ x≤hi) : cap<f x := by
  by_cases h : x≤pivot
  · exact Int.lt_of_lt_of_le bad (sl x pivot domain.1 h (by omega))
  · exact Int.lt_of_lt_of_le bad (sr pivot x (by omega) (by omega) domain.2)

/-- The class j=r mod p contributes at most its first hit in a short window.
The hypothesis on first expresses its normalized lift from r. -/
theorem short_hole {p lo hi first j r : Int}
    (pos : 0<p) (short : hi-lo<p)
    (norm : lo≤first ∧ first-lo<p)
    (lift : p∣first-r) (member : p∣j-r)
    (domain : lo≤j ∧ j≤hi) : j=first := by
  obtain ⟨w, hw⟩ := Int.dvd_sub member lift
  rw [show (j-r)-(first-r)=j-first by omega] at hw
  have low : -p<p*w := by omega
  have high : p*w<p := by omega
  have pl : p*(-1)<p*w := by simpa using low
  have ph : p*w<p*1 := by simpa using high
  have wlo := Int.lt_of_mul_lt_mul_left pl (by omega : 0≤p)
  have whi := Int.lt_of_mul_lt_mul_left ph (by omega : 0≤p)
  have zero : w=0 := by omega
  simp [zero] at hw
  omega

/-- Pull a forbidden local digit back to the quotient along a CRT class.
Only a unit of the step modulo p is used. -/
theorem crt_digit {b r m L a s j v u p : Int}
    (hm : m≠0) (origin : b-r=m*a) (step : L=m*s) (inv : p∣s*u-1) :
    (m*p∣(b+L*j-r-m*v)) ↔ (p∣j-(v-a)*u) := by
  have eq : b+L*j-r-m*v=m*(a+s*j-v) := by
    rw [step]
    have id : b+(m*s)*j-r-m*v = b-r+m*(s*j-v) := by grind only
    rw [id,origin]
    grind only
  rw [eq,Int.mul_dvd_mul_iff_left hm]
  constructor
  · intro h
    rw [show j-(v-a)*u=u*(a+s*j-v)-j*(s*u-1) by grind only]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_right h) (Int.dvd_mul_of_dvd_right inv)
  · intro h
    rw [show a+s*j-v=s*(j-(v-a)*u)+(v-a)*(s*u-1) by grind only]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right h) (Int.dvd_mul_of_dvd_right inv)

def In (x lo hi : Int) : Prop := lo≤x ∧ x≤hi

def NoHit (good : Int → Prop) (lo hi : Int) : Prop :=
  ∀ x, In x lo hi → ¬good x

/-- A short interval is covered by a sorted hole list if every point up to
its right endpoint occurs consecutively. Earlier holes can be skipped. -/
def Covers (lo hi : Int) : List Int → Bool
  | [] => decide (hi<lo)
  | j::js => if hi<lo then true else
      if j<lo then Covers lo hi js
      else decide (j=lo) && Covers (lo+1) hi js

theorem covers_sound {holes : List Int} {lo hi x : Int}
    (ok : Covers lo hi holes = true) (hx : In x lo hi) : x∈holes := by
  induction holes generalizing lo with
  | nil =>
    simp [Covers] at ok
    unfold In at hx
    omega
  | cons j js ih =>
    unfold In at hx
    have h : ¬hi<lo := by omega
    by_cases early : j<lo
    · have tail : Covers lo hi js = true := by simpa [Covers,h,early] using ok
      exact List.mem_cons_of_mem j (ih tail hx)
    · simp [Covers,h,early] at ok
      by_cases same : x=j
      · exact List.mem_cons.mpr (Or.inl same)
      · exact List.mem_cons_of_mem j (ih ok.2 (by constructor <;> omega))

theorem quotient_window {L b lo hi j : Int} (pos : 0<L) :
    In (b+L*j) lo hi ↔ In j (-((b-lo)/L)) ((hi-b)/L) := by
  have low : lo≤b+L*j ↔ -j≤(b-lo)/L := by
    rw [Int.le_ediv_iff_mul_le pos]
    rw [show (-j)*L= -(L*j) by grind only]
    omega
  have high : b+L*j≤hi ↔ j≤(hi-b)/L := by
    rw [Int.le_ediv_iff_mul_le pos,Int.mul_comm j L]
    omega
  unfold In
  rw [low,high]
  omega

theorem reject_class {g : Int → Prop} {L b lo hi : Int} {holes : List Int}
    (pos : 0<L) (cover : Covers (-((b-lo)/L)) ((hi-b)/L) holes = true)
    (certified : ∀ j∈holes, ¬g (b+L*j))
    {k : Int} (domain : In k lo hi) (member : L∣k-b) : ¬g k := by
  obtain ⟨j,jEq⟩ := member
  have eq : k=b+L*j := by omega
  have h : In (b+L*j) lo hi := eq ▸ domain
  rw [eq]
  exact certified j (covers_sound cover ((quotient_window pos).mp h))

theorem split_interval {good : Int → Prop} {lo hi c : Int}
    (left : NoHit good lo c) (right : NoHit good (c+1) hi) :
    NoHit good lo hi := by
  intro x hx
  by_cases h : x≤c
  · exact left x ⟨hx.1,h⟩
  · exact right x ⟨by omega,hx.2⟩

/-- A negative proof ignores only the distinguished positive cells. -/
def OnlyAt (good : Int → Int → Prop) (xlo xhi ylo yhi : Int)
    (keep : Int → Int → Prop) : Prop :=
  ∀ x y, In x xlo xhi → In y ylo yhi → good x y → keep x y

theorem split_k {g keep : Int → Int → Prop} {xl xr yl yr c : Int}
    (left : OnlyAt g xl c yl yr keep) (right : OnlyAt g (c+1) xr yl yr keep) :
    OnlyAt g xl xr yl yr keep := by
  intro x y hx hy h
  by_cases a : x≤c
  · exact left x y ⟨hx.1,a⟩ hy h
  · exact right x y ⟨by omega,hx.2⟩ hy h

theorem split_l {g keep : Int → Int → Prop} {xl xr yl yr c : Int}
    (left : OnlyAt g xl xr yl c keep) (right : OnlyAt g xl xr (c+1) yr keep) :
    OnlyAt g xl xr yl yr keep := by
  intro x y hx hy h
  by_cases a : y≤c
  · exact left x y hx ⟨hy.1,a⟩ h
  · exact right x y hx ⟨by omega,hy.2⟩ h

theorem diagonal_slice {xl xr yl yr k l : Int} :
    In k xl xr ∧ In l yl yr ↔
      In k (max xl (k+l-yr)) (min xr (k+l-yl)) := by
  unfold In
  omega

theorem native_strict_guard : (3 : Int)^139536 % 169 = 118 := by
  decide +kernel

end D13Ledger

#print axioms D13Ledger.raw_product
#print axioms D13Ledger.material_gap
#print axioms D13Ledger.material_step
#print axioms D13Ledger.trace_step
#print axioms D13Ledger.endpoint_window
#print axioms D13Ledger.endpoint_empty
#print axioms D13Ledger.short_hole
#print axioms D13Ledger.crt_digit
#print axioms D13Ledger.covers_sound
#print axioms D13Ledger.quotient_window
#print axioms D13Ledger.reject_class
#print axioms D13Ledger.split_k
#print axioms D13Ledger.split_l
#print axioms D13Ledger.diagonal_slice
#print axioms D13Ledger.native_strict_guard
