import TwoRadicand

namespace ReceiverReconstruction

open TwoRadicand

structure Receiver where
  A : Int
  S : Int
  B : Int
  gap : Int
  U : Int

def Receiver.sigma (r : Receiver) : Int := 26*(r.U-r.B)
def Receiver.balanced (r : Receiver) : Prop := r.B = r.A+r.S ∧ r.gap = r.S-r.A

structure Bounds where
  lo : Int
  hi : Int

def Bounds.Contains (w : Bounds) (x : Int) : Prop := w.lo ≤ x ∧ x ≤ w.hi

/-- An exact S-side input with its original trace and two physical cuts. -/
structure SSide (r : Receiver) (tWindow vWindow : Bounds) (T d t : Int) : Prop where
  dPositive : 0 < d
  tPositive : 0 < t
  product : d*t = r.S
  trace_eq : T = t-13*d
  tracePositive : 0 < T
  tInWindow : tWindow.Contains t
  vInWindow : vWindow.Contains (t+13*d)

structure SignedRootsAt (r : Receiver) (window : Bounds) (T L M : Int) : Prop where
  tracePositive : 0 < T
  inWindow : window.Contains L
  lowerNegative : L < 0
  upperPositive : 0 < M
  sumPositive : 0 < M+L
  lowerSquare : L*L = lower r.sigma T
  upperSquare : M*M = upper r.A r.sigma T
  aIntegral : 26 ∣ M-L
  bIntegral : 2 ∣ M+L

structure ReceiverRoots (r : Receiver) (window : Bounds) (T L M : Int) : Prop
    extends SignedRootsAt r window T L M where
  xIntegral : 26 ∣ 3*L+2*T
  yIntegral : 26 ∣ 3*T-2*L

def norm (x y : Int) : Int := x*x+y*y

/-- The corner order is base, A-edge, S-edge, and opposite corner. -/
def CornerNorms (r : Receiver) (a d x y : Int) : Prop :=
  2*norm x y = r.U-r.B ∧
  2*norm (x+3*a) (y-2*a) = r.U-r.gap ∧
  2*norm (x+2*d) (y+3*d) = r.U+r.gap ∧
  2*norm (x+3*a+2*d) (y-2*a+3*d) = r.U+r.B

structure FrameData (r : Receiver) (window : Bounds) (T L M a b x y : Int) : Prop where
  tracePositive : 0 < T
  aPositive : 0 < a
  bPositive : 0 < b
  product : a*b = r.A
  inWindow : window.Contains L
  lowerNegative : L < 0
  lower_eq : L = b-13*a
  upper_eq : M = b+13*a
  x_eq : 26*x = 3*L+2*T
  y_eq : 26*y = 3*T-2*L
  baseNorm : 2*norm x y = r.U-r.B

def FrameAt (r : Receiver) (window : Bounds) (T L M : Int) : Prop :=
  ∃ a b x y : Int, FrameData r window T L M a b x y

structure AxisData (r : Receiver) (window : Bounds) (T L M d a b x y : Int) : Prop
    extends FrameData r window T L M a b x y where
  corners : CornerNorms r a d x y

def AxisAt (r : Receiver) (window : Bounds) (T L M d : Int) : Prop :=
  ∃ a b x y : Int, AxisData r window T L M d a b x y

private theorem same_sign_square {v w : Int} (h : v*v = w*w) (hs : v+w ≠ 0) :
    v = w := by
  have hp : (v-w)*(v+w) = 0 := by grind
  rcases Int.mul_eq_zero.mp hp with h | h
  · omega
  · exact False.elim (hs h)

theorem exact_signed_factors {r : Receiver} {window : Bounds} {T L M : Int}
    (h : SignedRootsAt r window T L M) :
    ∃ a b : Int, 0 < a ∧ 0 < b ∧ a*b = r.A ∧ L = b-13*a ∧ M = b+13*a := by
  have hinv : SignedInverse r.A r.sigma T window.lo window.hi :=
    ⟨h.tracePositive,L,M,h.inWindow.1,h.inWindow.2,h.lowerNegative,h.upperPositive,
      h.sumPositive,h.lowerSquare,h.upperSquare,h.aIntegral,h.bIntegral⟩
  obtain ⟨_,a,b,ha,hb,hab,_,_,hsg,hcircle⟩ := (aSide_iff_signedInverse ..).mpr hinv
  have hLow : L*L = (b-13*a)*(b-13*a) := by
    rw [h.lowerSquare]
    unfold lower
    omega
  have hL : L = b-13*a := same_sign_square hLow (by have := h.lowerNegative; omega)
  have hHigh : M*M = (b+13*a)*(b+13*a) := by
    rw [h.upperSquare]
    unfold upper lower
    grind
  have hM : M = b+13*a := same_sign_square hHigh (by have := h.upperPositive; omega)
  exact ⟨a,b,ha,hb,hab,hL,hM⟩

private theorem square_circle_of_coordinates {L T x y : Int}
    (hx : 26*x = 3*L+2*T) (hy : 26*y = 3*T-2*L) :
    L*L+T*T = 26*(2*norm x y) := by
  have hl : L = 2*(3*x-2*y) := by omega
  have ht : T = 2*(2*x+3*y) := by omega
  rw [hl,ht]
  unfold norm
  grind

theorem sSide_auxiliary_square {r : Receiver} {tWindow vWindow : Bounds} {T d t : Int}
    (h : SSide r tWindow vWindow T d t) : (t+13*d)*(t+13*d) = T*T+52*r.S := by
  rw [h.trace_eq,← h.product]
  grind

theorem corner_norms {r : Receiver} {tWindow vWindow : Bounds} {T d t a b x y : Int}
    (hr : r.balanced) (hs : SSide r tWindow vWindow T d t)
    (hab : a*b = r.A) (hL : 2*(3*x-2*y) = b-13*a)
    (hT : 2*(2*x+3*y) = T) (h0 : 2*norm x y = r.U-r.B) :
    CornerNorms r a d x y := by
  have hA : 2*norm (x+3*a) (y-2*a) = 2*norm x y+2*(a*b) := by
    calc
      2*norm (x+3*a) (y-2*a) = 2*norm x y+2*a*(2*(3*x-2*y))+26*a*a := by unfold norm; grind
      _ = 2*norm x y+2*(a*b) := by rw [hL]; grind
  have hS : 2*norm (x+2*d) (y+3*d) = 2*norm x y+2*(d*t) := by
    calc
      2*norm (x+2*d) (y+3*d) = 2*norm x y+2*d*(2*(2*x+3*y))+26*d*d := by unfold norm; grind
      _ = 2*norm x y+2*(d*t) := by rw [hT,hs.trace_eq]; grind
  have hBoth : 2*norm (x+3*a+2*d) (y-2*a+3*d) =
      2*norm (x+3*a) (y-2*a)+2*norm (x+2*d) (y+3*d)-2*norm x y := by
    unfold norm
    grind
  rw [hA,hS,hab,hs.product,h0] at hBoth
  rw [hab,h0] at hA
  rw [hs.product,h0] at hS
  obtain ⟨hB,hG⟩ := hr
  exact ⟨h0,by omega,by omega,by omega⟩

/-- At a fixed trace, the actual signed roots and coordinate divisions
are equivalent to the positive A-side factors in the original receiver. -/
theorem receiver_roots_iff_frameAt {r : Receiver} {window : Bounds} {T L M : Int} :
    ReceiverRoots r window T L M ↔ FrameAt r window T L M := by
  constructor
  · intro h
    obtain ⟨a,b,ha,hb,hab,hL,hM⟩ := exact_signed_factors h.toSignedRootsAt
    obtain ⟨x,hx⟩ := h.xIntegral
    obtain ⟨y,hy⟩ := h.yIntegral
    have hCircle : L*L+T*T = r.sigma := by
      have hsq := h.lowerSquare
      unfold lower at hsq
      omega
    have hNorm0 : 2*norm x y = r.U-r.B := by
      have hq := square_circle_of_coordinates hx.symm hy.symm
      apply Int.eq_of_mul_eq_mul_left (by decide : (26:Int) ≠ 0)
      rw [← hq,hCircle,Receiver.sigma]
    exact ⟨a,b,x,y,h.tracePositive,ha,hb,hab,h.inWindow,h.lowerNegative,hL,hM,
      hx.symm,hy.symm,hNorm0⟩
  · rintro ⟨a,b,x,y,h⟩
    have hCircle : L*L+T*T = r.sigma := by
      rw [square_circle_of_coordinates h.x_eq h.y_eq,h.baseNorm,Receiver.sigma]
    have hLower : L*L = lower r.sigma T := by unfold lower; omega
    have hUpper : M*M = upper r.A r.sigma T := by
      rw [h.upper_eq]
      unfold upper
      rw [← hLower,h.lower_eq,← h.product]
      grind
    have ha := h.aPositive
    have hb := h.bPositive
    have hL := h.lower_eq
    have hM := h.upper_eq
    exact ⟨⟨h.tracePositive,h.inWindow,h.lowerNegative,by omega,by omega,hLower,hUpper,
      ⟨a,by omega⟩,⟨b,by omega⟩⟩,⟨x,h.x_eq.symm⟩,⟨y,h.y_eq.symm⟩⟩

theorem aSide_admissible_iff (r : Receiver) (window : Bounds) (T : Int) :
    (∃ L M : Int, ReceiverRoots r window T L M) ↔ (∃ L M : Int, FrameAt r window T L M) := by
  simp only [receiver_roots_iff_frameAt]

/-- An exact, positive S-side with its cuts adds all four original
norm equations to the same A-side at the same receiver. -/
theorem receiver_roots_iff_axisAt {r : Receiver} {window tWindow vWindow : Bounds}
    {T L M d t : Int} (hr : r.balanced) (hs : SSide r tWindow vWindow T d t) :
    ReceiverRoots r window T L M ↔ AxisAt r window T L M d := by
  rw [receiver_roots_iff_frameAt]
  constructor
  · rintro ⟨a,b,x,y,h⟩
    have hx := h.x_eq
    have hy := h.y_eq
    have hL := h.lower_eq
    have hl : 2*(3*x-2*y) = b-13*a := by omega
    have ht : 2*(2*x+3*y) = T := by omega
    exact ⟨a,b,x,y,h,corner_norms hr hs h.product hl ht h.baseNorm⟩
  · rintro ⟨a,b,x,y,h⟩
    exact ⟨a,b,x,y,h.toFrameData⟩

theorem frame_eq_divisions {r : Receiver} {window : Bounds} {T L M a b x y : Int}
    (h : FrameData r window T L M a b x y) :
    (M-L)/26 = a ∧ (M+L)/2 = b ∧ (3*L+2*T)/26 = x ∧ (3*T-2*L)/26 = y := by
  have hL := h.lower_eq
  have hM := h.upper_eq
  exact ⟨Int.ediv_eq_of_eq_mul_right (by decide) (by omega),
    Int.ediv_eq_of_eq_mul_right (by decide) (by omega),
    Int.ediv_eq_of_eq_mul_right (by decide) h.x_eq.symm,
    Int.ediv_eq_of_eq_mul_right (by decide) h.y_eq.symm⟩

end ReceiverReconstruction

#print axioms ReceiverReconstruction.exact_signed_factors
#print axioms ReceiverReconstruction.sSide_auxiliary_square
#print axioms ReceiverReconstruction.corner_norms
#print axioms ReceiverReconstruction.receiver_roots_iff_axisAt
#print axioms ReceiverReconstruction.aSide_admissible_iff
#print axioms ReceiverReconstruction.frame_eq_divisions
#print axioms ReceiverReconstruction.receiver_roots_iff_frameAt
