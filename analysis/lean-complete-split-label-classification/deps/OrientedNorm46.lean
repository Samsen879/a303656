import FiniteLehmer3560

namespace OrientedNorm46

open PellReduction3558 (Pair walk walk_succ)

def norm (p : Pair) : Int := p.1*p.1+46*(p.2*p.2)

def gamma (p : Pair) : Pair := (-21*p.1-92*p.2,2*p.1-21*p.2)
def numerator (p : Pair) : Pair := (-21*p.1+92*p.2,-2*p.1-21*p.2)
def divideGamma (p : Pair) : Pair := ((numerator p).1/625,(numerator p).2/625)

abbrev Oriented (p : Pair) : Prop := (2*p.1+21*p.2)%5=0
abbrev PrimitiveY (p : Pair) : Prop := p.2%5≠0

/-- A cancellation rule modulo the base lifts through every exact base power. -/
theorem cancel_power (p : Int) (hp : p ≠ 0)
    (cancel : ∀ {a b : Int}, a%p≠0 → p ∣ a*b → p ∣ b)
    (n : Nat) {a b : Int} (ha : a%p≠0) (h : p^n ∣ a*b) :
    p^n ∣ b := by
  induction n generalizing b with
  | zero => simp
  | succ n ih =>
    have hd : p ∣ p^(n+1) := ⟨p^n,by rw [Int.pow_succ,Int.mul_comm]⟩
    obtain ⟨z,hz⟩ := cancel ha (Int.dvd_trans hd h)
    have hswap : a*b=p*(a*z) := by rw [hz]; ac_rfl
    have hd0 : p*p^n ∣ p*(a*z) := by
      rw [← hswap,Int.mul_comm p,← Int.pow_succ]
      exact h
    have hsub := Int.dvd_of_mul_dvd_mul_left hp hd0
    have next := Int.mul_dvd_mul_left p (ih hsub)
    rw [hz,Int.pow_succ,Int.mul_comm (p^n)]
    exact next

private theorem cancel_five {a b : Int} (ha : a%5≠0) (h : (5:Int) ∣ a*b) :
    (5:Int) ∣ b := by
  have hr : ((a%5)*(b%5))%5=0 := by
    rw [← Int.mul_emod]
    exact Int.emod_eq_zero_of_dvd h
  have alo := Int.emod_nonneg a (by decide : (5:Int) ≠ 0)
  have ahi := Int.emod_lt_of_pos a (by decide : 0 < (5:Int))
  have blo := Int.emod_nonneg b (by decide : (5:Int) ≠ 0)
  have bhi := Int.emod_lt_of_pos b (by decide : 0 < (5:Int))
  have ha' : a%5=1 ∨ a%5=2 ∨ a%5=3 ∨ a%5=4 := by omega
  apply Int.dvd_of_emod_eq_zero
  rcases ha' with h1|h2|h3|h4
  · rw [h1] at hr
    omega
  · rw [h2] at hr
    omega
  · rw [h3] at hr
    omega
  · rw [h4] at hr
    omega

private theorem cancel625 {a b : Int} (ha : a%5≠0) (h : (625:Int) ∣ a*b) :
    (625:Int) ∣ b :=
  cancel_power 5 (by decide) (@cancel_five) 4 ha h

theorem norm_gamma (p : Pair) : norm (gamma p)=625*norm p := by
  simp only [norm,gamma]
  grind

private theorem pair_product (p : Pair) :
    (2*p.1-21*p.2)*(2*p.1+21*p.2)=4*norm p-625*(p.2*p.2) := by
  unfold norm
  grind

/-- The line selected modulo 5 forces both conjugate-product numerators to
    be divisible by 625. The quotient is taken only after those checks. -/
theorem exact_division {p : Pair} (hd : (625:Int) ∣ norm p)
    (ho : Oriented p) (hy : PrimitiveY p) :
    (625:Int) ∣ (numerator p).1 ∧ (625:Int) ∣ (numerator p).2 ∧ gamma (divideGamma p) = p := by
  have hn : (2*p.1-21*p.2)%5≠0 := by
    change (2*p.1+21*p.2)%5=0 at ho
    change p.2%5≠0 at hy
    omega
  have hprod : (625:Int) ∣ (2*p.1-21*p.2)*(2*p.1+21*p.2) := by
    obtain ⟨k,hk⟩ := hd
    refine ⟨4*k-p.2*p.2,?_⟩
    rw [pair_product,hk]
    omega
  obtain ⟨k,hk⟩ := cancel625 hn hprod
  have hx : (625:Int) ∣ (numerator p).1 := by
    apply cancel625 (a:=2) (by decide)
    refine ⟨p.2-21*k,?_⟩
    change 2*(-21*p.1+92*p.2)=625*(p.2-21*k)
    omega
  have hyy : (625:Int) ∣ (numerator p).2 := by
    refine ⟨-k,?_⟩
    change -2*p.1-21*p.2=625*(-k)
    omega
  have hxx : 625*(divideGamma p).1=(numerator p).1 := Int.mul_ediv_cancel' hx
  have hy' : 625*(divideGamma p).2=(numerator p).2 := Int.mul_ediv_cancel' hyy
  refine ⟨hx,hyy,?_⟩
  apply Prod.ext
  · change -21*(divideGamma p).1-92*(divideGamma p).2 = p.1
    change 625*(divideGamma p).1=-21*p.1+92*p.2 at hxx
    change 625*(divideGamma p).2=-2*p.1-21*p.2 at hy'
    omega
  · change 2*(divideGamma p).1-21*(divideGamma p).2 = p.2
    change 625*(divideGamma p).1=-21*p.1+92*p.2 at hxx
    change 625*(divideGamma p).2=-2*p.1-21*p.2 at hy'
    omega

/-- Division preserves the orientation and primitivity of the remaining factor. -/
theorem descent {p : Pair} {t : Nat} (h : norm p=50*(625:Int)^(t+1))
    (ho : Oriented p) (hy : PrimitiveY p) :
    norm (divideGamma p)=50*(625:Int)^t ∧
    Oriented (divideGamma p) ∧ PrimitiveY (divideGamma p) ∧ gamma (divideGamma p)=p := by
  have hd : (625:Int) ∣ norm p := ⟨50*(625:Int)^t,by rw [h,Int.pow_succ]; omega⟩
  have he := (exact_division hd ho hy).2.2
  let q := divideGamma p
  change gamma q = p at he
  have hnq : norm q=50*(625:Int)^t := by
    have h' := norm_gamma q
    rw [he,h,Int.pow_succ] at h'
    omega
  have hqother : (2*q.1-21*q.2)%5≠0 := by
    have hh := congrArg Prod.snd he
    change 2*q.1-21*q.2=p.2 at hh
    rwa [hh]
  have hp : (5:Int)∣(2*q.1-21*q.2)*(2*q.1+21*q.2) := by
    refine ⟨40*(625:Int)^t-125*(q.2*q.2),?_⟩
    rw [pair_product,hnq]
    omega
  have hqo : Oriented q := Int.emod_eq_zero_of_dvd (cancel_five hqother hp)
  have hqy : PrimitiveY q := by
    change q.2%5≠0
    change (2*q.1+21*q.2)%5=0 at hqo
    omega
  exact ⟨hnq,hqo,hqy,he⟩

def neg (p : Pair) : Pair := (-p.1,-p.2)

private theorem self_nonneg (v : Int) : 0 ≤ v*v := by
  by_cases h : 0 ≤ v
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem base_case {p : Pair} (h : norm p=50) (ho : Oriented p) (hy : PrimitiveY p) :
    p = (2,1) ∨ p = (-2,-1) := by
  have ha : p.1*p.1+46*(p.2*p.2)=50 := h
  have hxNN := self_nonneg p.1
  have hYL : -1 ≤ p.2 := by
    by_cases HH : -1 ≤ p.2
    · exact HH
    · have hsq := Int.mul_self_le_mul_self (by decide : 0 ≤ (2:Int))
          (show 2 ≤ -p.2 by omega)
      rw [Int.neg_mul_neg] at hsq
      omega
  have hYU : p.2 ≤ 1 := by
    by_cases HH : p.2 ≤ 1
    · exact HH
    · have hsq := Int.mul_self_le_mul_self (by decide : 0 ≤ (2:Int)) (show 2 ≤ p.2 by omega)
      omega
  change p.2%5≠0 at hy
  change (2*p.1+21*p.2)%5=0 at ho
  have ycases : p.2=1 ∨ p.2= -1 := by omega
  have hx : p.1*p.1=4 := by rcases ycases with Y|Y <;> rw [Y] at ha <;> omega
  have hh : (p.1-2)*(p.1+2)=0 := by grind
  have xcases : p.1=2 ∨ p.1= -2 :=
    (Int.mul_eq_zero.mp hh).elim (fun h0 => Or.inl (by omega)) (fun h0 => Or.inr (by omega))
  rcases ycases with Y|Y <;> rcases xcases with X|X
  · exact Or.inl (Prod.ext X Y)
  · rw [X,Y] at ho
    contradiction
  · rw [X,Y] at ho
    contradiction
  · exact Or.inr (Prod.ext X Y)

/-- Ideal-free factorization of the oriented norm-50 powers along one orbit. -/
theorem oriented_orbit (t : Nat) {p : Pair} (h : norm p=50*(625:Int)^t)
    (ho : Oriented p) (hy : PrimitiveY p) :
    p = walk gamma t (2,1) ∨ p = walk gamma t (-2,-1) := by
  induction t generalizing p with
  | zero =>
    have hh : norm p=50 := by simpa using h
    exact base_case hh ho hy
  | succ t ih =>
    obtain ⟨hn,hc,hv,he⟩ := descent h ho hy
    rcases ih hn hc hv with hq|hq
    · exact Or.inl (by rw [walk_succ,← hq,he])
    · exact Or.inr (by rw [walk_succ,← hq,he])

private theorem gamma_neg (p : Pair) : gamma (neg p) = neg (gamma p) := by
  apply Prod.ext <;> simp only [gamma,neg] <;> omega

private theorem orbit_neg (t : Nat) (p : Pair) :
    walk gamma t (neg p) = neg (walk gamma t p) := by
  induction t with
  | zero => rfl
  | succ t ih => rw [walk_succ,walk_succ,ih,gamma_neg]

def coeffView (p : Pair) : Pair := (p.2,(gamma p).2)

private theorem coeff_step (p : Pair) :
    coeffView (gamma p) = FiniteLehmer3560.recStep (-42) (-625) (coeffView p) := by
  apply Prod.ext
  · rfl
  · simp only [coeffView,gamma,FiniteLehmer3560.recStep]
    omega

theorem coeff_orbit (t : Nat) (p : Pair) :
    coeffView (walk gamma t p) =
      walk (FiniteLehmer3560.recStep (-42) (-625)) t (coeffView p) := by
  induction t with
  | zero => rfl
  | succ t ih => rw [walk_succ,walk_succ,coeff_step,ih]

def term (t : Nat) : Int := FiniteLehmer3560.oddTerm (-42) (-625) (-17) t

theorem coefficient_at (t : Nat) : (walk gamma t (2,1)).2=term t :=
  congrArg Prod.fst (coeff_orbit t (2,1))

/-- Exact signed unit obligation for 5^b−23=2v² in the original b≡2 mod 4 slice. -/
theorem residual_unit {b : Nat} {v : Int} (ha : b%4=2)
    (h : (5:Int)^b-23=2*(v*v)) :
    ∃ t : Nat, b=4*t+2 ∧ (term t=1 ∨ term t= -1) := by
  let t := b/4
  have hea : b=4*t+2 := by change b=4*(b/4)+2; omega
  have hpow : (5:Int)^b=25*(625:Int)^t := by
    rw [hea,Int.pow_add,Int.pow_mul]
    change (625:Int)^t*25=25*625^t
    exact Int.mul_comm _ _
  have hn : ∀ y : Int, y=1 ∨ y= -1 → norm (2*v,y)=50*(625:Int)^t := by
    intro y hy
    rcases hy with hy|hy <;> subst y <;> unfold norm <;> rw [hpow] at h <;> grind
  have hprod : (5:Int)∣(2*(2*v)-21)*(2*(2*v)+21) := by
    refine ⟨40*(625:Int)^t-125,?_⟩
    calc
      _ = 4*norm (2*v,1)-625 := pair_product (2*v,1)
      _ = _ := by rw [hn 1 (Or.inl rfl)]; omega
  obtain ⟨y,hys,hline⟩ : ∃ y : Int, (y=1 ∨ y= -1) ∧ Oriented (2*v,y) := by
    by_cases htest : (2*(2*v)+21)%5=0
    · exact ⟨1,Or.inl rfl,by simpa using htest⟩
    · have other : (5:Int)∣(2*(2*v)-21) := cancel_five htest (by rwa [Int.mul_comm])
      exact ⟨-1,Or.inr rfl,Int.emod_eq_zero_of_dvd other⟩
  have hpr : PrimitiveY (2*v,y) := by
    change y%5≠0
    rcases hys with h0|h0 <;> rw [h0] <;> decide
  refine ⟨t,hea,?_⟩
  rcases oriented_orbit t (hn y hys) hline hpr with h0|h0
  · have yy := congrArg Prod.snd h0
    change y=(walk gamma t (2,1)).2 at yy
    rw [coefficient_at] at yy
    rcases hys with hh|hh <;> omega
  · have he : walk gamma t (-2,-1)=neg (walk gamma t (2,1)) := orbit_neg t (2,1)
    rw [he] at h0
    have yy := congrArg Prod.snd h0
    change y= -(walk gamma t (2,1)).2 at yy
    rw [coefficient_at] at yy
    rcases hys with hh|hh <;> omega

theorem signed_division_controls :
    norm (134,17)=50*625 ∧ divideGamma (134,17)=(-2,-1) ∧
    norm (134,-17)=50*625 ∧ ¬ Oriented (134,-17) ∧ (numerator (134,-17)).2%625≠0 := by
  unfold Oriented
  decide

#print axioms cancel_power
#print axioms exact_division
#print axioms descent
#print axioms oriented_orbit
#print axioms coeff_orbit
#print axioms residual_unit
#print axioms signed_division_controls

end OrientedNorm46
