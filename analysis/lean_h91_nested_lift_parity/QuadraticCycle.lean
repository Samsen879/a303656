import AffineCycle

namespace AffineCycle.Quadratic

structure Pair where
  x : Int
  y : Int
  deriving DecidableEq

def mul (D : Int) (u v : Pair) : Pair :=
  ⟨u.x*v.x+D*u.y*v.y, u.x*v.y+u.y*v.x⟩

def PairCong (m : Int) (u v : Pair) : Prop :=
  Congr m u.x v.x ∧ Congr m u.y v.y

theorem PairCong.refl (m : Int) (u : Pair) : PairCong m u u := ⟨rfl,rfl⟩

theorem PairCong.trans {m : Int} {u v w : Pair} (h : PairCong m u v) (h' : PairCong m v w) :
    PairCong m u w := ⟨h.1.trans h'.1,h.2.trans h'.2⟩

theorem mul_congr {m D : Int} {u u' v v' : Pair}
    (hu : PairCong m u u') (hv : PairCong m v v') :
    PairCong m (mul D u v) (mul D u' v') :=
  ⟨(hu.1.mul hv.1).add ((Congr.mul (show Congr m D D from rfl) hu.2).mul hv.2),
    (hu.1.mul hv.2).add (hu.2.mul hv.1)⟩

def near (h : Int) (d : Pair) (j : Int) : Pair :=
  ⟨1+j*h*d.x, j*h*d.y⟩

private theorem erase_quadratic {m h a b r : Int} (hh : m ∣ h*h) (he : a-b = (h*h)*r) :
    Congr m a b := by
  rw [congr_iff_dvd, he]
  exact Int.dvd_trans hh (Int.dvd_mul_right _ _)

theorem near_mul {m h : Int} (hh : m ∣ h*h) (D : Int) (d : Pair) (j k : Int) :
    PairCong m (mul D (near h d j) (near h d k)) (near h d (j+k)) := by
  constructor
  · apply erase_quadratic (r := j*k*(d.x*d.x+D*d.y*d.y)) hh
    simp only [near,mul]
    grind
  · apply erase_quadratic (r := j*k*(2*d.x*d.y)) hh
    simp only [near,mul]
    grind

def one : Pair := ⟨1,0⟩

theorem near_inverse {m h : Int} (hh : m ∣ h*h) (D : Int) (d : Pair) :
    PairCong m (mul D (near h d 1) (near h d (-1))) one ∧
    PairCong m (mul D (near h d (-1)) (near h d 1)) one := by
  have h0 : near h d 0 = one := by simp [near,one]
  exact ⟨by simpa only [show 1+(-1 : Int) = 0 by decide,h0] using near_mul hh D d 1 (-1),
    by simpa only [show (-1 : Int)+1 = 0 by decide,h0] using near_mul hh D d (-1) 1⟩

def pow (D : Int) (a : Pair) : Nat → Pair
  | 0 => one
  | n+1 => mul D (pow D a n) a

private theorem pow_near {m h : Int} (hh : m ∣ h*h) (D : Int) (d : Pair) (n : Nat) :
    PairCong m (pow D (near h d 1) n) (near h d n) := by
  induction n with
  | zero => simp only [pow,Int.natCast_zero,near,one,Int.zero_mul,Int.add_zero]; exact PairCong.refl _ _
  | succ n ih =>
    rw [pow, Int.natCast_succ]
    exact (mul_congr ih (PairCong.refl _ _)).trans (near_mul hh D d n 1)

def signed (D h : Int) (d : Pair) : Int → Pair
  | .ofNat n => pow D (near h d 1) n
  | .negSucc n => pow D (near h d (-1)) (n+1)

private theorem near_neg (h : Int) (d : Pair) (j : Int) :
    near h ⟨-d.x,-d.y⟩ j = near h d (-j) := by
  unfold near
  congr 1 <;> grind

/-- Signed powers in the quadratic integer pair multiplication. -/
theorem signed_near {m h : Int} (hh : m ∣ h*h) (D : Int) (d : Pair) (j : Int) :
    PairCong m (signed D h d j) (near h d j) := by
  cases j with
  | ofNat n => exact pow_near hh D d n
  | negSucc n =>
    have hInv := pow_near hh D ⟨-d.x,-d.y⟩ (n+1)
    rw [near_neg,near_neg] at hInv
    simpa only [signed,Int.negSucc_eq,Int.natCast_succ] using hInv

/-- The exact quadratic-pair model for advancing a signed number of steps. -/
def advance (D h : Int) (base d : Pair) (j : Int) : Pair :=
  mul D base (signed D h d j)

def ySlope (base d : Pair) : Int := base.x*d.y+base.y*d.x

theorem y_cycle {m h D : Int} {base d : Pair} {orbit : Int → Pair}
    (hh : m ∣ h*h) (hOrbit : ∀ j, PairCong m (orbit j) (advance D h base d j)) (j : Int) :
    Congr m (orbit j).y (affine h base.y (ySlope base d) j) := by
  have ht := ((hOrbit j).trans (mul_congr (PairCong.refl m base) (signed_near hh D d j))).2
  have he : (mul D base (near h d j)).y = affine h base.y (ySlope base d) j := by
    simp only [mul,near,affine,ySlope]
    grind
  exact he ▸ ht

/-- The integer observable used by the H91 rows. -/
def W (z : Int) : Int := 100*(z*z)*(z*z)+36*(z*z)+5

def Wprime (z : Int) : Int := 400*(z*z*z)+72*z

theorem W_congr {m x y : Int} (h : Congr m x y) : Congr m (W x) (W y) := by
  have h2 := h.mul h
  exact (((Congr.mul (show Congr m 100 100 from rfl) h2).mul h2).add
    (Congr.mul (show Congr m 36 36 from rfl) h2)).add (show Congr m 5 5 from rfl)

theorem W_affine {m h : Int} (hh : m ∣ h*h) (z b j : Int) :
    Congr m (W (affine h z b j)) (affine h (W z) (Wprime z*b) j) := by
  let t := j*h*b
  apply erase_quadratic (r := j*b*(j*b)*(600*z*z+400*z*t+100*t*t+36)) hh
  unfold t W Wprime affine
  grind

/-- For an exact reduced orbit, two divided samples give the whole H91 affine cycle. -/
theorem observable_from_samples {p h D A B : Int} {base d : Pair} {orbit : Int → Pair}
    (hh : p*h ∣ h*h)
    (hOrbit : ∀ j, PairCong (p*h) (orbit j) (advance D h base d j))
    (h0 : Congr (p*h) (W (orbit 0).y) (h*A)) (h1 : Congr (p*h) (W (orbit 1).y) (h*B))
    (j : Int) :
    Congr (p*h) (W (orbit j).y) (h*(A+j*(B-A))) :=
  affine_from_samples
    (fun i => (W_congr (y_cycle hh hOrbit i)).trans (W_affine hh base.y (ySlope base d) i)) h0 h1 j

end AffineCycle.Quadratic
