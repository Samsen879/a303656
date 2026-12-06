import Std

namespace D13AxisInverse

theorem normalized_multiple {a d t m g T : Nat} (g0 : 0<g)
    (v : a*d=m*g) (S : d*t=g*T) (cop : m.Coprime T) : m∣a := by
  have eq : g*(a*T)=g*(m*t) := by
    calc
      _ = a*(g*T) := by grind only
      _ = a*(d*t) := by rw [S]
      _ = (a*d)*t := by grind only
      _ = g*(m*t) := by rw [v]; grind only
  exact cop.dvd_of_dvd_mul_right ⟨t,Nat.eq_of_mul_eq_mul_left g0 eq⟩

theorem recovered_products {A w m g T : Nat} (m0 : 0<m) (g0 : 0<g)
    (all : (m*g)*w=A*(g*T)) (cop : m.Coprime T) :
    ∃ E : Nat, A=m*E ∧ w=E*T := by
  have eq : g*(A*T)=g*(m*w) := by grind only
  have part : A*T=m*w := Nat.eq_of_mul_eq_mul_left g0 eq
  obtain ⟨E,hE⟩ := cop.dvd_of_dvd_mul_right ⟨w,part⟩
  refine ⟨E,hE,Nat.eq_of_mul_eq_mul_left m0 ?_⟩
  rw [hE] at part
  grind only

/-- All positive factor allocations for one recovered product, with
A=m*E, S=g*T, v=m*g, gcd(m,T)=1. -/
theorem normalize {a d s t m g E T : Nat}
    (m0 : 0<m) (g0 : 0<g) (cop : m.Coprime T) :
    (a*s=m*E ∧ d*t=g*T ∧ a*d=m*g) ↔
    ∃ j : Nat, a=m*j ∧ j*d=g ∧ j*s=E ∧ t=T*j := by
  constructor
  · rintro ⟨hA,hS,hv⟩
    obtain ⟨j,ha⟩ := normalized_multiple g0 hv hS cop
    have jd : j*d=g := Nat.eq_of_mul_eq_mul_left m0 (by rw [ha] at hv; grind only)
    have js : j*s=E := Nat.eq_of_mul_eq_mul_left m0 (by rw [ha] at hA; grind only)
    have dp : 0<d := by
      by_cases h : d=0
      · rw [h,Nat.mul_zero] at jd
        omega
      · omega
    have cross : d*t=d*(T*j) := by calc
      _ = g*T := hS
      _ = d*(T*j) := by rw [←jd]; grind only
    exact ⟨j,ha,jd,js,Nat.eq_of_mul_eq_mul_left dp cross⟩
  · rintro ⟨j,ha,jd,js,ht⟩
    refine ⟨?_,?_,?_⟩
    · calc
        a*s=m*(j*s) := by rw [ha]; grind only
        _=m*E := by rw [js]
    · calc
        d*t=(j*d)*T := by rw [ht]; grind only
        _=g*T := by rw [jd]
    · calc
        a*d=m*(j*d) := by rw [ha]; grind only
        _=m*g := by rw [jd]

theorem construct {m g E T j : Nat} (m0 : 0<m) (g0 : 0<g)
    (cop : m.Coprime T) (dg : j∣g) (dE : j∣E) :
    (m*j)*(E/j)=m*E ∧ (g/j)*(T*j)=g*T ∧ (m*j)*(g/j)=m*g := by
  apply (normalize m0 g0 cop).mpr
  exact ⟨j,rfl,by rw [Nat.mul_comm,Nat.div_mul_cancel dg],
    by rw [Nat.mul_comm,Nat.div_mul_cancel dE],rfl⟩

theorem stock_gcd (C n : Nat) : (C*n).gcd (C*(n+1))=C := by
  rw [Nat.gcd_mul_left, show n.gcd (n+1)=1 by
    rw [Nat.gcd_comm,Nat.add_comm n 1,Nat.gcd_add_self_left]
    simp, Nat.mul_one]

theorem common_factor {m g E T j : Nat} (hE : j∣E) (hg : j∣g) :
    j∣(m*E).gcd (g*T) :=
  Nat.dvd_gcd (Nat.dvd_mul_left_of_dvd hE _) (Nat.dvd_mul_right_of_dvd hg _)

private theorem coprime_three {n : Nat} (h : ¬ 3∣n) : n.Coprime 3 := by
  apply Nat.gcd_eq_one_iff.mpr
  intro p pn p3
  have pp : p≤3 := Nat.le_of_dvd (by decide) p3
  have menu : ∀ x : Fin 4, x.val∣3 → x.val=1 ∨ x.val=3 := by decide +kernel
  rcases menu ⟨p,by omega⟩ p3 with pos|three
  · exact pos
  · change p=3 at three
    exact False.elim (h (three ▸ pn))

theorem divides_ternary {j K : Nat} (h : j∣3^K) :
    ∃ i≤K, j=3^i := by
  induction K generalizing j with
  | zero =>
    have q : j=1 := Nat.dvd_one.mp (by simpa using h)
    exact ⟨0,by decide,by simp [q]⟩
  | succ K ih =>
    rw [Nat.pow_succ] at h
    by_cases p : 3∣j
    · obtain ⟨w,hw⟩ := p
      obtain ⟨z,hz⟩ := h
      have rem : 3^K=w*z := by
        apply Nat.eq_of_mul_eq_mul_left (n:=3) (by decide)
        rw [hw] at hz
        grind only
      obtain ⟨i,ik,hi⟩ := ih ⟨z,rem⟩
      exact ⟨i+1,by omega,by rw [hw,hi,Nat.pow_succ,Nat.mul_comm]⟩
    · obtain ⟨i,ik,hi⟩ := ih ((coprime_three p).dvd_of_dvd_mul_right h)
      exact ⟨i,by omega,hi⟩

/-- A factor-9 change of one positive trace limb cannot fit both heights. -/
theorem no_jump {P Q P' Q' W M : Nat} (pq : P*Q=M)
    (trace : P+Q≤W) (trace' : P'+Q'≤W) (jump : 9*P≤P')
    (gap : W^2<9*M) : False := by
  have h := Nat.mul_le_mul_right Q jump
  have k : P'*Q≤W*W := Nat.mul_le_mul (by omega) (by omega)
  have e : (9*P)*Q=9*M := by rw [←pq]; grind only
  rw [e] at h
  rw [Nat.pow_succ,Nat.pow_one] at gap
  omega

theorem ternary_height_unique {L W M i k Q Q' : Nat}
    (hi : L*(3^i)^2+Q≤W) (hk : L*(3^k)^2+Q'≤W)
    (mi : (L*(3^i)^2)*Q=M) (mk : (L*(3^k)^2)*Q'=M)
    (gap : W^2<9*M) : i=k := by
  have h (a b : Nat) (lt : a<b) : 9*(L*(3^a)^2)≤L*(3^b)^2 := by
    have p : 3^(a+1)≤3^b := Nat.pow_le_pow_right (by decide) (by omega)
    have z := Nat.mul_le_mul_left L (Nat.mul_le_mul p p)
    rw [Nat.pow_succ] at z
    grind only
  by_cases le : i≤k
  · by_cases eq : i=k
    · exact eq
    · exact False.elim (no_jump mi hi hk (h i k (by omega)) gap)
  · exact False.elim (no_jump mk hk hi (h k i (by omega)) gap)

/-- Up to the certified integer square-root test, exact two-sided height. -/
theorem height_square {p q W : Int} (p0 : 0<p) :
    p+q≤W ↔ (2*p-W)^2≤W^2-4*p*q := by
  have e : W^2-4*p*q-(2*p-W)^2=(4*p)*(W-p-q) := by grind only
  have pos : 0<4*p := by omega
  constructor
  · intro h
    have mm := Int.mul_nonneg (by omega : 0≤4*p) (by omega : 0≤W-p-q)
    omega
  · intro h
    have hh : (4*p)*0≤(4*p)*(W-p-q) := by rw [Int.mul_zero,←e]; omega
    have := Int.le_of_mul_le_mul_left hh pos
    omega

theorem native_gap {B V M : Nat} (big : 10<B)
    (height : V^2≤2*B^2+25) (mat : 169*B^2≤M) :
    (26*V)^2<9*M := by
  have b : 121≤B^2 := by
    rw [Nat.pow_succ,Nat.pow_one]
    exact Nat.mul_le_mul (by omega : 11≤B) (by omega : 11≤B)
  have e : (26*V)^2=676*V^2 := by grind only
  omega

theorem lower_height {B P Q : Int} (B0 : 0≤B) (P0 : 0≤P) (Q0 : 0≤Q)
    (mat : (13*B)^2<P*Q) : 26*B<P+Q := by
  by_cases h : 26*B<P+Q
  · exact h
  · have le : P+Q≤26*B := by omega
    have m := Int.mul_le_mul le le (by omega : 0≤P+Q) (by omega : 0≤26*B)
    have pos : 0≤(P-Q)^2 := Int.pow_nonneg_of_even (by decide)
    have sum : (P+Q)*(P+Q)=4*(P*Q)+(P-Q)^2 := by grind only
    have base : (26*B)*(26*B)=4*(13*B)^2 := by grind only
    omega

def Signed (E T rho j : Int) : Int := E-8*T*j^2-rho*j

theorem signed_read {m E T rho j s t : Int}
    (js : j*s=E) (jt : t=T*j) (unit : m.gcd j=1) :
    (m∣s-8*t-rho) ↔ (m∣Signed E T rho j) := by
  have e : Signed E T rho j=j*(s-8*t-rho) := by unfold Signed; grind only
  rw [e,←Int.dvd_gcd_mul_iff_dvd_mul,unit,Int.ofNat_one,Int.one_mul]

theorem reverse_read {m E T rho j h D : Int} (jh : j*h=D) (unit : m.gcd h=1) :
    (m∣Signed E T rho j) ↔ (m∣E*h^2-8*T*D^2-rho*D*h) := by
  have e : E*h^2-8*T*D^2-rho*D*h=h^2*Signed E T rho j := by unfold Signed; grind only
  have h2 : m.gcd (h^2)=1 := by
    change m.natAbs.gcd (h^2).natAbs=1
    rw [Int.natAbs_pow,Nat.gcd_comm]
    exact Nat.gcd_pow_left_of_gcd_eq_one (Nat.gcd_comm m.natAbs h.natAbs ▸ unit)
  rw [e,←Int.dvd_gcd_mul_iff_dvd_mul,h2,Int.ofNat_one,Int.one_mul]

/-- The only possible collision within one simple-root branch is equality
at the requested precision. The coefficient unit is an explicit guard. -/
theorem lift_unique {m E T rho j k : Int}
    (u : m.gcd (8*T*(j+k)+rho)=1)
    (hj : m∣Signed E T rho j) (hk : m∣Signed E T rho k) :
    m∣j-k := by
  have eq : Signed E T rho k-Signed E T rho j=(8*T*(j+k)+rho)*(j-k) := by
    unfold Signed
    grind only
  have div := Int.dvd_sub hk hj
  rw [eq,←Int.dvd_gcd_mul_iff_dvd_mul,u,Int.ofNat_one,Int.one_mul] at div
  exact div

private theorem cycle_one {a m : Int} (one : a%m=1) (q : Nat)
    (hm : (1:Int)%m=1) : a^q%m=1 := by
  induction q with
  | zero => simpa
  | succ q ih => rw [Int.pow_succ,Int.mul_emod,ih,one,Int.one_mul,hm]

theorem period39 (i : Nat) : ((3:Int)^i)%169=(3:Int)^(i%39)%169 := by
  conv => lhs; rw [show i=39*(i/39)+i%39 by omega,Int.pow_add,Int.pow_mul,Int.mul_emod]
  rw [cycle_one (by decide : ((3:Int)^39)%169=1) _ (by decide),Int.one_mul,Int.emod_emod]

theorem order39_index {i j : Nat} (h : ((3:Int)^i)%169=((3:Int)^j)%169) :
    i%39=j%39 := by
  rw [period39 i,period39 j] at h
  have tested : ∀ a b : Fin 39, ((3:Int)^a.val)%169=((3:Int)^b.val)%169 →
      a.val=b.val := by decide +kernel
  exact tested ⟨i%39,by omega⟩ ⟨j%39,by omega⟩ h

private theorem word3 (i : Nat) :
    ((3:Int)^i)%13=1 ∨ ((3:Int)^i)%13=3 ∨ ((3:Int)^i)%13=9 := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Int.pow_succ,Int.mul_emod]
    rcases ih with h|h|h <;> rw [h] <;> decide

private theorem gcd13_unit {u : Int} (h : ¬ (13:Int)∣u) : (13:Int).gcd u=1 := by
  change Nat.gcd 13 u.natAbs=1
  apply Nat.gcd_eq_one_iff.mpr
  intro p p13 pu
  have dp : p≤13 := Nat.le_of_dvd (by decide) p13
  have test : ∀ r : Fin 14, r.val∣13 → r.val=1 ∨ r.val=13 := by decide +kernel
  rcases test ⟨p,by omega⟩ p13 with a|b
  · exact a
  · change p=13 at b
    rw [b] at pu
    exact False.elim (h (Int.ofNat_dvd_left.mpr pu))

theorem signed_address_unique {E T rho : Int} {i k : Nat}
    (unit : ¬(13:Int)∣8*T) (r : (13:Int)∣rho)
    (hi : (169:Int)∣Signed E T rho (3^i))
    (hk : (169:Int)∣Signed E T rho (3^k)) : i%39=k%39 := by
  let j : Int := 3^i
  let z : Int := 3^k
  change (169:Int)∣Signed E T rho j at hi
  change (169:Int)∣Signed E T rho z at hk
  have diff : Signed E T rho z-Signed E T rho j =
      (8*T)*(j^2-z^2)+rho*(j-z) := by unfold Signed; grind only
  have dd := Int.dvd_sub (Int.dvd_trans (by decide : (13:Int)∣169) hk)
    (Int.dvd_trans (by decide : (13:Int)∣169) hi)
  rw [diff] at dd
  have cut := Int.dvd_sub dd (Int.dvd_mul_of_dvd_left r (c:=j-z))
  rw [show (8*T)*(j^2-z^2)+rho*(j-z)-rho*(j-z)=(8*T)*(j^2-z^2) by omega,
    ←Int.dvd_gcd_mul_iff_dvd_mul,gcd13_unit unit,Int.ofNat_one,Int.one_mul] at cut
  have ss := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp cut)
  rw [Int.pow_succ j 1,Int.pow_one,Int.mul_emod j j,
      Int.pow_succ z 1,Int.pow_one,Int.mul_emod z z] at ss
  have jset : j%13=1 ∨ j%13=3 ∨ j%13=9 := word3 i
  have zset : z%13=1 ∨ z%13=3 ∨ z%13=9 := word3 k
  have same : j%13=z%13 := by
    rcases jset with a|a|a <;> rcases zset with b|b|b <;>
      rw [a,b] at ss ⊢ <;> omega
  have nz : ¬(13:Int)∣j+z := by
    rw [Int.dvd_iff_emod_eq_zero,Int.add_emod,same]
    rcases zset with b|b|b <;> rw [b] <;> decide
  have nonsingular : ¬(13:Int)∣8*T*(j+z)+rho := by
    intro h
    have mul := Int.dvd_sub h r
    rw [show 8*T*(j+z)+rho-rho=8*T*(j+z) by omega,
      ←Int.dvd_gcd_mul_iff_dvd_mul,gcd13_unit unit,Int.ofNat_one,Int.one_mul] at mul
    exact nz mul
  have gg : (169:Int).gcd (8*T*(j+z)+rho)=1 :=
    Nat.gcd_pow_left_of_gcd_eq_one (k:=2) (gcd13_unit nonsingular)
  have jj := lift_unique gg hi hk
  exact order39_index (Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp jj))

theorem same_residue_test {m E T rho j k : Int}
    (h : m∣j-k) : (m∣Signed E T rho j) ↔ (m∣Signed E T rho k) := by
  have e : Signed E T rho k - Signed E T rho j = (8*T*(j+k)+rho)*(j-k) := by
    unfold Signed
    grind only
  have hh : m∣Signed E T rho k-Signed E T rho j := by
    rw [e]
    exact Int.dvd_mul_of_dvd_right h
  constructor
  · intro g
    have sm := Int.dvd_add hh g
    simpa using sm
  · intro g
    have sm := Int.dvd_sub g hh
    rwa [show Signed E T rho k-(Signed E T rho k-Signed E T rho j)=
      Signed E T rho j by omega] at sm

theorem signed_period39 (E T rho : Int) (i : Nat) :
    ((169:Int)∣Signed E T rho (3^i)) ↔ ((169:Int)∣Signed E T rho (3^(i%39))) :=
  same_residue_test (Int.dvd_iff_emod_eq_zero.mpr
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp (period39 i)))

theorem short_box {lo hi i j : Nat} (ilo : lo≤i) (ihi : i≤hi)
    (jlo : lo≤j) (jhi : j≤hi) (short : hi-lo<39)
    (phase : i%39=j%39) : i=j := by omega

def stockReverse (rho : Int) (i : Nat) : Int :=
  164*(3:Int)^(2*i)-8*118*66^2-rho*66*3^i

theorem literal_phase_table :
    (∀ i : Fin 39, stockReverse 39 i.val %169=0 ↔ i.val=0) ∧
    (∀ i : Fin 39, stockReverse 130 i.val %169=0 ↔ i.val=36) ∧
    (∀ i : Fin 39, stockReverse 0 i.val %13=0 ↔ i.val%3=0) ∧
    ((3:Int)^39 %169=1) := by
  unfold stockReverse
  decide +kernel

end D13AxisInverse

#print axioms D13AxisInverse.normalize
#print axioms D13AxisInverse.stock_gcd
#print axioms D13AxisInverse.divides_ternary
#print axioms D13AxisInverse.ternary_height_unique
#print axioms D13AxisInverse.height_square
#print axioms D13AxisInverse.signed_read
#print axioms D13AxisInverse.reverse_read
#print axioms D13AxisInverse.lift_unique
#print axioms D13AxisInverse.literal_phase_table
#print axioms D13AxisInverse.native_gap
#print axioms D13AxisInverse.lower_height
#print axioms D13AxisInverse.signed_address_unique
#print axioms D13AxisInverse.signed_period39
#print axioms D13AxisInverse.short_box
#print axioms D13AxisInverse.recovered_products
#print axioms D13AxisInverse.construct
