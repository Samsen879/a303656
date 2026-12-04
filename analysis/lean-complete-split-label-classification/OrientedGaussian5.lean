import OrientedNorm46

namespace OrientedGaussian5

open PellReduction3558 (Pair walk walk_succ)

def norm (p : Pair) : Int := p.1*p.1+p.2*p.2

def gamma (p : Pair) : Pair := (3*p.1-4*p.2,4*p.1+3*p.2)
def numerator (p : Pair) : Pair := (3*p.1+4*p.2,3*p.2-4*p.1)
def divide (p : Pair) : Pair := ((numerator p).1/25,(numerator p).2/25)

abbrev Oriented (p : Pair) : Prop := (4*p.1-3*p.2)%5=0
abbrev PrimitiveY (p : Pair) : Prop := p.2%5≠0
abbrev EvenX (p : Pair) : Prop := p.1%2=0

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

private theorem cancel25 {a b : Int} (ha : a%5≠0) (h : (25:Int) ∣ a*b) :
    (25:Int) ∣ b :=
  OrientedNorm46.cancel_power 5 (by decide) (@cancel_five) 2 ha h

theorem norm_gamma (p : Pair) : norm (gamma p)=25*norm p := by
  simp only [norm,gamma]
  grind

private theorem pair_product (p : Pair) :
    (4*p.1+3*p.2)*(4*p.1-3*p.2)=16*norm p-25*(p.2*p.2) := by
  unfold norm
  grind

/-- The selected line modulo 5 and the norm verify exact division by
    the Gaussian multiplier 3+4i. -/
theorem exact_division {p : Pair} (hd : (25:Int) ∣ norm p)
    (ho : Oriented p) (hy : PrimitiveY p) :
    (25:Int) ∣ (numerator p).1 ∧ (25:Int) ∣ (numerator p).2 ∧ gamma (divide p)=p := by
  have hn : (4*p.1+3*p.2)%5≠0 := by
    change (4*p.1-3*p.2)%5=0 at ho
    change p.2%5≠0 at hy
    omega
  have hprod : (25:Int) ∣ (4*p.1+3*p.2)*(4*p.1-3*p.2) := by
    obtain ⟨k,hk⟩ := hd
    refine ⟨16*k-p.2*p.2,?_⟩
    rw [pair_product,hk]
    omega
  obtain ⟨k,hk⟩ := cancel25 hn hprod
  have hx : (25:Int) ∣ (numerator p).1 := by
    apply cancel25 (a:=4) (by decide)
    refine ⟨p.2+3*k,?_⟩
    change 4*(3*p.1+4*p.2)=25*(p.2+3*k)
    omega
  have hyy : (25:Int) ∣ (numerator p).2 := by
    refine ⟨-k,?_⟩
    change 3*p.2-4*p.1=25*(-k)
    omega
  have hxx : 25*(divide p).1=(numerator p).1 := Int.mul_ediv_cancel' hx
  have hy' : 25*(divide p).2=(numerator p).2 := Int.mul_ediv_cancel' hyy
  change 25*(divide p).1=3*p.1+4*p.2 at hxx
  change 25*(divide p).2=3*p.2-4*p.1 at hy'
  refine ⟨hx,hyy,Prod.ext ?_ ?_⟩
  · change 3*(divide p).1-4*(divide p).2=p.1
    omega
  · change 4*(divide p).1+3*(divide p).2=p.2
    omega

theorem descent {p : Pair} {t : Nat} (h : norm p=5*(25:Int)^(t+1))
    (ho : Oriented p) (hy : PrimitiveY p) (hx : EvenX p) :
    norm (divide p)=5*(25:Int)^t ∧
    Oriented (divide p) ∧ PrimitiveY (divide p) ∧ EvenX (divide p) ∧ gamma (divide p)=p := by
  have hd : (25:Int) ∣ norm p := ⟨5*(25:Int)^t,by rw [h,Int.pow_succ]; omega⟩
  have he := (exact_division hd ho hy).2.2
  let q := divide p
  change gamma q = p at he
  have hnq : norm q=5*(25:Int)^t := by
    have h' := norm_gamma q
    rw [he,h,Int.pow_succ] at h'
    omega
  have hqother : (4*q.1+3*q.2)%5≠0 := by
    have hh := congrArg Prod.snd he
    change 4*q.1+3*q.2=p.2 at hh
    rwa [hh]
  have hp : (5:Int)∣(4*q.1+3*q.2)*(4*q.1-3*q.2) := by
    refine ⟨16*(25:Int)^t-5*(q.2*q.2),?_⟩
    rw [pair_product,hnq]
    omega
  have hqo : Oriented q := Int.emod_eq_zero_of_dvd (cancel_five hqother hp)
  have hqy : PrimitiveY q := by
    change q.2%5≠0
    change (4*q.1-3*q.2)%5=0 at hqo
    omega
  have hqx : EvenX q := by
    have hh := congrArg Prod.fst he
    change 3*q.1-4*q.2=p.1 at hh
    change p.1%2=0 at hx
    change q.1%2=0
    omega
  exact ⟨hnq,hqo,hqy,hqx,he⟩

private theorem self_nonneg (v : Int) : 0 ≤ v*v := by
  by_cases h : 0 ≤ v
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem small_sq {v : Int} (h : v*v≤5) : -2≤v ∧ v≤2 := by
  constructor
  · by_cases hn : -2≤v
    · exact hn
    · have hx := Int.mul_self_le_mul_self (by decide : 0≤(3:Int))
          (show 3≤ -v by omega)
      rw [Int.neg_mul_neg] at hx
      omega
  · by_cases hn : v≤2
    · exact hn
    · have hx := Int.mul_self_le_mul_self (by decide : 0≤(3:Int))
          (show 3≤v by omega)
      omega

private theorem base_table : ∀ x y : Fin 5,
    let p : Pair := ((x.val:Int)-2,(y.val:Int)-2)
    norm p=5 → Oriented p → PrimitiveY p → EvenX p →
    p=(2,1) ∨ p=(-2,-1) := by decide

private theorem base_case {p : Pair} (h : norm p=5) (ho : Oriented p) (hy : PrimitiveY p)
    (he : EvenX p) : p=(2,1) ∨ p=(-2,-1) := by
  have hp : p.1*p.1+p.2*p.2=5 := h
  have nx := self_nonneg p.1
  have ny := self_nonneg p.2
  obtain ⟨xl,xu⟩ := small_sq (show p.1*p.1≤5 by omega)
  obtain ⟨yl,yu⟩ := small_sq (show p.2*p.2≤5 by omega)
  let x : Fin 5 := ⟨(p.1+2).toNat,by omega⟩
  let y : Fin 5 := ⟨(p.2+2).toNat,by omega⟩
  have xe : (x.val:Int)=p.1+2 := Int.toNat_of_nonneg (by omega)
  have ye : (y.val:Int)=p.2+2 := Int.toNat_of_nonneg (by omega)
  have hp' : ((x.val:Int)-2,(y.val:Int)-2) = p := Prod.ext (by change (x.val:Int)-2=p.1; omega)
    (by change (y.val:Int)-2=p.2; omega)
  simpa only [hp'] using base_table x y (by rwa [hp']) (by rwa [hp'])
    (by rwa [hp']) (by rwa [hp'])

theorem oriented_orbit (t : Nat) {p : Pair} (h : norm p=5*(25:Int)^t)
    (ho : Oriented p) (hy : PrimitiveY p) (hx : EvenX p) :
    p=walk gamma t (2,1) ∨ p=walk gamma t (-2,-1) := by
  induction t generalizing p with
  | zero =>
    have hh : norm p=5 := by simpa using h
    exact base_case hh ho hy hx
  | succ t ih =>
    obtain ⟨hn,hc,hv,hx',he⟩ := descent h ho hy hx
    rcases ih hn hc hv hx' with hq|hq
    · exact Or.inl (by rw [walk_succ,← hq,he])
    · exact Or.inr (by rw [walk_succ,← hq,he])

def neg (p : Pair) : Pair := (-p.1,-p.2)

private theorem gamma_neg (p : Pair) : gamma (neg p)=neg (gamma p) := by
  apply Prod.ext <;> simp only [gamma,neg] <;> omega

private theorem orbit_neg (t : Nat) (p : Pair) :
    walk gamma t (neg p)=neg (walk gamma t p) := by
  induction t with
  | zero => rfl
  | succ t ih => rw [walk_succ,walk_succ,ih,gamma_neg]

def coeff (t : Nat) : Int := (walk gamma t (2,1)).2

private theorem pow25_odd (t : Nat) : (25:Int)^t%2=1 := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [Int.pow_succ,Int.mul_emod _ 25 2,ih]
    decide

/-- Every solution of the odd Gaussian residual supplies a signed unit
    coefficient of the exact unbounded orbit. -/
theorem residual_unit {v : Int} {t : Nat} (h : v*v+1=(5:Int)^(2*t+1)) :
    coeff t=1 ∨ coeff t= -1 := by
  have hpow : (5:Int)^(2*t+1)=5*(25:Int)^t := by
    rw [Int.pow_succ,Int.pow_mul,Int.mul_comm]
    rfl
  have hn : ∀ y : Int, y=1 ∨ y= -1 → norm (v,y)=5*(25:Int)^t := by
    intro y hy
    rcases hy with h1|h1 <;> subst y <;> simpa [norm,hpow] using h
  have hx : v%2=0 := by
    have he := congrArg (fun x : Int => x%2) (hn 1 (Or.inl rfl))
    change (v*v+1)%2=(5*(25:Int)^t)%2 at he
    rw [Int.add_emod (v*v) 1 2,Int.mul_emod v v 2,Int.mul_emod 5 _ 2,pow25_odd] at he
    have vv : v%2=0 ∨ v%2=1 := by omega
    rcases vv with h0|h1
    · exact h0
    · rw [h1] at he
      contradiction
  have hprod : (5:Int)∣(4*v+3)*(4*v-3) := by
    refine ⟨16*(25:Int)^t-5,?_⟩
    calc
      _ = 16*norm (v,1)-25 := pair_product (v,1)
      _ = _ := by rw [hn 1 (Or.inl rfl)]; omega
  obtain ⟨y,hys,hline⟩ : ∃ y : Int, (y=1 ∨ y= -1) ∧ Oriented (v,y) := by
    by_cases ht : (4*v-3)%5=0
    · exact ⟨1,Or.inl rfl,by simpa using ht⟩
    · have other : (5:Int)∣(4*v+3) := cancel_five ht (by rwa [Int.mul_comm])
      exact ⟨-1,Or.inr rfl,Int.emod_eq_zero_of_dvd other⟩
  have hpr : PrimitiveY (v,y) := by
    change y%5≠0
    rcases hys with h0|h0 <;> rw [h0] <;> decide
  rcases oriented_orbit t (hn y hys) hline hpr hx with h0|h0
  · have yy := congrArg Prod.snd h0
    change y=coeff t at yy
    rcases hys with h1|h1 <;> omega
  · have he : walk gamma t (-2,-1)=neg (walk gamma t (2,1)) := orbit_neg t (2,1)
    rw [he] at h0
    have yy := congrArg Prod.snd h0
    change y= -(coeff t) at yy
    rcases hys with h1|h1 <;> omega

theorem signed_division_controls :
    norm (2,11)=125 ∧ divide (2,11)=(2,1) ∧
    norm (2,-11)=125 ∧ ¬ Oriented (2,-11) ∧ (numerator (2,-11)).2%25≠0 := by
  unfold Oriented
  decide

#print axioms exact_division
#print axioms descent
#print axioms oriented_orbit
#print axioms residual_unit
#print axioms signed_division_controls

end OrientedGaussian5
