import Std

namespace PrimeFloorCaps

/-- The two conventions for the upper endpoint of an exact product cap. -/
inductive Upper
  | closed
  | strict

def Upper.Allows (mode : Upper) (value cap : Nat) : Prop :=
  match mode with
  | .closed => value ≤ cap
  | .strict => value < cap

theorem Upper.lower {mode : Upper} {lo value cap : Nat}
    (hlo : lo ≤ value) (hcap : mode.Allows value cap) : mode.Allows lo cap := by
  cases mode with
  | closed => exact Nat.le_trans hlo hcap
  | strict => exact Nat.lt_of_le_of_lt hlo hcap

def Prime (p : Nat) : Prop :=
  1 < p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

/-- A certificate is a proof of this primewise implication.
Each labeled occurrence needs only its own prime membership premise. -/
def PrimeFloor (stock bound : Nat) : Prop :=
  ∀ p : Nat, Prime p → p ∣ stock → bound ≤ p

theorem pair_product_floor {A B p q : Nat} (hp : A ≤ p) (hq : B ≤ q) :
    A*B ≤ p*q :=
  Nat.mul_le_mul hp hq

theorem triple_product_floor {A B C p q r : Nat}
    (hp : A ≤ p) (hq : B ≤ q) (hr : C ≤ r) :
    (A*B)*C ≤ (p*q)*r :=
  Nat.mul_le_mul (pair_product_floor hp hq) hr

/-- The enhanced floor can apply to either of the two labeled factors. -/
theorem pair_one_raised {B R p q : Nat} (hp : B ≤ p) (hq : B ≤ q)
    (raised : R ≤ p ∨ R ≤ q) : R*B ≤ p*q := by
  rcases raised with h | h
  · exact pair_product_floor h hq
  · exact (Nat.mul_comm q p) ▸ pair_product_floor h hp

/-- One raised occurrence contributes one raised multiplier, in any role. -/
theorem triple_one_raised {B R p q r : Nat} (hp : B ≤ p) (hq : B ≤ q) (hr : B ≤ r)
    (raised : R ≤ p ∨ R ≤ q ∨ R ≤ r) : (R*B)*B ≤ (p*q)*r := by
  rcases raised with h | h | h
  · exact triple_product_floor h hq hr
  · simpa [Nat.mul_comm R B] using (triple_product_floor hp h hr)
  · simpa [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using
      (triple_product_floor hp hq h)

theorem pair_certified_cap {A B X Y p q U : Nat} (mode : Upper)
    (hA : PrimeFloor X A) (hB : PrimeFloor Y B)
    (pp : Prime p) (pq : Prime q) (dp : p ∣ X) (dq : q ∣ Y)
    (cap : mode.Allows (p*q) U) : mode.Allows (A*B) U :=
  mode.lower (pair_product_floor (hA p pp dp) (hB q pq dq)) cap

theorem triple_certified_cap {A B C X Y Z p q r U : Nat} (mode : Upper)
    (hA : PrimeFloor X A) (hB : PrimeFloor Y B) (hC : PrimeFloor Z C)
    (pp : Prime p) (pq : Prime q) (pr : Prime r)
    (dp : p ∣ X) (dq : q ∣ Y) (dr : r ∣ Z)
    (cap : mode.Allows ((p*q)*r) U) : mode.Allows ((A*B)*C) U :=
  mode.lower (triple_product_floor (hA p pp dp) (hB q pq dq) (hC r pr dr)) cap

/-- When the only conditions on factors are their floors, the lower
product bound is attained. -/
theorem pair_floor_feasible (mode : Upper) (A B U : Nat) :
    (∃ p q, A ≤ p ∧ B ≤ q ∧ mode.Allows (p*q) U) ↔ mode.Allows (A*B) U := by
  constructor
  · rintro ⟨p,q,hp,hq,h⟩
    exact mode.lower (pair_product_floor hp hq) h
  · intro h
    exact ⟨A,B,Nat.le_refl _,Nat.le_refl _,h⟩

theorem triple_floor_feasible (mode : Upper) (A B C U : Nat) :
    (∃ p q r, A ≤ p ∧ B ≤ q ∧ C ≤ r ∧ mode.Allows ((p*q)*r) U) ↔
      mode.Allows ((A*B)*C) U := by
  constructor
  · rintro ⟨p,q,r,hp,hq,hr,h⟩
    exact mode.lower (triple_product_floor hp hq hr) h
  · intro h
    exact ⟨A,B,C,Nat.le_refl _,Nat.le_refl _,Nat.le_refl _,h⟩

/-- An equality between two factors makes both floors apply to the same
value, which still occurs twice in the product. -/
theorem repeated_square_feasible (mode : Upper) (A B U : Nat) :
    (∃ p, A ≤ p ∧ B ≤ p ∧ mode.Allows (p*p) U) ↔
      mode.Allows ((max A B)*(max A B)) U := by
  constructor
  · rintro ⟨p,hp,hq,h⟩
    have hmax := Nat.max_le.mpr ⟨hp,hq⟩
    exact mode.lower (pair_product_floor hmax hmax) h
  · intro h
    exact ⟨max A B,Nat.le_max_left _ _,Nat.le_max_right _ _,h⟩

theorem repeated_triple_feasible (mode : Upper) (A B C U : Nat) :
    (∃ p q, A ≤ p ∧ B ≤ p ∧ C ≤ q ∧ mode.Allows ((p*p)*q) U) ↔
      mode.Allows (((max A B)*(max A B))*C) U := by
  constructor
  · rintro ⟨p,q,hp,hr,hq,h⟩
    have hmax := Nat.max_le.mpr ⟨hp,hr⟩
    exact mode.lower (triple_product_floor hmax hmax hq) h
  · intro h
    exact ⟨max A B,C,Nat.le_max_left _ _,Nat.le_max_right _ _,Nat.le_refl _,h⟩

/-- The exact cap on a remaining factor when the positive multiplier
is known. The strict case includes the guard for a zero upper cap. -/
def Upper.CofactorAllows (mode : Upper) (multiplier factor cap : Nat) : Prop :=
  match mode with
  | .closed => factor ≤ cap/multiplier
  | .strict => 0 < cap ∧ factor ≤ (cap-1)/multiplier

theorem cofactor_iff (mode : Upper) {d q U : Nat} (hd : 0 < d) :
    mode.Allows (d*q) U ↔ mode.CofactorAllows d q U := by
  cases mode with
  | closed =>
    change d*q ≤ U ↔ q ≤ U/d
    rw [Nat.le_div_iff_mul_le hd,Nat.mul_comm q d]
  | strict =>
    change d*q < U ↔ 0 < U ∧ q ≤ (U-1)/d
    rw [Nat.le_div_iff_mul_le hd,Nat.mul_comm q d]
    omega

/-- A lower multiplier gives a necessary cofactor cap. This can be one
certified floor or the product of two certified floors. -/
theorem cofactor_from_lower (mode : Upper) {A d q U : Nat}
    (hA : 0 < A) (hl : A ≤ d) (h : mode.Allows (d*q) U) :
    mode.CofactorAllows A q U :=
  (cofactor_iff mode hA).1 (mode.lower (Nat.mul_le_mul_right q hl) h)

theorem triple_cofactor_all_roles (mode : Upper) {A B C p q r U : Nat}
    (hA : 0 < A) (hB : 0 < B) (hC : 0 < C)
    (hp : A ≤ p) (hq : B ≤ q) (hr : C ≤ r)
    (h : mode.Allows ((p*q)*r) U) :
    mode.CofactorAllows (B*C) p U ∧ mode.CofactorAllows (A*C) q U ∧
      mode.CofactorAllows (A*B) r U := by
  refine ⟨cofactor_from_lower mode (Nat.mul_pos hB hC) (pair_product_floor hq hr) ?_,
    cofactor_from_lower mode (Nat.mul_pos hA hC) (pair_product_floor hp hr) ?_,
    cofactor_from_lower mode (Nat.mul_pos hA hB) (pair_product_floor hp hq) h⟩
  · simpa [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using h
  · simpa [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using h

theorem prime_three : Prime 3 := by
  refine ⟨by decide,?_⟩
  intro d hd
  have h1 := Nat.le_of_dvd (by decide : 0 < 3) hd
  have h2 : d ≠ 0 := by
    intro he
    subst d
    exact (by decide : ¬0 ∣ 3) hd
  have h3 : d ≠ 2 := by
    intro he
    subst d
    exact (by decide : ¬2 ∣ 3) hd
  omega

theorem floor_three : PrimeFloor 3 3 := by
  intro p hp hdiv
  rcases prime_three.2 p hdiv with he | he
  · have h := hp.1
    omega
  · omega

/-- A real prime can appear in two labels, even if the modulus does not
contain its square. The closed cap 9 admits the pair (3,3). -/
theorem equal_floor_controls :
    PrimeFloor 3 3 ∧ Prime 3 ∧ (3 : Nat) ∣ 3 ∧ ¬(9 : Nat) ∣ 3 ∧
    Upper.closed.Allows (3*3) 9 ∧ ¬Upper.strict.Allows (3*3) 9 ∧
    ¬Upper.closed.Allows (3*3) 8 := by
  refine ⟨floor_three,prime_three,by decide,by decide,?_⟩
  simp only [Upper.Allows]
  decide

theorem repeated_and_raised_controls :
    (∃ p q, 2 ≤ p ∧ 2 ≤ p ∧ 3 ≤ q ∧ Upper.closed.Allows ((p*p)*q) 12) ∧
    ¬ (∃ p q, 2 ≤ p ∧ 2 ≤ p ∧ 3 ≤ q ∧ Upper.strict.Allows ((p*p)*q) 12) ∧
    (3*2)*2 = 12 ∧ ¬ Upper.closed.Allows ((3*3)*2) 12 := by
  rw [repeated_triple_feasible,repeated_triple_feasible]
  simp only [Upper.Allows]
  decide

theorem cofactor_controls :
    Upper.closed.CofactorAllows 3 3 9 ∧ ¬Upper.strict.CofactorAllows 3 3 9 ∧
    Upper.strict.CofactorAllows 3 2 9 ∧ ¬Upper.strict.CofactorAllows 3 0 0 := by
  simp only [Upper.CofactorAllows]
  decide

end PrimeFloorCaps

#print axioms PrimeFloorCaps.Upper.lower
#print axioms PrimeFloorCaps.pair_product_floor
#print axioms PrimeFloorCaps.triple_product_floor
#print axioms PrimeFloorCaps.pair_one_raised
#print axioms PrimeFloorCaps.triple_one_raised
#print axioms PrimeFloorCaps.pair_certified_cap
#print axioms PrimeFloorCaps.triple_certified_cap
#print axioms PrimeFloorCaps.pair_floor_feasible
#print axioms PrimeFloorCaps.triple_floor_feasible
#print axioms PrimeFloorCaps.repeated_square_feasible
#print axioms PrimeFloorCaps.repeated_triple_feasible
#print axioms PrimeFloorCaps.cofactor_iff
#print axioms PrimeFloorCaps.cofactor_from_lower
#print axioms PrimeFloorCaps.triple_cofactor_all_roles
#print axioms PrimeFloorCaps.prime_three
#print axioms PrimeFloorCaps.floor_three
#print axioms PrimeFloorCaps.equal_floor_controls
#print axioms PrimeFloorCaps.repeated_and_raised_controls
#print axioms PrimeFloorCaps.cofactor_controls
