import Std

namespace FiniteResidue

abbrev Poly := List Int

def eval (x : Int) : Poly → Int
  | [] => 0
  | c :: f => c + x * eval x f

def add : Poly → Poly → Poly
  | [], g => g
  | f, [] => f
  | c :: f, d :: g => (c + d) :: add f g

def scale (c : Int) (f : Poly) : Poly := f.map (c * ·)

def mul : Poly → Poly → Poly
  | [], _ => []
  | c :: f, g => add (scale c g) (0 :: mul f g)

theorem eval_add (x : Int) (f g : Poly) :
    eval x (add f g) = eval x f + eval x g := by
  induction f generalizing g with
  | nil => simp [add, eval]
  | cons c f ih =>
    cases g with
    | nil => simp [add, eval]
    | cons d g =>
      simp only [add, eval, ih, Int.mul_add]
      omega

theorem eval_scale (x c : Int) (f : Poly) :
    eval x (scale c f) = c * eval x f := by
  induction f with
  | nil => simp [scale, eval]
  | cons a f ih =>
    change c * a + x * eval x (scale c f) = c * (a + x * eval x f)
    rw [ih, Int.mul_add, Int.mul_left_comm x c]

theorem eval_mul (x : Int) (f g : Poly) :
    eval x (mul f g) = eval x f * eval x g := by
  induction f with
  | nil => simp [mul, eval]
  | cons c f ih =>
    simp only [mul, eval_add, eval_scale, eval, ih, Int.zero_add,
      Int.add_mul, Int.mul_assoc]

def coeffZero (m : Int) (f : Poly) : Bool :=
  f.all (fun c => decide (c % m = 0))

theorem coeffZero_sound {m x : Int} {f : Poly} (h : coeffZero m f = true) :
    eval x f % m = 0 := by
  induction f with
  | nil => simp [eval]
  | cons c f ih =>
    change (decide (c % m = 0) && coeffZero m f) = true at h
    obtain ⟨hc, hf⟩ := Bool.and_eq_true_iff.mp h
    change (c + x * eval x f) % m = 0
    rw [Int.add_emod c (x * eval x f) m, Int.mul_emod x (eval x f) m,
      of_decide_eq_true hc, ih hf]
    simp

def congruent (m : Int) (f g : Poly) : Bool :=
  coeffZero m (add f (scale (-1) g))

theorem congruent_sound {m x : Int} {f g : Poly} (h : congruent m f g = true) :
    eval x f % m = eval x g % m := by
  have hz : eval x (add f (scale (-1) g)) % m = 0 := coeffZero_sound h
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  simpa [eval_add, eval_scale, Int.sub_eq_add_neg] using hz

def derivativeFrom (i : Nat) : Poly → Poly
  | [] => []
  | c :: f => (Int.ofNat i * c) :: derivativeFrom (i+1) f

def derivative (f : Poly) : Poly := derivativeFrom 1 f.tail

theorem eval_input_residue {m x y : Int} (h : x % m = y % m) (f : Poly) :
    eval x f % m = eval y f % m := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    simp only [eval]
    rw [Int.add_emod c (x * eval x f) m, Int.add_emod c (y * eval y f) m,
      Int.mul_emod x (eval x f) m, Int.mul_emod y (eval y f) m, h, ih]

theorem canonicalResidue (m : Nat) (hm : 0 < m) (x : Int) :
    ∃ z : Nat, z < m ∧ x % Int.ofNat m = Int.ofNat z % Int.ofNat m := by
  let r := x % Int.ofNat m
  have hnonneg : 0 ≤ r := Int.emod_nonneg x (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt hm))
  have hlt : r < Int.ofNat m := Int.emod_lt_of_pos x (Int.natCast_pos.mpr hm)
  have hz : Int.ofNat r.toNat = r := Int.toNat_of_nonneg hnonneg
  refine ⟨r.toNat, Int.ofNat_lt.mp (hz ▸ hlt), ?_⟩
  rw [hz]
  exact (Int.emod_emod x (Int.ofNat m)).symm

def rootFree (m : Nat) (f : Poly) : Bool :=
  (List.range m).all (fun x => decide (eval (Int.ofNat x) f % Int.ofNat m ≠ 0))

theorem rootFree_sound {m : Nat} {f : Poly} (h : rootFree m f = true)
    {x : Nat} (hx : x < m) : eval (Int.ofNat x) f % Int.ofNat m ≠ 0 := by
  exact of_decide_eq_true (List.all_eq_true.mp h x (List.mem_range.mpr hx))

theorem rootFree_integer {m : Nat} {f : Poly} (h : rootFree m f = true)
    (hm : 0 < m) (x : Int) : eval x f % Int.ofNat m ≠ 0 := by
  obtain ⟨z, hz, he⟩ := canonicalResidue m hm x
  rw [eval_input_residue he f]
  exact rootFree_sound h hz

def vanishesEverywhere (m : Nat) (f : Poly) : Bool :=
  (List.range m).all (fun x => decide (eval (Int.ofNat x) f % Int.ofNat m = 0))

theorem vanishesEverywhere_sound {m : Nat} {f : Poly}
    (h : vanishesEverywhere m f = true) {x : Nat} (hx : x < m) :
    eval (Int.ofNat x) f % Int.ofNat m = 0 :=
  of_decide_eq_true (List.all_eq_true.mp h x (List.mem_range.mpr hx))

def rootWitness (m : Nat) (f : Poly) (x : Nat) : Bool :=
  decide (x < m ∧ eval (Int.ofNat x) f % Int.ofNat m = 0)

theorem rootWitness_sound {m x : Nat} {f : Poly} (h : rootWitness m f x = true) :
    x < m ∧ eval (Int.ofNat x) f % Int.ofNat m = 0 :=
  of_decide_eq_true h

/-- Coefficient certificates give a root veto wherever the auxiliary polynomial vanishes. -/
theorem bezoutVeto {m : Int} {f r q a b s : Poly} {x : Int}
    (hr : congruent m s (add (mul q f) r) = true)
    (hb : congruent m (add (mul a f) (mul b r)) [1] = true)
    (hs : eval x s % m = 0) (hm : 1 % m ≠ 0) :
    eval x f % m ≠ 0 := by
  intro hf
  have h1 := congruent_sound (x := x) hr
  rw [eval_add, eval_mul, Int.add_emod (eval x q * eval x f) (eval x r) m,
      Int.mul_emod (eval x q) (eval x f) m, hf, hs] at h1
  have hz : eval x r % m = 0 := by simpa using h1.symm
  have h2 := congruent_sound (x := x) hb
  rw [eval_add, eval_mul, eval_mul,
      Int.add_emod (eval x a * eval x f) (eval x b * eval x r) m,
      Int.mul_emod (eval x a) (eval x f) m,
      Int.mul_emod (eval x b) (eval x r) m, hf, hz] at h2
  exact hm (by simpa [eval] using h2.symm)

abbrev Pair := Nat × Nat

def qmul (d : Nat) (v w : Pair) : Pair :=
  (v.1 * w.1 + d * v.2 * w.2, v.1 * w.2 + v.2 * w.1)

def redact (m : Nat) (v : Pair) : Pair :=
  (v.1 % m, v.2 % m)

theorem redact_qmul (m d : Nat) (v w : Pair) :
    redact m (qmul d v w) = redact m (qmul d (redact m v) (redact m w)) := by
  have hthree (a b c : Nat) :
      (a * (b % m) * (c % m)) % m = (a * b * c) % m := by
    rw [Nat.mul_mod_mod, Nat.mul_right_comm a (b % m) c,
      Nat.mul_mod_mod, Nat.mul_right_comm a c b]
  rcases v with ⟨a,b⟩
  rcases w with ⟨c,e⟩
  apply Prod.ext
  · simp only [redact, qmul]
    rw [Nat.add_mod (a*c) (d*b*e) m,
        Nat.add_mod (a%m*(c%m)) (d*(b%m)*(e%m)) m]
    simp only [Nat.mod_mul_mod, Nat.mul_mod_mod, hthree]
  · simp only [redact, qmul]
    rw [Nat.add_mod (a*e) (b*c) m,
        Nat.add_mod (a%m*(e%m)) (b%m*(c%m)) m]
    simp only [Nat.mod_mul_mod, Nat.mul_mod_mod]

def exactPower (d : Nat) (g : Pair) : Nat → Pair
  | 0 => (1,0)
  | n+1 => qmul d (exactPower d g n) g

def pell (m d : Nat) (g : Pair) : Nat → Pair
  | 0 => redact m (1,0)
  | n+1 => redact m (qmul d (pell m d g n) (redact m g))

theorem pell_reduces (m d : Nat) (g : Pair) (n : Nat) :
    pell m d g n = redact m (exactPower d g n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [pell, exactPower, ih]
    exact (redact_qmul m d (exactPower d g n) g).symm

theorem period_shift {m d span : Nat} {g : Pair}
    (h : pell m d g span = pell m d g 0) (n : Nat) :
    pell m d g (span+n) = pell m d g n := by
  induction n with
  | zero => exact h
  | succ n ih =>
    rw [Nat.add_succ]
    simp only [pell, ih]

theorem period_multiple {m d span : Nat} {g : Pair}
    (h : pell m d g span = pell m d g 0) (k : Nat) :
    pell m d g (span*k) = pell m d g 0 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Nat.mul_succ, Nat.add_comm (span*k) span, period_shift h, ih]

def noEarlierReturn (m d span : Nat) (g : Pair) : Bool :=
  (List.range span).all (fun n => decide (0 < n → pell m d g n ≠ pell m d g 0))

theorem noEarlierReturn_sound {m d span n : Nat} {g : Pair}
    (h : noEarlierReturn m d span g = true) (hn : n < span) (hpos : 0 < n) :
    pell m d g n ≠ pell m d g 0 :=
  of_decide_eq_true (List.all_eq_true.mp h n (List.mem_range.mpr hn)) hpos

end FiniteResidue
