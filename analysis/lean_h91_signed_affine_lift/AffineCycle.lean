import Std

namespace AffineCycle

def Congr (m a b : Int) : Prop := a%m = b%m

instance (m a b : Int) : Decidable (Congr m a b) :=
  inferInstanceAs (Decidable (a%m = b%m))

theorem congr_iff_dvd {m a b : Int} : Congr m a b ↔ m ∣ a-b :=
  Int.emod_eq_emod_iff_emod_sub_eq_zero.trans Int.dvd_iff_emod_eq_zero.symm

theorem Congr.symm {m a b : Int} (h : Congr m a b) : Congr m b a :=
  Eq.symm h

theorem Congr.trans {m a b c : Int} (h : Congr m a b) (h' : Congr m b c) : Congr m a c :=
  Eq.trans h h'

theorem Congr.add {m a b c d : Int} (h : Congr m a b) (h' : Congr m c d) :
    Congr m (a+c) (b+d) := by
  unfold Congr at *
  rw [Int.add_emod a c, Int.add_emod b d, h, h']

theorem Congr.sub {m a b c d : Int} (h : Congr m a b) (h' : Congr m c d) :
    Congr m (a-c) (b-d) := by
  unfold Congr at *
  rw [Int.sub_emod a c, Int.sub_emod b d, h, h']

theorem Congr.mul {m a b c d : Int} (h : Congr m a b) (h' : Congr m c d) :
    Congr m (a*c) (b*d) := by
  unfold Congr at *
  rw [Int.mul_emod a c, Int.mul_emod b d, h, h']

/-- The first-order expansion applies at every positive depth. -/
theorem depth_square_zero (p : Int) {e : Nat} (he : 1 ≤ e) : p^(e+1) ∣ p^e*p^e := by
  refine ⟨p^(e-1), ?_⟩
  rw [← Int.pow_add p e e, ← Int.pow_add p (e+1) (e-1)]
  congr 1
  omega

def affine (h base slope j : Int) : Int := base+j*h*slope

/-- Multiplication drops the quadratic error when h² vanishes modulo m. -/
theorem affine_mul {m h : Int} (hh : m ∣ h*h) (a b c d j : Int) :
    Congr m (affine h a b j * affine h c d j) (affine h (a*c) (a*d+b*c) j) := by
  apply congr_iff_dvd.mpr
  obtain ⟨t, ht⟩ := hh
  refine ⟨j*j*b*d*t, ?_⟩
  calc
    affine h a b j * affine h c d j - affine h (a*c) (a*d+b*c) j =
        (h*h)*(j*j*b*d) := by unfold affine; grind
    _ = m*(j*j*b*d*t) := by rw [ht]; ac_rfl

private theorem near_one_mul {m h : Int} (hh : m ∣ h*h) (j k : Int) :
    Congr m ((1+j*h)*(1+k*h)) (1+(j+k)*h) := by
  apply congr_iff_dvd.mpr
  obtain ⟨t,ht⟩ := hh
  refine ⟨j*k*t, ?_⟩
  calc
    (1+j*h)*(1+k*h) - (1+(j+k)*h) = (h*h)*(j*k) := by grind
    _ = m*(j*k*t) := by rw [ht]; ac_rfl

private theorem pow_affine {m a : Int} (ha : m ∣ a*a) (n : Nat) :
    Congr m ((1+a)^n) (1+(n : Int)*a) := by
  induction n with
  | zero => simp only [Int.pow_zero, Int.natCast_zero, Int.zero_mul, Int.add_zero]; rfl
  | succ n ih =>
    rw [Int.pow_succ, Int.natCast_succ]
    exact (Congr.mul ih rfl).trans (by simpa only [Int.one_mul] using near_one_mul ha n 1)

/-- Negative exponents use an explicitly supplied inverse representative. -/
def signedPow (base inverse : Int) : Int → Int
  | .ofNat n => base^n
  | .negSucc n => inverse^(n+1)

/-- The representative used at negative exponents really is an inverse. -/
theorem inverse_near_one {m a : Int} (ha : m ∣ a*a) :
    Congr m ((1+a)*(1-a)) 1 := by
  simpa only [Int.one_mul, Int.neg_mul, Int.add_neg_eq_sub, Int.sub_self, Int.zero_mul, Int.add_zero]
    using near_one_mul ha 1 (-1)

theorem signedPow_square_zero {m a : Int} (ha : m ∣ a*a) (j : Int) :
    Congr m (signedPow (1+a) (1-a) j) (1+j*a) := by
  cases j with
  | ofNat n => exact pow_affine ha n
  | negSucc n =>
    have hNeg : m ∣ (-a)*(-a) := by rw [show (-a)*(-a) = a*a by grind]; exact ha
    simpa [signedPow, Int.negSucc_eq, Int.natCast_succ, Int.mul_neg, Int.neg_mul,
      Int.add_neg_eq_sub] using pow_affine hNeg (n+1)

/-- For each signed exponent the literal integer representative is affine modulo p^(e+1). -/
theorem signedPow_depth (p d : Int) {e : Nat} (he : 1 ≤ e) (j : Int) :
    Congr (p^(e+1)) (signedPow (1+p^e*d) (1-p^e*d) j) (1+j*p^e*d) := by
  have hm := depth_square_zero p he
  have hh : p^(e+1) ∣ (p^e*d)*(p^e*d) := by
    rw [show (p^e*d)*(p^e*d) = (p^e*p^e)*(d*d) by ac_rfl]
    exact Int.dvd_trans hm (Int.dvd_mul_right _ _)
  simpa only [Int.mul_assoc] using signedPow_square_zero hh j

theorem unit_affine_zero {p A slope inverse j : Int}
    (hi : Congr p (slope*inverse) 1) :
    Congr p (A+j*slope) 0 ↔ Congr p j (-(A*inverse)) := by
  constructor
  · intro h
    have hM := Congr.mul (m := p) h (show Congr p inverse inverse from rfl)
    have hI := Congr.mul (m := p) (show Congr p j j from rfl) hi
    have hSum := Congr.add (m := p) (show Congr p (A*inverse) (A*inverse) from rfl) hI
    rw [show (A+j*slope)*inverse = A*inverse+j*(slope*inverse) by grind,
      Int.zero_mul] at hM
    rw [Int.mul_one] at hSum
    have hSub := Congr.sub (hSum.symm.trans hM) (show Congr p (A*inverse) (A*inverse) from rfl)
    rwa [show A*inverse+j-A*inverse = j by grind, Int.zero_sub] at hSub
  · intro h
    have hM := Congr.mul (m := p) h (show Congr p slope slope from rfl)
    rw [show -(A*inverse)*slope = (-A)*(slope*inverse) by grind] at hM
    have hI := Congr.mul (m := p) (show Congr p (-A) (-A) from rfl) hi
    rw [Int.mul_one] at hI
    have hAdd := Congr.add (show Congr p A A from rfl) (hM.trans hI)
    rwa [show A+(-A) = 0 by omega] at hAdd

def digit (p A inverse : Int) : Int := (-(A*inverse))%p

private theorem scale_zero_iff {p h x : Int} (hh : h ≠ 0) :
    Congr (p*h) (h*x) 0 ↔ Congr p x 0 := by
  simp only [congr_iff_dvd, Int.sub_zero]
  rw [Int.mul_comm p h, Int.mul_dvd_mul_iff_left hh]

/-- A scaled affine value vanishes at exactly one congruence class of signed steps. -/
theorem affine_lift_iff {p h A slope inverse : Int} {F : Int → Int}
    (hh : h ≠ 0) (hi : Congr p (slope*inverse) 1)
    (hF : ∀ j, Congr (p*h) (F j) (h*(A+j*slope))) (j : Int) :
    Congr (p*h) (F j) 0 ↔ j%p = digit p A inverse := by
  have hs : Congr (p*h) (F j) 0 ↔ Congr (p*h) (h*(A+j*slope)) 0 :=
    ⟨fun k => (hF j).symm.trans k, fun k => (hF j).trans k⟩
  exact hs.trans (scale_zero_iff hh |>.trans (unit_affine_zero hi))

theorem unique_canonical_lift {p h A slope inverse : Int} {F : Int → Int}
    (hp : 0 < p) (hh : h ≠ 0) (hi : Congr p (slope*inverse) 1)
    (hF : ∀ j, Congr (p*h) (F j) (h*(A+j*slope))) :
    let r := digit p A inverse
    0 ≤ r ∧ r < p ∧ Congr (p*h) (F r) 0 ∧
      ∀ j, 0 ≤ j → j < p → Congr (p*h) (F j) 0 → j = r := by
  refine ⟨Int.emod_nonneg _ (by omega), Int.emod_lt_of_pos _ hp,
    (affine_lift_iff hh hi hF _).mpr (Int.emod_emod _ _), ?_⟩
  intro j hj ht hjF
  exact (Int.emod_eq_of_lt hj ht).symm.trans ((affine_lift_iff hh hi hF j).mp hjF)

/-- Two exact divided samples determine all values of an already affine cycle. -/
theorem affine_from_samples {m h base slope A B : Int} {F : Int → Int}
    (hF : ∀ j, Congr m (F j) (affine h base slope j))
    (h0 : Congr m (F 0) (h*A)) (h1 : Congr m (F 1) (h*B)) (j : Int) :
    Congr m (F j) (h*(A+j*(B-A))) := by
  have ha := (hF 0).symm.trans h0
  have hb := (hF 1).symm.trans h1
  simp only [affine, Int.zero_mul, Int.add_zero] at ha
  simp only [affine, Int.one_mul] at hb
  have hs := Congr.sub hb ha
  rw [show base+h*slope-base = h*slope by omega,
    show h*B-h*A = h*(B-A) by grind] at hs
  have hPred := Congr.add ha (Congr.mul (show Congr m j j from rfl) hs)
  rw [show base+j*(h*slope) = affine h base slope j by unfold affine; ac_rfl,
    show h*A+j*(h*(B-A)) = h*(A+j*(B-A)) by grind] at hPred
  exact (hF j).trans hPred

def lower (period residue L : Int) : Int := -((residue-L)/period)
def upper (period residue U : Int) : Int := (U-residue)/period

theorem interval_coordinates {m r L U k : Int} (hm : 0 < m) :
    (L ≤ r+m*k ∧ r+m*k ≤ U) ↔ lower m r L ≤ k ∧ k ≤ upper m r U := by
  have hl := Int.le_ediv_iff_mul_le (a := -k) (b := r-L) hm
  have hu := Int.le_ediv_iff_mul_le (a := k) (b := U-r) hm
  rw [Int.neg_mul, Int.mul_comm k m] at hl
  rw [Int.mul_comm k m] at hu
  unfold lower upper
  omega

theorem interval_class_iff {m r L U : Int} (hm : 0 < m) :
    (∃ x : Int, L ≤ x ∧ x ≤ U ∧ Congr m x r) ↔ lower m r L ≤ upper m r U := by
  constructor
  · rintro ⟨x,hL,hU,hx⟩
    obtain ⟨k,hk⟩ := congr_iff_dvd.mp hx
    have he : x = r+m*k := by omega
    rw [he] at hL hU
    obtain ⟨hl,hu⟩ := (interval_coordinates hm).mp ⟨hL,hU⟩
    omega
  · intro h
    have hcut := (interval_coordinates hm (k := lower m r L)).mpr ⟨Int.le_refl _,h⟩
    refine ⟨r+m*lower m r L,hcut.1,hcut.2,congr_iff_dvd.mpr ⟨lower m r L,?_⟩⟩
    omega

private theorem class_dilation {T p a j r : Int} (hT : T ≠ 0) :
    Congr (T*p) (a+T*j) (a+T*r) ↔ Congr p j r := by
  simp only [congr_iff_dvd]
  rw [show a+T*j-(a+T*r) = T*(j-r) by grind, Int.mul_dvd_mul_iff_left hT]

/-- The affine root lifts a parent a + T*j to one class modulo T*p. -/
theorem lift_window_iff {p h A slope inverse T a L U : Int} {F : Int → Int}
    (hp : 0 < p) (hT : 0 < T) (hh : h ≠ 0) (hi : Congr p (slope*inverse) 1)
    (hF : ∀ j, Congr (p*h) (F j) (h*(A+j*slope))) :
    let r := a+T*digit p A inverse
    (∃ j : Int, L ≤ a+T*j ∧ a+T*j ≤ U ∧ Congr (p*h) (F j) 0) ↔
      lower (T*p) r L ≤ upper (T*p) r U := by
  let d := digit p A inverse
  let r := a+T*d
  have hRoot (j : Int) : Congr (p*h) (F j) 0 ↔ Congr (T*p) (a+T*j) r := by
    rw [affine_lift_iff hh hi hF, class_dilation (by omega : T ≠ 0)]
    unfold Congr d digit
    rw [Int.emod_emod]
  change _ ↔ lower (T*p) r L ≤ upper (T*p) r U
  rw [← interval_class_iff (Int.mul_pos hT hp)]
  constructor
  · rintro ⟨j,hl,hu,hj⟩
    exact ⟨a+T*j,hl,hu,(hRoot j).mp hj⟩
  · rintro ⟨x,hl,hu,hx⟩
    obtain ⟨t,ht⟩ := congr_iff_dvd.mp hx
    have he : a+T*(d+p*t) = x := by
      have h' : x = r+(T*p)*t := by omega
      rw [h']
      unfold r
      grind
    exact ⟨d+p*t,he ▸ hl,he ▸ hu,(hRoot _).mpr (he ▸ hx)⟩

/-- This uses true Euclidean ceiling and floor for arbitrary signed endpoints. -/
theorem lift_window_empty_iff {p h A slope inverse T a L U : Int} {F : Int → Int}
    (hp : 0 < p) (hT : 0 < T) (hh : h ≠ 0) (hi : Congr p (slope*inverse) 1)
    (hF : ∀ j, Congr (p*h) (F j) (h*(A+j*slope))) :
    let r := a+T*digit p A inverse
    (¬ ∃ j : Int, L ≤ a+T*j ∧ a+T*j ≤ U ∧ Congr (p*h) (F j) 0) ↔
      upper (T*p) r U < lower (T*p) r L := by
  simp only [lift_window_iff hp hT hh hi hF, Int.not_le]

/-- A nonzero reduced coefficient certifies divisibility by h and excludes p*h. -/
theorem exact_scale_from_residue {p h v r : Int} (hh : h ≠ 0) (hr : r%p ≠ 0)
    (hv : Congr (p*h) v (h*r)) : h ∣ v ∧ ¬ p*h ∣ v := by
  obtain ⟨t,ht⟩ := congr_iff_dvd.mp hv
  refine ⟨⟨r+p*t, ?_⟩, ?_⟩
  · rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm h p]
    omega
  · intro hd
    have hs : Congr (p*h) (h*r) 0 := hv.symm.trans (congr_iff_dvd.mpr (by simpa using hd))
    have hr0 := (scale_zero_iff hh).mp hs
    exact hr (by simpa [Congr] using hr0)

/-- At h=p, a nonzero reduced coefficient certifies exactly one factor of p. -/
theorem exact_one_from_residue {p v r : Int} (hp : 0 < p) (hr : r%p ≠ 0)
    (hv : Congr (p*p) v (p*r)) : p ∣ v ∧ ¬ p*p ∣ v :=
  exact_scale_from_residue (by omega) hr hv

end AffineCycle
