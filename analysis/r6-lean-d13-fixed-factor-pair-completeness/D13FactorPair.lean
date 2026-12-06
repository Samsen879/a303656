import Std

namespace D13FactorPair

def Floor (n d : Int) : Prop := 0≤d ∧ d^2≤n ∧ n<(d+1)^2

def disc (B M : Int) : Int := (26*B)^2-4*M

def Ends (B V M b v : Int) : Prop :=
  Floor (disc V M) v ∧ (disc B M<0 ∨ Floor (disc B M) b)

def Band (B V M b v l : Int) : Prop :=
  26*V-v≤2*l ∧ (disc B M<0 ∨ 2*l<26*B-b)

private theorem square_nonnegative (x : Int) : 0≤x^2 :=
  Int.pow_nonneg_of_even (by decide)

private theorem square_mono {x y : Int} (xp : 0≤x) (le : x≤y) : x^2≤y^2 := by
  rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
  exact Int.mul_le_mul le le xp (by omega)

private theorem square_pos {x : Int} (xp : 0<x) : 0<x^2 := Int.pow_pos xp

private theorem floor_at {n d z : Int} (h : Floor n d) (zp : 0≤z) :
    z^2≤n ↔ z≤d := by
  constructor
  · intro g
    by_cases l : z≤d
    · exact l
    have q := square_mono (by have := h.1; omega : 0≤d+1) (by omega : d+1≤z)
    have q' := h.2.2
    omega
  · intro l
    exact Int.le_trans (square_mono zp l) h.2.1

private theorem floor_forces_small {W M l h d : Int}
    (lp : 0<l) (ord : l≤h) (eq : l*h=M)
    (wp : 0≤W) (fl : Floor (W^2-4*M) d) : 2*l≤W := by
  have a := Int.mul_le_mul_of_nonneg_left ord (by omega : 0≤l)
  have b : l^2≤M := by
    rw [Int.pow_succ,Int.pow_one]
    omega
  have c := fl.2.1
  have d0 := square_nonnegative d
  by_cases h' : 2*l≤W
  · exact h'
  have w := square_mono (by omega : 0≤W+1) (by omega : W+1≤2*l)
  have e : (W+1)^2=W^2+2*W+1 := by grind only
  have f : (2*l)^2=4*l^2 := by grind only
  omega

private theorem pair_square_form {l h M W : Int}
    (lp : 0<l) (eq : l*h=M) :
    l+h≤W ↔ (W-2*l)^2≤W^2-4*M := by
  have a : l+h≤W ↔ l*(l+h)≤l*W := (Int.mul_le_mul_left lp).symm
  have b : (W-2*l)^2-(W^2-4*M)=4*(l*(l+h)-l*W) := by grind only
  omega

/-- The smaller factor has an exact half-integer interval. The physical
lower edge is strict, including when its discriminant is a square. -/
theorem ordered_height {B V M b v l h : Int}
    (B0 : 0≤B) (V0 : 0≤V) (lp : 0<l) (order : l≤h) (eq : l*h=M)
    (bounds : Ends B V M b v) :
    (26*B<l+h ∧ l+h≤26*V) ↔ Band B V M b v l := by
  have upper : l+h≤26*V ↔ 26*V-v≤2*l := by
    have sm := floor_forces_small lp order eq (by omega : 0≤26*V) bounds.1
    rw [pair_square_form lp eq]
    change (26*V-2*l)^2≤disc V M ↔ _
    rw [floor_at bounds.1 (by omega : 0≤26*V-2*l)]
    omega
  have lower : 26*B<l+h ↔ disc B M<0 ∨ 2*l<26*B-b := by
    rcases bounds.2 with below|fl
    · have g := pair_square_form (W := 26*B) lp eq
      change l+h≤26*B ↔ (26*B-2*l)^2≤disc B M at g
      have nn := square_nonnegative (26*B-2*l)
      omega
    · have sm := floor_forces_small lp order eq (by omega : 0≤26*B) fl
      have z := floor_at fl (by omega : 0≤26*B-2*l)
      have g := pair_square_form (W := 26*B) lp eq
      change l+h≤26*B ↔ (26*B-2*l)^2≤disc B M at g
      have nn := square_nonnegative b
      have bl := fl.2.1
      omega
  unfold Band
  rw [upper,lower, And.comm]

/-- A negative upper discriminant excludes both orders of every pair. -/
theorem negative_top {V M X Y : Int} (xp : 0<X) (yp : 0<Y)
    (eq : X*Y=M) (bad : disc V M<0) : ¬ X+Y≤26*V := by
  intro h
  have a := square_mono (by omega : 0≤X+Y) h
  have b := square_nonnegative (X-Y)
  have e : (X+Y)^2=(X-Y)^2+4*M := by grind only
  unfold disc at bad
  omega

/-- Sorting is used for the height alone. Phase tests use the ordered pair X,Y. -/
theorem sorted_height {B V M b v X Y : Int}
    (B0 : 0≤B) (V0 : 0≤V) (xp : 0<X) (yp : 0<Y) (eq : X*Y=M)
    (bounds : Ends B V M b v) :
    (26*B<X+Y ∧ X+Y≤26*V) ↔ Band B V M b v (min X Y) := by
  by_cases h : X≤Y
  · rw [Int.min_eq_left h]
    exact ordered_height B0 V0 xp h eq bounds
  · have hl : Y≤X := by omega
    rw [Int.min_eq_right hl,Int.add_comm X Y]
    exact ordered_height B0 V0 yp hl (by rwa [Int.mul_comm]) bounds

/-- These are the two numerator tests in the original 3-2i orientation.
T is the fixed allocation product x*J. -/
def OriginalPhase (X Y I T : Int) : Prop :=
  (13 : Int)∣T ∧ (338 : Int)∣5*(Y-X)+12*I ∧ (338 : Int)∣-12*(Y-X)+5*I

/-- Since the original imaginary input I is even, the signed gap has one
exact residue. Sorting the pair before applying this test is invalid. -/
theorem signed_residue {X Y T I : Int} (even : (2 : Int)∣I) :
    OriginalPhase X Y I T ↔ (13 : Int)∣T ∧ (338 : Int)∣Y-X-268*I := by
  constructor
  · rintro ⟨d,⟨k,hk⟩,_⟩
    refine ⟨d,⟨203*k-3*(Y-X)-8*I,?_⟩⟩
    omega
  · rintro ⟨d,⟨k,hk⟩⟩
    obtain ⟨l,hl⟩ := even
    exact ⟨d,⟨5*k+4*I,by omega⟩,⟨-12*k-19*l,by omega⟩⟩

/-- L,R are exact square quotients. X,Y are the physical diagonal contributions,
with X from the left, independently of which is smaller. -/
structure Rows (P Q D E X Y L R : Int) : Prop where
  dpos : 0<D
  epos : 0<E
  reduced : Int.gcd D E=1
  rawLeft : P=D^2*L
  rawRight : Q=E^2*R
  left : X=E^2*L
  right : Y=D^2*R

def Recovered (P X D E : Int) : Prop :=
  0<D ∧ 0<E ∧ Int.gcd D E=1 ∧
    P=(Int.gcd P X : Int)*D^2 ∧ X=(Int.gcd P X : Int)*E^2

/-- A single gcd recovers both reduced denominator squares. Conversely,
an ordered factor pair with these two squares recovers exact quotients. -/
theorem recover_rows {P Q D E X Y : Int} (pp : 0<P) (qp : 0<Q) :
    (∃ L R : Int, Rows P Q D E X Y L R) ↔
    0<X ∧ 0<Y ∧ X*Y=P*Q ∧ Recovered P X D E := by
  constructor
  · rintro ⟨L,R,h⟩
    have hp : 0<D^2*L := h.rawLeft ▸ pp
    have hq : 0<E^2*R := h.rawRight ▸ qp
    have lp := Int.pos_of_mul_pos_right hp (square_pos h.dpos)
    have rp := Int.pos_of_mul_pos_right hq (square_pos h.epos)
    have g : (Int.gcd P X : Int)=L := by
      rw [h.rawLeft,h.left,Int.gcd_mul_right,Int.pow_gcd_pow_of_gcd_eq_one h.reduced,
        Nat.one_mul,Int.natAbs_of_nonneg (by omega)]
    refine ⟨h.left.symm ▸ Int.mul_pos (square_pos h.epos) lp,
      h.right.symm ▸ Int.mul_pos (square_pos h.dpos) rp,?_,h.dpos,h.epos,h.reduced,?_,?_⟩
    · rw [h.rawLeft,h.rawRight,h.left,h.right]
      grind only
    · rw [g,h.rawLeft,Int.mul_comm]
    · rw [g,h.left,Int.mul_comm]
  · rintro ⟨_,_,prod,dp,ep,cp,hp,hx⟩
    let g : Int := Int.gcd P X
    have gn : g≠0 := by
      have v := Int.gcd_pos_of_ne_zero_left X (by omega : P≠0)
      dsimp [g]
      omega
    have e : E^2*Y=D^2*Q := by
      apply Int.eq_of_mul_eq_mul_left gn
      rw [show g*(E^2*Y)=(g*E^2)*Y by grind only,
        show g*(D^2*Q)=(g*D^2)*Q by grind only]
      exact hx.symm ▸ hp.symm ▸ prod
    have dd : E^2∣D^2*Q := ⟨Y,e.symm⟩
    have cop : Int.gcd (E^2) (D^2)=1 :=
      Int.pow_gcd_pow_of_gcd_eq_one (Int.gcd_comm D E ▸ cp)
    have rr := Int.dvd_gcd_mul_iff_dvd_mul.mpr dd
    rw [cop,Int.ofNat_one,Int.one_mul] at rr
    obtain ⟨R,hR⟩ := rr
    have hb : Y=D^2*R := by
      apply Int.eq_of_mul_eq_mul_left (Int.ne_of_gt (square_pos ep))
      rw [e,hR]
      grind only
    exact ⟨g,R,dp,ep,cp,by rw [hp,Int.mul_comm],hR,by rw [hx,Int.mul_comm],hb⟩

private theorem positive_square_injective {x y : Int} (xp : 0<x) (yp : 0<y)
    (eq : x^2=y^2) : x=y := by
  have v : (x-y)*(x+y)=0 := by grind only
  rcases Int.mul_eq_zero.mp v with a|b <;> omega

theorem recovered_unique {P X D E D' E' : Int} (pp : 0<P)
    (h : Recovered P X D E) (h' : Recovered P X D' E') : D=D' ∧ E=E' := by
  have gp := Int.gcd_pos_of_ne_zero_left X (by omega : P≠0)
  have zn : (Int.gcd P X : Int)≠0 := by omega
  exact ⟨positive_square_injective h.1 h'.1
      (Int.eq_of_mul_eq_mul_left zn (h.2.2.2.1.symm.trans h'.2.2.2.1)),
    positive_square_injective h.2.1 h'.2.1
      (Int.eq_of_mul_eq_mul_left zn (h.2.2.2.2.symm.trans h'.2.2.2.2))⟩

/-- The factor-pair search has exactly the same successful triples D,E,U.
The caller's original residue, marker and additional reduction tests remain
attached to those same recovered denominators and actual U. -/
theorem factor_pair_complete (P Q B V b v I T D E U : Int)
    (pp : 0<P) (qp : 0<Q) (B0 : 0≤B) (V0 : 0≤V)
    (window : Ends B V (P*Q) b v) (Ieven : (2 : Int)∣I)
    (original : Int → Int → Int → Prop) :
    (∃ X Y L R : Int, Rows P Q D E X Y L R ∧ X+Y=26*U ∧
      (B<U ∧ U≤V) ∧ OriginalPhase X Y I T ∧ original D E U) ↔
    ∃ X Y : Int, 0<X ∧ 0<Y ∧ X*Y=P*Q ∧ Band B V (P*Q) b v (min X Y) ∧
      Recovered P X D E ∧ X+Y=26*U ∧
      ((13 : Int)∣T ∧ (338 : Int)∣Y-X-268*I) ∧ original D E U := by
  constructor
  · rintro ⟨X,Y,L,R,row,tr,hh,ph,orig⟩
    obtain ⟨xp,yp,xy,re⟩ := (recover_rows pp qp).mp ⟨L,R,row⟩
    have band := (sorted_height B0 V0 xp yp xy window).mp (by omega : 26*B<X+Y ∧ X+Y≤26*V)
    exact ⟨X,Y,xp,yp,xy,band,re,tr,(signed_residue Ieven).mp ph,orig⟩
  · rintro ⟨X,Y,xp,yp,xy,band,re,tr,ph,orig⟩
    obtain ⟨L,R,row⟩ := (recover_rows pp qp).mpr ⟨xp,yp,xy,re⟩
    have ht := (sorted_height B0 V0 xp yp xy window).mpr band
    exact ⟨X,Y,L,R,row,tr,by omega,(signed_residue Ieven).mpr ph,orig⟩

private theorem natural_floor (n : Nat) : ∃ d : Nat, d^2≤n ∧ n<(d+1)^2 := by
  induction n with
  | zero => exact ⟨0,by decide,by decide⟩
  | succ n ih =>
    obtain ⟨d,lo,hi⟩ := ih
    by_cases e : (d+1)^2=n+1
    · refine ⟨d+1,by omega,?_⟩
      have w := Nat.pow_lt_pow_left (show d+1<d+1+1 by omega) (show (2 : Nat)≠0 by decide)
      omega
    · exact ⟨d,by omega,by omega⟩

theorem floor_exists {n : Int} (n0 : 0≤n) : ∃ d : Int, Floor n d := by
  obtain ⟨d,l,h⟩ := natural_floor n.toNat
  have lo := Int.ofNat_le.mpr l
  have hi := Int.ofNat_lt.mpr h
  simp only [Int.natCast_pow,Int.natCast_add,Int.ofNat_one,Int.toNat_of_nonneg n0] at lo hi
  exact ⟨d,by omega,lo,hi⟩

/-- If the upper discriminant is nonnegative, the exact endpoint
certificate exists, including the lower-negative case. -/
theorem ends_exists {B V M : Int} (ok : 0≤disc V M) : ∃ b v : Int, Ends B V M b v := by
  obtain ⟨v,hv⟩ := floor_exists ok
  by_cases b : disc B M<0
  · exact ⟨0,v,hv,Or.inl b⟩
  · obtain ⟨l,hl⟩ := floor_exists (show 0≤disc B M by omega)
    exact ⟨l,v,hv,Or.inr hl⟩

private theorem gap_before_square {k : Int} (k1 : 1<k) (w : Int) : w^2≠k^2-1 := by
  intro same
  let a := if 0≤w then w else -w
  have ap : 0≤a := by unfold a; split <;> omega
  have qa : a^2=w^2 := by unfold a; split <;> grind only
  by_cases small : a≤k-1
  · have t := square_mono ap small
    have b : (k-1)^2=k^2-2*k+1 := by grind only
    omega
  · have t := square_mono (by omega : 0≤k) (by omega : k≤a)
    omega

/-- A multiple-stock gap B²-C² with B/C an integer >1 is never a square. -/
theorem stock_gap_nonsquare {B C k : Int} (C0 : 0<C) (k1 : 1<k) (bc : B=C*k)
    (r : Int) : r^2≠B^2-C^2 := by
  intro h
  have e : r^2=C^2*(k^2-1) := by rw [h,bc]; grind only
  have d := (Int.pow_dvd_pow_iff (by decide : (2 : Nat)≠0)).mp
    (show C^2∣r^2 from ⟨k^2-1,e⟩)
  obtain ⟨w,hw⟩ := d
  have e2 : C^2*w^2=C^2*(k^2-1) := by rw [hw] at e; grind only
  exact gap_before_square k1 w (Int.eq_of_mul_eq_mul_left (Int.ne_of_gt (square_pos C0)) e2)

/-- With the original kind of fixed stock, the lower discriminant is
strictly negative for every allocation. No candidate can lie on U=B. -/
theorem original_bottom {A S B C k x J K t : Int}
    (ab : A+S=B) (de : S-A=C) (C0 : 0<C) (k1 : 1<k) (bc : B=C*k)
    (ak : x*K=A) (jt : J*t=13*S) :
    disc B (((13*x)^2+t^2)*(J^2+K^2))<0 := by
  let z := (13*x)*J-t*K
  let w := x*J
  have mult : w*z=13*(w^2-A*S) := by dsimp [w,z]; grind only
  have dot : (13*x)*K+t*J=13*B := by grind only
  have id : ((13*x)^2+t^2)*(J^2+K^2)=((13*x)*K+t*J)^2+z^2 := by dsimp [z]; grind only
  have nz : z≠0 := by
    intro hz
    have eq : w^2=A*S := by rw [hz,Int.mul_zero] at mult; omega
    have pow : (2*w)^2=B^2-C^2 := by rw [← ab,← de]; grind only
    exact stock_gap_nonsquare C0 k1 bc (2*w) pow
  unfold disc
  rw [id,dot]
  have e : (26*B)^2-4*((13*B)^2+z^2)= -4*z^2 := by grind only
  rw [e]
  have nn := square_nonnegative z
  have nz2 : z^2≠0 := by
    rw [Int.pow_succ,Int.pow_one]
    intro h
    exact (Int.mul_eq_zero.mp h).elim nz nz
  omega

/-- Literal original powers are used only through exact exponent arithmetic. -/
theorem literal_bottom {A S x J K t : Int}
    (ab : A+S=3^92378) (de : S-A=3^22610) (ak : x*K=A) (jt : J*t=13*S) :
    disc (3^92378) (((13*x)^2+t^2)*(J^2+K^2))<0 := by
  have cp : (0 : Int)<3^22610 := Int.pow_pos (by decide)
  have k1 : (1 : Int)<3^69768 := by
    have big := Nat.pow_le_pow_right (by decide : 0<(3 : Nat)) (by decide : 1≤69768)
    have le : (3 : Int)^1≤3^69768 := by simpa only [Int.natCast_pow] using Int.ofNat_le.mpr big
    rw [Int.pow_one] at le
    omega
  have bc : (3 : Int)^92378=3^22610*3^69768 := by rw [← Int.pow_add]
  exact original_bottom ab de cp k1 bc ak jt

/-- Inclusive integer endpoints for the smaller divisor. A reversed
range is empty. The strict bottom edge uses numerator W-b-1. -/
def first (V v : Int) : Int := max 1 ((26*V-v+1)/2)

def last (B M b r : Int) : Int :=
  if disc B M<0 then r else min r ((26*B-b-1)/2)

def indices (L R : Int) : List Nat :=
  List.range' L.toNat (R+1-L).toNat

private theorem in_indices {L R : Int} (L0 : 0≤L) (n : Nat) :
    n ∈ indices L R ↔ L≤(n : Int) ∧ (n : Int)≤R := by
  unfold indices
  have Lnat := Int.toNat_of_nonneg L0
  constructor
  · intro h
    obtain ⟨i,il,hi⟩ := List.mem_range'.mp h
    have len : 0≤R+1-L := by omega
    have alen := Int.toNat_of_nonneg len
    simp at hi
    omega
  · intro ⟨lo,hi⟩
    have len : 0≤R+1-L := by omega
    have alen := Int.toNat_of_nonneg len
    have jl : 0≤(n : Int)-L := by omega
    have nj := Int.toNat_of_nonneg jl
    apply List.mem_range'.mpr
    refine ⟨((n : Int)-L).toNat,by omega,?_⟩
    simp
    omega

def orderedCopies (l h : Int) : List (Int × Int) :=
  if l=h then [(l,h)] else [(l,h),(h,l)]

private theorem in_copies {l h X Y : Int} :
    (X,Y) ∈ orderedCopies l h ↔ (X=l ∧ Y=h) ∨ (X=h ∧ Y=l) := by
  unfold orderedCopies
  split <;> simp_all

/-- The actual finite divisor search starts at the clipped endpoint. -/
def pairMenu (B V M b v r : Int) : List (Int × Int) :=
  (indices (first V v) (last B M b r)).flatMap fun (n : Nat) =>
    let l : Int := n
    if M%l=0 then orderedCopies l (M/l) else []

private theorem in_endpoint {B V M b v r l : Int} (lp : 0<l) :
    (first V v≤l ∧ l≤last B M b r) ↔ l≤r ∧ Band B V M b v l := by
  unfold first last Band
  by_cases neg : disc B M<0
  · simp only [neg,if_true,true_or,and_true,Int.max_le]
    omega
  · simp only [neg,if_false,false_or,Int.le_min,Int.max_le]
    omega

/-- Every list member is a clipped, ordered factor pair, and every such
pair occurs. A divisor contributes at most two labelled pairs. -/
theorem pair_mem {B V M b v r X Y : Int} (rad : Floor M r) :
    (X,Y) ∈ pairMenu B V M b v r ↔
    0<X ∧ 0<Y ∧ X*Y=M ∧ Band B V M b v (min X Y) := by
  have start : 1≤first V v := by unfold first; omega
  constructor
  · intro hit
    obtain ⟨n,hn,ht⟩ := List.mem_flatMap.mp hit
    let l : Int := n
    have ends := (in_indices (by omega : 0≤first V v) n).mp hn
    have lp : 0<l := by dsimp [l]; omega
    have ⟨lim,band⟩ := (in_endpoint lp).mp ends
    change (X,Y) ∈ (if M%l=0 then orderedCopies l (M/l) else []) at ht
    split at ht
    · rename_i hz
      let h := M/l
      have eq : l*h=M := by
        dsimp [h]
        rw [Int.mul_comm,Int.ediv_mul_cancel (Int.dvd_of_emod_eq_zero hz)]
      have ll : l^2≤M := Int.le_trans (square_mono (by omega) lim) rad.2.1
      have ord : l≤h := by
        apply (Int.mul_le_mul_left lp).mp
        rw [eq]
        rw [Int.pow_succ,Int.pow_one] at ll
        exact ll
      rcases in_copies.mp ht with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
      · exact ⟨lp,by omega,eq,by rw [Int.min_eq_left ord]; exact band⟩
      · exact ⟨by omega,lp,by rwa [Int.mul_comm],by rw [Int.min_eq_right ord]; exact band⟩
    · simp at ht
  · rintro ⟨xp,yp,prod,band⟩
    let l := min X Y
    have lp : 0<l := by dsimp [l]; omega
    have lg : ∃ h : Int, l≤h ∧ l*h=M ∧ (X,Y) ∈ orderedCopies l h := by
      by_cases xy : X≤Y
      · refine ⟨Y,?_,?_,?_⟩ <;> dsimp [l] <;> rw [Int.min_eq_left xy]
        · exact xy
        · exact prod
        · exact in_copies.mpr (Or.inl ⟨rfl,rfl⟩)
      · have yx : Y≤X := by omega
        refine ⟨X,?_,?_,?_⟩ <;> dsimp [l] <;> rw [Int.min_eq_right yx]
        · exact yx
        · rwa [Int.mul_comm]
        · exact in_copies.mpr (Or.inr ⟨rfl,rfl⟩)
    obtain ⟨h,lh,eq,xy⟩ := lg
    have ll : l^2≤M := by
      rw [Int.pow_succ,Int.pow_one,← eq]
      exact Int.mul_le_mul_of_nonneg_left lh (by omega)
    have le := (floor_at rad (by omega : 0≤l)).mp ll
    have ends := (in_endpoint lp).mpr ⟨le,band⟩
    apply List.mem_flatMap.mpr
    refine ⟨l.toNat,(in_indices (by omega : 0≤first V v) l.toNat).mpr ?_,?_⟩
    · rwa [Int.toNat_of_nonneg (by omega : 0≤l)]
    · change (X,Y) ∈ (if M%(l.toNat : Int)=0 then
          orderedCopies (l.toNat : Int) (M/(l.toNat : Int)) else [])
      rw [Int.toNat_of_nonneg (by omega : 0≤l)]
      rw [if_pos (Int.emod_eq_zero_of_dvd ⟨h,eq.symm⟩),
        Int.ediv_eq_of_eq_mul_right (by omega : l≠0) eq.symm]
      exact xy

/-- If every clipped ordered pair is rejected by the remaining exact gates,
there is no reduced denominator pair at this allocation and height. -/
theorem menu_reject (P Q B V b v r I T : Int)
    (pp : 0<P) (qp : 0<Q) (B0 : 0≤B) (V0 : 0≤V)
    (window : Ends B V (P*Q) b v) (rad : Floor (P*Q) r) (Ieven : (2 : Int)∣I)
    (original : Int → Int → Int → Prop)
    (reject : ∀ X Y : Int, (X,Y) ∈ pairMenu B V (P*Q) b v r →
      ¬ ∃ D E U : Int, Recovered P X D E ∧ X+Y=26*U ∧
        ((13 : Int)∣T ∧ (338 : Int)∣Y-X-268*I) ∧ original D E U) :
    ¬ ∃ D E U X Y L R : Int, Rows P Q D E X Y L R ∧ X+Y=26*U ∧
      (B<U ∧ U≤V) ∧ OriginalPhase X Y I T ∧ original D E U := by
  rintro ⟨D,E,U,X,Y,L,R,row,tr,he,ph,orig⟩
  obtain ⟨U₁,U₂,xp,yp,prod,band,re,trace,phase,rest⟩ :=
    (factor_pair_complete P Q B V b v I T D E U pp qp B0 V0 window Ieven original).mp
      ⟨X,Y,L,R,row,tr,he,ph,orig⟩
  exact reject U₁ U₂ ((pair_mem rad).mpr ⟨xp,yp,prod,band⟩) ⟨D,E,U,re,trace,phase,rest⟩

def PhysicalHeight (B U : Int) : Prop :=
  0<U ∧ 25+B^2<25+U^2 ∧ 25+U^2≤2*(25+B^2)

/-- The exact physical bound, including its additive 25, is used by the menu. -/
theorem physical_height {B U V : Int} (B0 : 0≤B) (hv : Floor (2*B^2+25) V) :
    PhysicalHeight B U ↔ B<U ∧ U≤V := by
  unfold PhysicalHeight
  constructor
  · rintro ⟨up,low,high⟩
    refine ⟨?_,(floor_at hv (by omega)).mp (by omega)⟩
    by_cases bn : U≤B
    · have h := square_mono (by omega : 0≤U) bn
      omega
    · omega
  · rintro ⟨low,high⟩
    have up : 0<U := by omega
    have sw := square_mono (by omega : 0≤B+1) (by omega : B+1≤U)
    have ew : (B+1)^2=B^2+2*B+1 := by grind only
    have t := (floor_at hv (by omega : 0≤U)).mpr high
    exact ⟨up,by omega,by omega⟩

/-- End-to-end rejection with the original physical inequality. The output
does not require an allocation bound, factorization, or discarded orientation. -/
theorem physical_menu_reject (P Q B V b v r I T : Int)
    (pp : 0<P) (qp : 0<Q) (B0 : 0≤B) (hv : Floor (2*B^2+25) V)
    (window : Ends B V (P*Q) b v) (rad : Floor (P*Q) r) (Ieven : (2 : Int)∣I)
    (original : Int → Int → Int → Prop)
    (reject : ∀ X Y : Int, (X,Y) ∈ pairMenu B V (P*Q) b v r →
      ¬ ∃ D E U : Int, Recovered P X D E ∧ X+Y=26*U ∧
        ((13 : Int)∣T ∧ (338 : Int)∣Y-X-268*I) ∧ original D E U) :
    ¬ ∃ D E U X Y L R : Int, Rows P Q D E X Y L R ∧ X+Y=26*U ∧
      PhysicalHeight B U ∧ OriginalPhase X Y I T ∧ original D E U := by
  rintro ⟨D,E,U,X,Y,L,R,row,tr,he,ph,orig⟩
  exact menu_reject P Q B V b v r I T pp qp B0 hv.1 window rad Ieven original reject
    ⟨D,E,U,X,Y,L,R,row,tr,(physical_height B0 hv).mp he,ph,orig⟩

end D13FactorPair

#print axioms D13FactorPair.ordered_height
#print axioms D13FactorPair.negative_top
#print axioms D13FactorPair.signed_residue
#print axioms D13FactorPair.recover_rows
#print axioms D13FactorPair.recovered_unique
#print axioms D13FactorPair.factor_pair_complete
#print axioms D13FactorPair.ends_exists
#print axioms D13FactorPair.literal_bottom

#print axioms D13FactorPair.pair_mem
#print axioms D13FactorPair.menu_reject

#print axioms D13FactorPair.physical_height
#print axioms D13FactorPair.physical_menu_reject
