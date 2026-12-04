import FiniteLehmer3560

namespace OrientedNorm14

open PellReduction3558 (Pair walk walk_succ)

def norm (p : Pair) : Int := p.1*p.1+14*(p.2*p.2)

def gamma (p : Pair) : Pair := (-5*p.1-28*p.2,2*p.1-5*p.2)
def numerator (p : Pair) : Pair := (-5*p.1+28*p.2,-2*p.1-5*p.2)
def divideGamma (p : Pair) : Pair := ((numerator p).1/81,(numerator p).2/81)

abbrev Oriented (p : Pair) : Prop := (2*p.1+5*p.2)%3=0
abbrev PrimitiveY (p : Pair) : Prop := p.2%3≠0

private theorem cancel_three {a b : Int} (ha : a%3≠0) (h : (3:Int) ∣ a*b) :
    (3:Int) ∣ b := by
  have hr : ((a%3)*(b%3))%3=0 := by
    rw [← Int.mul_emod]
    exact Int.emod_eq_zero_of_dvd h
  have hlo := Int.emod_nonneg a (by decide : (3:Int) ≠ 0)
  have hhi := Int.emod_lt_of_pos a (by decide : 0 < (3:Int))
  have ha' : a%3=1 ∨ a%3=2 := by omega
  apply Int.dvd_of_emod_eq_zero
  rcases ha' with h1|h2
  · rw [h1,Int.one_mul,Int.emod_emod] at hr
    exact hr
  · rw [h2] at hr
    have l := Int.emod_nonneg b (by decide : (3:Int) ≠ 0)
    have u := Int.emod_lt_of_pos b (by decide : 0 < (3:Int))
    omega

/-- Cancelling a factor prime to 3 through any power of 3. -/
theorem cancel_three_pow (n : Nat) {a b : Int} (ha : a%3≠0) (h : (3:Int)^n ∣ a*b) :
    (3:Int)^n ∣ b := by
  induction n generalizing b with
  | zero => simp
  | succ n ih =>
    have hd : (3:Int) ∣ (3:Int)^(n+1) := ⟨3^n,by rw [Int.pow_succ,Int.mul_comm]⟩
    obtain ⟨z,hz⟩ := cancel_three ha (Int.dvd_trans hd h)
    have hswap : a*b=3*(a*z) := by rw [hz]; ac_rfl
    have hd0 : (3:Int)*3^n ∣ 3*(a*z) := by
      rw [← hswap,Int.mul_comm 3,← Int.pow_succ]
      exact h
    have hsub := Int.dvd_of_mul_dvd_mul_left (by decide : (3:Int)≠0) hd0
    have next := Int.mul_dvd_mul_left (3:Int) (ih hsub)
    rw [hz,Int.pow_succ,Int.mul_comm (3^n)]
    exact next

private theorem cancel81 {a b : Int} (ha : a%3≠0) (h : (81:Int) ∣ a*b) :
    (81:Int) ∣ b :=
  cancel_three_pow 4 ha h

theorem norm_gamma (p : Pair) : norm (gamma p)=81*norm p := by
  simp only [norm,gamma]
  grind

private theorem pair_product (p : Pair) :
    (2*p.1-5*p.2)*(2*p.1+5*p.2)=4*norm p-81*(p.2*p.2) := by
  unfold norm
  grind

/-- The line selected modulo 3 forces both conjugate-product numerators to
    be divisible by 81. The quotient is taken only after those checks. -/
theorem exact_division {p : Pair} (hd : (81:Int) ∣ norm p)
    (ho : Oriented p) (hy : PrimitiveY p) :
    (81:Int) ∣ (numerator p).1 ∧ (81:Int) ∣ (numerator p).2 ∧ gamma (divideGamma p) = p := by
  have hn : (2*p.1-5*p.2)%3≠0 := by
    change (2*p.1+5*p.2)%3=0 at ho
    change p.2%3≠0 at hy
    omega
  have hprod : (81:Int) ∣ (2*p.1-5*p.2)*(2*p.1+5*p.2) := by
    obtain ⟨k,hk⟩ := hd
    refine ⟨4*k-p.2*p.2,?_⟩
    rw [pair_product,hk]
    omega
  obtain ⟨k,hk⟩ := cancel81 hn hprod
  have hx : (81:Int) ∣ (numerator p).1 := by
    apply cancel81 (a:=2) (by decide)
    refine ⟨p.2-5*k,?_⟩
    change 2*(-5*p.1+28*p.2)=81*(p.2-5*k)
    omega
  have hyy : (81:Int) ∣ (numerator p).2 := by
    refine ⟨-k,?_⟩
    change -2*p.1-5*p.2=81*(-k)
    omega
  have hxx : 81*(divideGamma p).1=(numerator p).1 := Int.mul_ediv_cancel' hx
  have hy' : 81*(divideGamma p).2=(numerator p).2 := Int.mul_ediv_cancel' hyy
  refine ⟨hx,hyy,?_⟩
  apply Prod.ext
  · change -5*(divideGamma p).1-28*(divideGamma p).2 = p.1
    change 81*(divideGamma p).1=-5*p.1+28*p.2 at hxx
    change 81*(divideGamma p).2=-2*p.1-5*p.2 at hy'
    omega
  · change 2*(divideGamma p).1-5*(divideGamma p).2 = p.2
    change 81*(divideGamma p).1=-5*p.1+28*p.2 at hxx
    change 81*(divideGamma p).2=-2*p.1-5*p.2 at hy'
    omega

/-- Division preserves the orientation and primitivity of the remaining factor. -/
theorem descent {p : Pair} {t : Nat} (h : norm p=18*(81:Int)^(t+1))
    (ho : Oriented p) (hy : PrimitiveY p) :
    norm (divideGamma p)=18*(81:Int)^t ∧
    Oriented (divideGamma p) ∧ PrimitiveY (divideGamma p) ∧ gamma (divideGamma p)=p := by
  have hd : (81:Int) ∣ norm p := ⟨18*(81:Int)^t,by rw [h,Int.pow_succ]; omega⟩
  have he := (exact_division hd ho hy).2.2
  let q := divideGamma p
  change gamma q = p at he
  have hnq : norm q=18*(81:Int)^t := by
    have h' := norm_gamma q
    rw [he,h,Int.pow_succ] at h'
    omega
  have hqother : (2*q.1-5*q.2)%3≠0 := by
    have hh := congrArg Prod.snd he
    change 2*q.1-5*q.2=p.2 at hh
    rwa [hh]
  have hp : (3:Int)∣(2*q.1-5*q.2)*(2*q.1+5*q.2) := by
    refine ⟨24*(81:Int)^t-27*(q.2*q.2),?_⟩
    rw [pair_product,hnq]
    omega
  have hqo : Oriented q := Int.emod_eq_zero_of_dvd (cancel_three hqother hp)
  have hqy : PrimitiveY q := by
    change q.2%3≠0
    change (2*q.1+5*q.2)%3=0 at hqo
    omega
  exact ⟨hnq,hqo,hqy,he⟩

def neg (p : Pair) : Pair := (-p.1,-p.2)

private theorem self_nonneg (v : Int) : 0 ≤ v*v := by
  by_cases h : 0 ≤ v
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem base_case {p : Pair} (h : norm p=18) (ho : Oriented p) (hy : PrimitiveY p) :
    p = (2,1) ∨ p = (-2,-1) := by
  have ha : p.1*p.1+14*(p.2*p.2)=18 := h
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
  change p.2%3≠0 at hy
  change (2*p.1+5*p.2)%3=0 at ho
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

/-- Ideal-free factorization of the oriented norm-18 powers along one orbit. -/
theorem oriented_orbit (t : Nat) {p : Pair} (h : norm p=18*(81:Int)^t)
    (ho : Oriented p) (hy : PrimitiveY p) :
    p = walk gamma t (2,1) ∨ p = walk gamma t (-2,-1) := by
  induction t generalizing p with
  | zero =>
    have hh : norm p=18 := by simpa using h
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
    coeffView (gamma p) = FiniteLehmer3560.recStep (-10) (-81) (coeffView p) := by
  apply Prod.ext
  · rfl
  · simp only [coeffView,gamma,FiniteLehmer3560.recStep]
    omega

theorem coeff_orbit (t : Nat) (p : Pair) :
    coeffView (walk gamma t p) =
      walk (FiniteLehmer3560.recStep (-10) (-81)) t (coeffView p) := by
  induction t with
  | zero => rfl
  | succ t ih => rw [walk_succ,walk_succ,coeff_step,ih]

def term (t : Nat) : Int := FiniteLehmer3560.oddTerm (-10) (-81) (-1) t

theorem coefficient_at (t : Nat) : (walk gamma t (2,1)).2=term t :=
  congrArg Prod.fst (coeff_orbit t (2,1))

/-- Exact signed unit obligation for 3^a−7=2v² in the original a≡2 mod 4 slice. -/
theorem residual_unit {a : Nat} {v : Int} (ha : a%4=2)
    (h : (3:Int)^a-7=2*(v*v)) :
    ∃ t : Nat, a=4*t+2 ∧ (term t=1 ∨ term t= -1) := by
  let t := a/4
  have hea : a=4*t+2 := by change a=4*(a/4)+2; omega
  have hpow : (3:Int)^a=9*(81:Int)^t := by
    rw [hea,Int.pow_add,Int.pow_mul]
    change (81:Int)^t*9=9*81^t
    exact Int.mul_comm _ _
  have hn : ∀ y : Int, y=1 ∨ y= -1 → norm (2*v,y)=18*(81:Int)^t := by
    intro y hy
    rcases hy with hy|hy <;> subst y <;> unfold norm <;> rw [hpow] at h <;> grind
  have hprod : (3:Int)∣(2*(2*v)-5)*(2*(2*v)+5) := by
    refine ⟨24*(81:Int)^t-27,?_⟩
    calc
      _ = 4*norm (2*v,1)-81 := pair_product (2*v,1)
      _ = _ := by rw [hn 1 (Or.inl rfl)]; omega
  obtain ⟨y,hys,hline⟩ : ∃ y : Int, (y=1 ∨ y= -1) ∧ Oriented (2*v,y) := by
    by_cases htest : (2*(2*v)+5)%3=0
    · exact ⟨1,Or.inl rfl,by simpa using htest⟩
    · have other : (3:Int)∣(2*(2*v)-5) := cancel_three htest (by rwa [Int.mul_comm])
      exact ⟨-1,Or.inr rfl,Int.emod_eq_zero_of_dvd other⟩
  have hpr : PrimitiveY (2*v,y) := by
    change y%3≠0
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
    norm (38,1)=18*81 ∧ divideGamma (38,1)=(-2,-1) ∧
    norm (38,-1)=18*81 ∧ ¬ Oriented (38,-1) ∧ (numerator (38,-1)).2%81≠0 := by
  unfold Oriented
  decide

#print axioms cancel_three_pow
#print axioms exact_division
#print axioms descent
#print axioms oriented_orbit
#print axioms coeff_orbit
#print axioms residual_unit
#print axioms signed_division_controls

end OrientedNorm14
