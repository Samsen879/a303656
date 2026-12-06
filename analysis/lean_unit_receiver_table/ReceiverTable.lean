import Std

namespace ReceiverTable

structure Receiver where
  numerator : Int
  linear : Int
  lower : Int
  upper : Int

def Congruent (p a b : Int) : Prop := a % p = b % p
def Inverse (p e i : Int) : Prop := Congruent p (e*i) 1
def SquareMod (p x : Int) : Prop := ∃ z : Int, Congruent p (z*z) x

instance (p x y : Int) : Decidable (Congruent p x y) :=
  inferInstanceAs (Decidable (x % p = y % p))

instance (p x i : Int) : Decidable (Inverse p x i) :=
  inferInstanceAs (Decidable (Congruent p (x*i) 1))

private theorem Congruent.mul {p a b c d : Int}
    (h₁ : Congruent p a b) (h₂ : Congruent p c d) :
    Congruent p (a*c) (b*d) := by
  unfold Congruent at *
  rw [Int.mul_emod a c, Int.mul_emod b d, h₁, h₂]

private theorem Congruent.sub {p a b c d : Int}
    (h₁ : Congruent p a b) (h₂ : Congruent p c d) :
    Congruent p (a-c) (b-d) := by
  unfold Congruent at *
  rw [Int.sub_emod a c, Int.sub_emod b d, h₁, h₂]

private theorem congruent_reduced (p a : Int) : Congruent p a (a%p) := by
  simp [Congruent]

private theorem square_congr {p a b : Int} (h : Congruent p a b) :
    SquareMod p a ↔ SquareMod p b :=
  ⟨fun ⟨z,hz⟩ => ⟨z,hz.trans h⟩, fun ⟨z,hz⟩ => ⟨z,hz.trans h.symm⟩⟩

def tableTrace (r : Receiver) (e i : Int) : Int := r.numerator*i - r.linear*e
def radicand (c t : Int) : Int := c - t*t

def directGate (p : Int) (r : Receiver) (e i : Int) : Prop :=
  SquareMod p (radicand r.lower (tableTrace r e i)) ∧
  SquareMod p (radicand r.upper (tableTrace r e i))

def clearedTrace (r : Receiver) (e : Int) : Int := r.numerator - r.linear*(e*e)

def clearedRadicand (r : Receiver) (e c : Int) : Int :=
  c*(e*e) - clearedTrace r e * clearedTrace r e

def clearedGate (p : Int) (r : Receiver) (e : Int) : Prop :=
  SquareMod p (clearedRadicand r e r.lower) ∧ SquareMod p (clearedRadicand r e r.upper)

def accepts (p : Int) (r : Receiver) (e : Int) : Prop :=
  ∃ i : Int, Inverse p e i ∧ directGate p r e i

/-- An exact quotient and the explicit inverse identify the literal quotient class. -/
theorem quotient_congr {p e i N k : Int} (hN : N = e*k) (hi : Inverse p e i) :
    Congruent p (N*i) k := by
  rw [hN, show e*k*i = k*(e*i) by ac_rfl]
  simpa only [Int.mul_one] using Congruent.mul (show Congruent p k k from rfl) hi

/-- Both actual signed integer squares give a necessary gate on the denominator. -/
theorem actual_squares_direct {p g h N e k i c₁ c₂ L M : Int}
    (hN : N = e*k) (hi : Inverse p e i)
    (hL : L*L = radicand c₁ (g*k-h*e))
    (hM : M*M = radicand c₂ (g*k-h*e)) :
    directGate p ⟨g*N, h, c₁, c₂⟩ e i := by
  have ht : Congruent p (tableTrace ⟨g*N, h, c₁, c₂⟩ e i) (g*k-h*e) := by
    unfold tableTrace
    rw [Int.mul_assoc g N i]
    exact Congruent.sub (Congruent.mul rfl (quotient_congr hN hi)) rfl
  have ht2 := Congruent.mul ht ht
  exact ⟨⟨L, (congrArg (· % p) hL).trans (Congruent.sub rfl ht2).symm⟩,
    ⟨M, (congrArg (· % p) hM).trans (Congruent.sub rfl ht2).symm⟩⟩

/-- Clearing the actual trace uses only the exact quotient. -/
theorem actual_cleared_trace {g h N e k c₁ c₂ : Int} (hN : N = e*k) :
    clearedTrace ⟨g*N, h, c₁, c₂⟩ e = e*(g*k-h*e) := by
  simp only [clearedTrace, hN, Int.mul_sub]
  congr 1 <;> ac_rfl

private theorem square_scale {p x : Int} (a : Int) :
    SquareMod p x → SquareMod p ((a*a)*x) := by
  rintro ⟨z,hz⟩
  refine ⟨a*z, ?_⟩
  rw [show (a*z)*(a*z) = (a*a)*(z*z) by ac_rfl]
  exact Congruent.mul rfl hz

/-- Multiplication by a unit square preserves and reflects square residues. -/
theorem square_scale_unit_iff {p e i x : Int} (hi : Inverse p e i) :
    SquareMod p ((e*e)*x) ↔ SquareMod p x := by
  refine ⟨?_, square_scale e⟩
  intro hs
  have h := square_scale i hs
  have he : (i*i)*((e*e)*x) = ((e*i)*(e*i))*x := by ac_rfl
  rw [he] at h
  exact (square_congr (by
    simpa only [Int.one_mul] using Congruent.mul (Congruent.mul hi hi)
      (show Congruent p x x from rfl))).mp h

theorem cleared_radicand_congr {p e i c : Int} {r : Receiver} (hi : Inverse p e i) :
    Congruent p (clearedRadicand r e c) ((e*e)*radicand c (tableTrace r e i)) := by
  have ht : Congruent p (e*tableTrace r e i) (clearedTrace r e) := by
    rw [tableTrace, clearedTrace, Int.mul_sub, show e*(r.numerator*i) = r.numerator*(e*i) by ac_rfl,
      show e*(r.linear*e) = r.linear*(e*e) by ac_rfl]
    apply Congruent.sub _ rfl
    simpa only [Int.mul_one] using Congruent.mul
      (show Congruent p r.numerator r.numerator from rfl) hi
  rw [clearedRadicand, radicand, Int.mul_sub,
    show (e*e)*c = c*(e*e) by ac_rfl,
    show (e*e)*(tableTrace r e i * tableTrace r e i) =
      (e*tableTrace r e i)*(e*tableTrace r e i) by ac_rfl]
  exact Congruent.sub rfl (Congruent.mul ht.symm ht.symm)

/-- This holds for any modulus with the stated inverse, including composite moduli. -/
theorem cleared_iff_direct {p e i : Int} {r : Receiver} (hi : Inverse p e i) :
    clearedGate p r e ↔ directGate p r e i := by
  unfold clearedGate directGate
  exact and_congr ((square_congr (cleared_radicand_congr hi)).trans (square_scale_unit_iff hi))
    ((square_congr (cleared_radicand_congr hi)).trans (square_scale_unit_iff hi))

theorem accepts_iff_unit_and_cleared {p e : Int} {r : Receiver} :
    accepts p r e ↔ (∃ i : Int, Inverse p e i) ∧ clearedGate p r e := by
  constructor
  · rintro ⟨i,hi,hg⟩
    exact ⟨⟨i,hi⟩, (cleared_iff_direct hi).mpr hg⟩
  · rintro ⟨⟨i,hi⟩,hg⟩
    exact ⟨i,hi, (cleared_iff_direct hi).mp hg⟩

theorem accepts_congr {p x y : Int} {r : Receiver} (h : Congruent p x y) :
    accepts p r x ↔ accepts p r y := by
  have transfer {a b : Int} (hab : Congruent p a b) : accepts p r a → accepts p r b := by
    rintro ⟨i,hi,h₁,h₂⟩
    have ht : Congruent p (tableTrace r a i) (tableTrace r b i) :=
      Congruent.sub rfl (Congruent.mul rfl hab)
    have hs := Congruent.mul ht ht
    exact ⟨i, (Congruent.mul hab.symm rfl).trans hi,
      (square_congr (Congruent.sub rfl hs)).mp h₁,
      (square_congr (Congruent.sub rfl hs)).mp h₂⟩
  exact ⟨transfer h, transfer h.symm⟩


theorem inverse_mul {p a b i j : Int} (ha : Inverse p a i) (hb : Inverse p b j) :
    Inverse p (a*b) (i*j) := by
  unfold Inverse
  rw [show (a*b)*(i*j) = (a*i)*(b*j) by ac_rfl]
  simpa only [Int.one_mul] using Congruent.mul ha hb

theorem no_inverse_of_zero {p e : Int} (hp : 1 < p) (he : e%p = 0) :
    ¬ ∃ i : Int, Inverse p e i := by
  rintro ⟨i,hi⟩
  have hOne : (1 : Int)%p = 1 := Int.emod_eq_of_lt (by decide) hp
  simp only [Inverse, Congruent, Int.mul_emod e i, he, Int.zero_mul, Int.zero_emod, hOne] at hi
  omega

def representatives (p : Nat) : List Int := (List.range p).map (fun a : Nat => (a : Int))

theorem mem_representatives {p : Nat} {x : Int} :
    x ∈ representatives p ↔ 0 ≤ x ∧ x < (p : Int) := by
  simp only [representatives, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨a,ha,rfl⟩
    omega
  · rintro ⟨hl,hu⟩
    exact ⟨x.toNat, by omega, Int.toNat_of_nonneg hl⟩

private theorem residue_mem {p : Nat} (hp : 0 < p) (x : Int) : x%(p : Int) ∈ representatives p :=
  mem_representatives.mpr ⟨Int.emod_nonneg _ (by omega), Int.emod_lt_of_pos _ (by omega)⟩

def unitCheck (p : Nat) (e : Int) : Bool :=
  (representatives p).any (fun i => decide (Inverse (p : Int) e i))

def squareCheck (p : Nat) (a : Int) : Bool :=
  (representatives p).any (fun z => decide (Congruent (p : Int) (z*z) a))

theorem unitCheck_spec {p : Nat} {e : Int} (hp : 0 < p) :
    unitCheck p e = true ↔ ∃ i : Int, Inverse (p : Int) e i := by
  rw [unitCheck, List.any_eq_true]
  constructor
  · rintro ⟨i,_,hi⟩
    exact ⟨i, of_decide_eq_true hi⟩
  · rintro ⟨i,hi⟩
    have h : Inverse (p : Int) e (i%(p : Int)) :=
      (Congruent.mul rfl (congruent_reduced _ _).symm).trans hi
    exact ⟨_, residue_mem hp i, decide_eq_true h⟩

theorem squareCheck_spec {p : Nat} {a : Int} (hp : 0 < p) :
    squareCheck p a = true ↔ SquareMod (p : Int) a := by
  rw [squareCheck, List.any_eq_true]
  constructor
  · rintro ⟨z,_,hz⟩
    exact ⟨z, of_decide_eq_true hz⟩
  · rintro ⟨z,hz⟩
    have h := congruent_reduced (p : Int) z
    exact ⟨_, residue_mem hp z, decide_eq_true ((Congruent.mul h.symm h.symm).trans hz)⟩

/-- The emitted table is guarded by an inverse check and uses cleared squares. -/
def eTable (p : Nat) (r : Receiver) : List Int :=
  (representatives p).filter (fun e => unitCheck p e &&
    (squareCheck p (clearedRadicand r e r.lower) && squareCheck p (clearedRadicand r e r.upper)))

theorem eTable_lookup {p : Nat} {r : Receiver} {e : Int} (hp : 0 < p) :
    e%(p : Int) ∈ eTable p r ↔ accepts (p : Int) r e := by
  simp only [eTable, List.mem_filter, Bool.and_eq_true_iff, unitCheck_spec hp, squareCheck_spec hp]
  change (e%(p : Int) ∈ representatives p ∧
    (∃ i : Int, Inverse (p : Int) (e%(p : Int)) i) ∧ clearedGate (p : Int) r (e%(p : Int))) ↔
      accepts (p : Int) r e
  rw [← accepts_iff_unit_and_cleared]
  exact (and_iff_right (residue_mem hp e)).trans (accepts_congr (congruent_reduced _ _)).symm

/-- Filter canonical u classes by Euclidean multiplication by the actual E. -/
def pullbackTable (p : Nat) (E : Int) (table : List Int) : List Int :=
  (representatives p).filter (fun u => decide ((E*u)%(p : Int) ∈ table))

theorem pullback_lookup {p : Nat} {r : Receiver} {E u : Int} (hp : 0 < p) :
    u%(p : Int) ∈ pullbackTable p E (eTable p r) ↔ accepts (p : Int) r (E*u) := by
  have hMul : (E*(u%(p : Int)))%(p : Int) = (E*u)%(p : Int) :=
    Congruent.mul rfl (congruent_reduced _ _).symm
  simp only [pullbackTable, List.mem_filter, decide_eq_true_eq, hMul, eTable_lookup hp]
  exact and_iff_right (residue_mem hp u)

theorem actual_squares_pullback {p : Nat} {E u e g h N k i c₁ c₂ L M : Int}
    (hp : 0 < p) (he : e = E*u) (hN : N = e*k) (hi : Inverse (p : Int) e i)
    (hL : L*L = radicand c₁ (g*k-h*e)) (hM : M*M = radicand c₂ (g*k-h*e)) :
    u%(p : Int) ∈ pullbackTable p E (eTable p ⟨g*N,h,c₁,c₂⟩) := by
  refine (pullback_lookup hp).mpr ?_
  rw [← he]
  exact ⟨i,hi,actual_squares_direct hN hi hL hM⟩

end ReceiverTable
