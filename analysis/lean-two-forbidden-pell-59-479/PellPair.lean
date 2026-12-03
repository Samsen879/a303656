import Std

namespace PellPair

abbrev Pair := Int × Int

def one : Pair := (1, 0)
def step : Pair := (4, 1)
def mul (x y : Pair) : Pair :=
  (x.1 * y.1 + 15 * (x.2 * y.2), x.1 * y.2 + x.2 * y.1)

def power (x : Pair) : Nat → Pair
  | 0 => one
  | n + 1 => mul (power x n) x

def reduce (m : Int) (x : Pair) : Pair := (x.1 % m, x.2 % m)

def residue (s : Int) (x : Pair) : Int := 70 * (x.1 + 3 * x.2)^2 + 4 - s

def modMul (m : Int) (x y : Pair) : Pair := reduce m (mul x y)

def binary (m : Int) (x : Pair) : Nat → Nat → Option Pair
  | _, 0 => some (reduce m one)
  | 0, _ + 1 => none
  | fuel + 1, n + 1 => do
    let half ← binary m x fuel ((n + 1) / 2)
    let square := modMul m half half
    return if (n + 1) % 2 = 0 then square else modMul m square (reduce m x)

theorem mul_assoc (x y z : Pair) : mul (mul x y) z = mul x (mul y z) := by
  apply Prod.ext <;> simp only [mul] <;> grind

theorem mul_one (x : Pair) : mul x one = x := by
  simp [mul, one]

theorem power_add (x : Pair) (m n : Nat) :
    power x (m + n) = mul (power x m) (power x n) := by
  induction n with
  | zero => simp [power, mul_one]
  | succ n ih => rw [Nat.add_succ, power, ih, mul_assoc, power]

private theorem mod_add {m a b c d : Int} (h₁ : a % m = c % m)
    (h₂ : b % m = d % m) : (a + b) % m = (c + d) % m := by
  rw [Int.add_emod a b m, h₁, h₂, ← Int.add_emod]

private theorem mod_mul {m a b c d : Int} (h₁ : a % m = c % m)
    (h₂ : b % m = d % m) : (a * b) % m = (c * d) % m := by
  rw [Int.mul_emod a b m, h₁, h₂, ← Int.mul_emod]

private theorem mod_sub {m a b c d : Int} (h₁ : a % m = c % m)
    (h₂ : b % m = d % m) : (a - b) % m = (c - d) % m := by
  rw [Int.sub_emod a b m, h₁, h₂, ← Int.sub_emod]

theorem reduce_mul (m : Int) (x y : Pair) :
    modMul m (reduce m x) (reduce m y) = reduce m (mul x y) := by
  have hx₁ := Int.emod_emod x.1 m
  have hx₂ := Int.emod_emod x.2 m
  have hy₁ := Int.emod_emod y.1 m
  have hy₂ := Int.emod_emod y.2 m
  apply Prod.ext
  · exact mod_add (mod_mul hx₁ hy₁) (mod_mul rfl (mod_mul hx₂ hy₂))
  · exact mod_add (mod_mul hx₁ hy₂) (mod_mul hx₂ hy₁)

theorem residue_reduce (m s : Int) (x : Pair) :
    residue s (reduce m x) % m = residue s x % m := by
  have hl := mod_add (Int.emod_emod x.1 m) (mod_mul (rfl : 3 % m = 3 % m) (Int.emod_emod x.2 m))
  simp only [residue, Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact mod_sub (mod_add (mod_mul rfl (mod_mul hl hl)) rfl) rfl

/-- A successful binary residue evaluation denotes the ordinary exact power. -/
theorem binary_sound (m : Int) (x : Pair) (fuel n : Nat) (out : Pair)
    (h : binary m x fuel n = some out) : reduce m (power x n) = out := by
  induction fuel generalizing n out with
  | zero =>
    cases n with
    | zero => simpa [binary, power] using h
    | succ n => simp [binary] at h
  | succ fuel ih =>
    cases n with
    | zero => simpa [binary, power] using h
    | succ n =>
      cases hh : binary m x fuel ((n + 1) / 2) with
      | none => simp [binary, hh] at h
      | some half =>
        have hr := ih ((n + 1) / 2) half hh
        have hs : modMul m half half = reduce m (power x (((n + 1) / 2) + ((n + 1) / 2))) := by
          rw [← hr, reduce_mul, ← power_add]
        by_cases hp : (n + 1) % 2 = 0
        · have he : (n + 1) / 2 + (n + 1) / 2 = n + 1 := by omega
          simpa [binary, hh, hp, hs, he] using h
        · have he : (n + 1) / 2 + (n + 1) / 2 + 1 = n + 1 := by omega
          have hb : modMul m (modMul m half half) (reduce m x) =
              reduce m (power x (n + 1)) := by
            rw [hs, reduce_mul]
            conv => rhs; rw [← he, power]
          simpa [binary, hh, hp, hb] using h

def nativeResidual (s : Int) (j : Nat) : Int := residue s (power step j)

def nativeGood (p s : Int) (j : Nat) : Prop :=
  nativeResidual s j % p = 0 ∧ nativeResidual s j % (p*p) ≠ 0

theorem residue_cert (m s : Int) (j fuel : Nat) (out : Pair) (value : Int)
    (h : binary m step fuel j = some out) (hv : residue s out % m = value) :
    nativeResidual s j % m = value := by
  rw [nativeResidual, ← residue_reduce, binary_sound m step fuel j out h]
  exact hv

def scale (c : Int) (x : Pair) : Pair := (c * x.1, c * x.2)

def affine (p b : Int) (t : Nat) : Pair := (1, p * b * (t : Int))

private theorem scale_mul (c e : Int) (x y : Pair) :
    mul (scale c x) (scale e y) = scale (c*e) (mul x y) := by
  apply Prod.ext <;> simp only [mul, scale] <;> grind

private theorem scale_congr {m c : Int} {x y : Pair} (h : reduce m x = reduce m y) :
    reduce m (scale c x) = reduce m (scale c y) := by
  exact Prod.ext (mod_mul rfl (congrArg Prod.fst h)) (mod_mul rfl (congrArg Prod.snd h))

private theorem affine_step (p b : Int) (t : Nat) :
    reduce (p*p) (mul (affine p b t) (affine p b 1)) =
      reduce (p*p) (affine p b (t+1)) := by
  apply Prod.ext
  · have h : (mul (affine p b t) (affine p b 1)).1 =
        1 + (15 * b * b * (t : Int)) * (p*p) := by
      simp only [mul, affine, Int.natCast_one]
      grind
    change (mul (affine p b t) (affine p b 1)).1 % (p*p) = 1 % (p*p)
    rw [h, Int.add_mul_emod_self_right]
  · have h : (mul (affine p b t) (affine p b 1)).2 =
        (affine p b (t+1)).2 := by
      simp only [mul, affine, Int.natCast_succ]
      grind
    exact congrArg (fun z : Int => z % (p*p)) h

private theorem lifted_power {p b sign : Int} {z : Pair}
    (hz : reduce (p*p) z = reduce (p*p) (scale sign (affine p b 1))) (t : Nat) :
    reduce (p*p) (power z t) = reduce (p*p) (scale (sign^t) (affine p b t)) := by
  induction t with
  | zero => simp [power, one, scale, affine]
  | succ t ih =>
    rw [power, ← reduce_mul, ih, hz, reduce_mul, scale_mul, ← Int.pow_succ]
    exact scale_congr (affine_step p b t)

private theorem power_mul_index (x : Pair) (d t : Nat) :
    power x (d*t) = power (power x d) t := by
  induction t with
  | zero => simp [power]
  | succ t ih => rw [Nat.mul_succ, power_add, ih, power]

private theorem sign_square (s : Int) (hs : s*s = 1) (t : Nat) : s^t * s^t = 1 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Int.pow_succ]
    calc
      _ = (s^t * s^t) * (s*s) := by ac_rfl
      _ = 1 := by rw [ih, hs, Int.one_mul]

private theorem residue_scale (s c : Int) (x : Pair) (hc : c*c = 1) :
    residue s (scale c x) = residue s x := by
  have h : (c * x.1 + 3 * (c * x.2))^2 = (c*c) * (x.1 + 3*x.2)^2 := by grind
  simp only [residue, scale]
  rw [h, hc, Int.one_mul]

private theorem linear_readout (p b s : Int) (x : Pair) (t : Nat) :
    residue s (mul x (affine p b t)) % (p*p) =
      (residue s x + p * (140 * b * (x.1 + 3*x.2) * (15*x.2 + 3*x.1)) * (t : Int)) % (p*p) := by
  let v := b * (15*x.2 + 3*x.1) * (t : Int)
  have hcoord : (mul x (affine p b t)).1 + 3 * (mul x (affine p b t)).2 =
      (x.1 + 3*x.2) + p * v := by
    simp only [mul, affine, v]
    grind
  simp only [residue]
  rw [hcoord]
  have hexpand :
      70 * (x.1 + 3*x.2 + p*v)^2 + 4 - s =
      (70 * (x.1 + 3*x.2)^2 + 4 - s +
        p * (140 * b * (x.1 + 3*x.2) * (15*x.2 + 3*x.1)) * (t : Int)) +
        (70*v*v) * (p*p) := by
    simp only [v]
    grind
  rw [hexpand, Int.add_mul_emod_self_right]

/-- The square readout on an entire root class has an exact affine residue
    modulo p² once the signed step and seed are certified. -/
theorem affine_residue {p b sign s : Int} {r d : Nat} {x : Pair}
    (hs : sign * sign = 1)
    (hstep : reduce (p*p) (power step d) =
      reduce (p*p) (scale sign (affine p b 1)))
    (hseed : reduce (p*p) (power step r) = reduce (p*p) x)
    (t : Nat) :
    nativeResidual s (r+d*t) % (p*p) =
      (residue s x + p * (140 * b * (x.1 + 3*x.2) * (15*x.2 + 3*x.1)) * (t : Int)) % (p*p) := by
  rw [nativeResidual, power_add, power_mul_index, ← residue_reduce,
    ← reduce_mul, hseed, lifted_power hstep, reduce_mul]
  have hm : mul x (scale (sign^t) (affine p b t)) = scale (sign^t) (mul x (affine p b t)) := by
    simpa [scale] using scale_mul 1 (sign^t) x (affine p b t)
  rw [hm, residue_reduce, residue_scale _ _ _ (sign_square sign hs t)]
  exact linear_readout p b s x t

/-- A residue of p times a unit times the difference in absolute digits
    is divisible by p, and is divisible by p² exactly at the forbidden digit. -/
theorem absoluteDigit {p : Nat} {f j : Nat} {F c cInv : Int}
    (hp : 1 < p) (hf : f < p) (hInv : (cInv*c) % (p : Int) = 1)
    (hF : F % ((p : Int)*p) = ((p : Int) * (c*((j : Int)-f))) % ((p : Int)*p)) :
    F % (p : Int) = 0 ∧ (F % ((p : Int)*p) = 0 ↔ j % p = f) := by
  let P : Int := p
  have hp' : 0 < P := by
    change 0 < (p : Int)
    exact_mod_cast (show 0 < p by omega)
  change F % (P*P) = (P * (c*((j : Int)-f))) % (P*P) at hF
  change F % P = 0 ∧ (F % (P*P) = 0 ↔ j % p = f)
  constructor
  · have hdiv : P ∣ P*P := ⟨P, rfl⟩
    simpa [Int.emod_emod_of_dvd _ hdiv] using congrArg (fun z : Int => z % P) hF
  · rw [hF, Int.mul_emod_mul_of_pos _ _ hp']
    have hUnit (w : Int) : (c*w) % P = 0 ↔ w % P = 0 := by
      constructor
      · intro hw
        have hmul : (cInv * (c*w)) % P = 0 := by
          rw [Int.mul_emod, hw, Int.mul_zero, Int.zero_emod]
        rw [← Int.mul_assoc, Int.mul_emod, hInv, Int.one_mul, Int.emod_emod] at hmul
        exact hmul
      · intro hw
        rw [Int.mul_emod, hw, Int.mul_zero, Int.zero_emod]
    have hf' : (f : Int) % P = f := by
      exact Int.emod_eq_of_lt (by omega) (by change (f : Int) < (p : Int); exact_mod_cast hf)
    have hZero (y : Int) : P * y = 0 ↔ y = 0 := by
      rw [Int.mul_eq_zero, or_iff_right (Int.ne_of_gt hp')]
    rw [hZero, hUnit, ← Int.emod_eq_emod_iff_emod_sub_eq_zero, hf']
    change ((j : Int) % (p : Int) = (f : Int)) ↔ j % p = f
    exact_mod_cast (Iff.rfl : j % p = f ↔ j % p = f)

/-- Two congruence checks on the constant and slope export an exact
    absolute-digit classification for every index in the given root class. -/
theorem classify {p d r f : Nat} {s b sign c cInv : Int} {x : Pair}
    (hp : 1 < p) (hf : f < p) (hInv : (cInv*c) % (p : Int) = 1)
    (hs : sign * sign = 1)
    (hstep : reduce ((p : Int)*p) (power step d) =
      reduce ((p : Int)*p) (scale sign (affine p b 1)))
    (hseed : reduce ((p : Int)*p) (power step r) = reduce ((p : Int)*p) x)
    (hconstant : residue s x % ((p : Int)*p) =
      ((p : Int)*c*((r : Int)-f)) % ((p : Int)*p))
    (hslope : ((p : Int)*(140*b*(x.1+3*x.2)*(15*x.2+3*x.1))) % ((p : Int)*p) =
      ((p : Int)*c*(d : Int)) % ((p : Int)*p))
    (j : Nat) (hj : j % d = r) :
    nativeResidual s j % (p : Int) = 0 ∧
      (nativeResidual s j % ((p : Int)*p) = 0 ↔ j % p = f) := by
  obtain ⟨t, ht⟩ : ∃ t : Nat, j = r+d*t := ⟨j/d, by
    have h := Nat.mod_add_div j d
    omega⟩
  apply absoluteDigit hp hf hInv
  rw [ht, affine_residue hs hstep hseed]
  calc
    _ = ((p : Int)*c*((r : Int)-f) + (p : Int)*c*(d : Int)*(t : Int)) % ((p : Int)*p) :=
      mod_add hconstant (mod_mul hslope rfl)
    _ = _ := by
      congr 1
      simp only [Int.natCast_add, Int.natCast_mul]
      grind

#print axioms absoluteDigit
#print axioms classify

#print axioms affine_residue

#print axioms binary_sound
#print axioms residue_cert

end PellPair
