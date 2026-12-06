import Std

namespace PellReduction3558

abbrev Pair := Int × Int

def SquareTest (s r : Int) : Prop := r*r = 15*(s-4)*(s-32)
def norm (p : Pair) : Int := p.1*p.1 - 15*(p.2*p.2)
abbrev Cone (p : Pair) : Prop := 14 ≤ p.1 ∧ 0 ≤ p.2

private theorem small_square15 :
    ∀ u : Fin 15, ((u.val : Int)*(u.val : Int)) % 15 = 0 → u.val = 0 := by decide

/-- Squares divisible by 15 have roots divisible by 15, including negative roots. -/
theorem div15_of_square {r : Int} (h : (r*r)%15 = 0) : r%15 = 0 := by
  have hl : 0 ≤ r % 15 := Int.emod_nonneg _ (by decide)
  have hu : r % 15 < 15 := Int.emod_lt_of_pos _ (by decide)
  let u : Fin 15 := ⟨(r%15).toNat, by omega⟩
  have hcast : (u.val : Int) = r%15 := Int.toNat_of_nonneg hl
  have hs : ((u.val : Int)*(u.val : Int))%15 = 0 := by
    rw [hcast, ← Int.mul_emod]
    exact h
  have := small_square15 u hs
  omega

/-- Exact signed division for the square-to-norm conversion. -/
theorem square_iff_norm (s r : Int) :
    SquareTest s r ↔ r%15 = 0 ∧ norm (s-18,r/15) = 196 := by
  constructor
  · intro h
    have d : r%15 = 0 := div15_of_square (by
      rw [SquareTest] at h
      rw [h]
      simp [Int.mul_assoc])
    have hr : 15*(r/15) = r := Int.mul_ediv_cancel_of_emod_eq_zero d
    have h' : (15*(r/15))*(15*(r/15)) = 15*(s-4)*(s-32) := by simpa only [hr] using h
    refine ⟨d, ?_⟩
    simp only [norm]
    grind
  · rintro ⟨d,h⟩
    have hr : 15*(r/15) = r := Int.mul_ediv_cancel_of_emod_eq_zero d
    simp only [norm] at h
    unfold SquareTest
    rw [← hr]
    grind

theorem square_reflection (s r : Int) :
    SquareTest (36-s) r ↔ SquareTest s r := by
  unfold SquareTest
  grind

private theorem self_nonneg (x : Int) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem no_middle_square {s r : Int} (hl : 4 < s) (hu : s < 32) :
    ¬ SquareTest s r := by
  intro h
  have hr : 0 ≤ r*r := self_nonneg _
  have hp : 0 < 15*(s-4) := Int.mul_pos (by decide) (by omega)
  have hn : 15*(s-4)*(s-32) < 0 := Int.mul_neg_of_pos_of_neg hp (by omega)
  unfold SquareTest at h
  omega

theorem zero_root_iff {s r : Int} (hs : 32 ≤ s) (h : SquareTest s r) :
    r = 0 ↔ s = 32 := by
  unfold SquareTest at h
  constructor
  · intro hr
    by_cases hn : s = 32
    · exact hn
    · have hp : 0 < 15*(s-4)*(s-32) :=
        Int.mul_pos (Int.mul_pos (by decide) (by omega)) (by omega)
      rw [hr, Int.zero_mul] at h
      omega
  · intro hs'
    rw [hs'] at h
    have hzero : r*r = 0 := h
    exact (Int.mul_eq_zero.mp hzero).elim id id

def step (p : Pair) : Pair := (4*p.1+15*p.2, p.1+4*p.2)
def back (p : Pair) : Pair := (4*p.1-15*p.2, 4*p.2-p.1)

theorem norm_step (p : Pair) : norm (step p) = norm p := by
  simp only [norm, step]
  grind

theorem norm_back (p : Pair) : norm (back p) = norm p := by
  simp only [norm, back]
  grind

theorem step_back (p : Pair) : step (back p) = p := by
  apply Prod.ext <;> simp only [step,back] <;> omega

theorem back_step (p : Pair) : back (step p) = p := by
  apply Prod.ext <;> simp only [step,back] <;> omega

theorem cone_step {p : Pair} (hc : Cone p) : Cone (step p) := by
  obtain ⟨hx, hz⟩ := hc
  change 14 ≤ 4*p.1+15*p.2 ∧ 0 ≤ p.1+4*p.2
  omega

/-- Nonnegative square comparison, used to keep the inverse in the positive cone. -/
private theorem lt_of_squares_nonneg {a b : Int} (hb : 0 ≤ b) (h : a*a < b*b) : a < b := by
  by_cases hn : a < b
  · exact hn
  · have := Int.mul_self_le_mul_self hb (show b ≤ a by omega)
    omega

/-- One exact inverse step in the nonnegative half of the Pell hyperbola. -/
theorem back_descent {p : Pair} (hc : Cone p) (hn : norm p = 196) (ht : p.1 ≤ 4*p.2) :
    Cone (back p) ∧ (back p).2 < p.2 := by
  obtain ⟨hx,hz⟩ := hc
  have pq : p.1*p.1 - 15*(p.2*p.2) = 196 := hn
  have hz2 := self_nonneg p.2
  have h3 : 3*p.2 < p.1 := by
    apply lt_of_squares_nonneg (by omega)
    grind
  have h4 : 15*p.2 < 4*p.1 := by
    apply lt_of_squares_nonneg (by omega)
    grind
  have hback : 0 < (back p).1 := by change 0 < 4*p.1-15*p.2; omega
  have hbz : 0 ≤ (back p).2 := by change 0 ≤ 4*p.2-p.1; omega
  have hn' := (norm_back p).trans hn
  have hge : 14 ≤ (back p).1 := by
    by_cases hh : 14 ≤ (back p).1
    · exact hh
    · have hlt := Int.mul_self_lt_mul_self (Int.le_of_lt hback) (show (back p).1 < 14 by omega)
      have hnn := self_nonneg (back p).2
      unfold norm at hn'
      omega
  exact ⟨⟨hge,hbz⟩, by change 4*p.2-p.1 < p.2; omega⟩

abbrev Seed (p : Pair) : Prop := p = (14,0) ∨ p = (16,2) ∨ p = (34,8)

theorem seed_facts {p : Pair} (hs : Seed p) :
    Cone p ∧ norm p = 196 ∧ 4*p.2 < p.1 := by
  rcases hs with h|h|h <;> subst p <;> decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 3000000 in
private theorem rectangle_seeds :
    ∀ x : Fin 56, ∀ z : Fin 14,
      14 ≤ x.val → norm ((x.val : Int),(z.val : Int)) = 196 →
      Seed ((x.val : Int),(z.val : Int)) := by decide

theorem terminal_seed {p : Pair} (hc : Cone p) (hn : norm p = 196) (ht : 4*p.2 < p.1) :
    Seed p := by
  obtain ⟨hx,hz⟩ := hc
  have hn' : p.1*p.1 - 15*(p.2*p.2) = 196 := hn
  have hp : 0 < (p.1-4*p.2)*(p.1+4*p.2) :=
    Int.mul_pos (by omega) (by omega)
  have hzs : p.2*p.2 < 196 := by grind
  have hzBound : p.2 < 14 := lt_of_squares_nonneg (by decide : 0 ≤ (14:Int)) (by omega)
  have hz13 : p.2*p.2 ≤ 13*13 :=
    Int.mul_self_le_mul_self hz (by omega : p.2 ≤ 13)
  have hxBound : p.1 < 56 := lt_of_squares_nonneg (by decide : 0 ≤ (56:Int)) (by omega)
  let x : Fin 56 := ⟨p.1.toNat, by omega⟩
  let z : Fin 14 := ⟨p.2.toNat, by omega⟩
  have he : ((x.val : Int),(z.val : Int)) = p :=
    Prod.ext (Int.toNat_of_nonneg (by omega)) (Int.toNat_of_nonneg hz)
  have h14 : 14 ≤ x.val := by
    change 14 ≤ p.1.toNat
    omega
  rw [← he] at hn ⊢
  exact rectangle_seeds x z h14 hn

/-- Primitive recursion on the number of forward steps. -/
def walk (f : α → α) : Nat → α → α
  | 0, p => p
  | n+1, p => walk f n (f p)

theorem walk_succ (f : α → α) (n : Nat) (p : α) :
    walk f (n+1) p = f (walk f n p) := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih => exact ih (f p)

theorem walk_add (f : α → α) (m n : Nat) (p : α) :
    walk f (m+n) p = walk f n (walk f m p) := by
  induction m generalizing p with
  | zero => simp [walk]
  | succ m ih => simpa only [Nat.succ_add, walk] using ih (f p)

theorem orbit_cone_norm {p : Pair} (hs : Seed p) (n : Nat) :
    Cone (walk step n p) ∧ norm (walk step n p) = 196 := by
  induction n with
  | zero => exact ⟨(seed_facts hs).1,(seed_facts hs).2.1⟩
  | succ n ih =>
    rw [walk_succ, norm_step]
    exact ⟨cone_step ih.1, ih.2⟩

theorem pell_complete (p : Pair) (hc : Cone p) (hn : norm p = 196) :
    ∃ seed : Pair, Seed seed ∧ ∃ n : Nat, walk step n seed = p := by
  suffices all : ∀ v (q : Pair), q.2.toNat = v → Cone q → norm q = 196 →
      ∃ seed : Pair, Seed seed ∧ ∃ n : Nat, walk step n seed = q by
    exact all p.2.toNat p rfl hc hn
  intro v
  induction v using Nat.strongRecOn with
  | ind v ih =>
    intro q hv hq hnorm
    by_cases ht : 4*q.2 < q.1
    · exact ⟨q, terminal_seed hq hnorm ht, 0, rfl⟩
    · obtain ⟨hb, hlt⟩ := back_descent hq hnorm (by omega)
      have hn' : norm (back q) = 196 := (norm_back q).trans hnorm
      have hltN : (back q).2.toNat < v := by
        have := hq.2
        have := hb.2
        omega
      obtain ⟨seed, hs, n, he⟩ := ih _ hltN (back q) rfl hb hn'
      exact ⟨seed,hs,n+1,by rw [walk_succ,he,step_back]⟩

private theorem step_nonterminal {q : Pair} (h : 0 ≤ q.2) :
    (step q).1 ≤ 4*(step q).2 := by
  change 4*q.1+15*q.2 ≤ 4*(q.1+4*q.2)
  omega

/-- Uniqueness of the canonical oriented seed and step count. -/
theorem orbit_unique {p q : Pair} (hp : Seed p) (hq : Seed q) {n m : Nat}
    (h : walk step n p = walk step m q) : p = q ∧ n = m := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => exact ⟨h,rfl⟩
    | succ m =>
      rw [walk_succ] at h
      have hlt := (seed_facts hp).2.2
      have hle := step_nonterminal (orbit_cone_norm hq m).1.2
      change p = step (walk step m q) at h
      rw [← h] at hle
      omega
  | succ n ih =>
    cases m with
    | zero =>
      rw [walk_succ] at h
      have hlt := (seed_facts hq).2.2
      have hle := step_nonterminal (orbit_cone_norm hp n).1.2
      change step (walk step n p) = q at h
      rw [h] at hle
      omega
    | succ m =>
      rw [walk_succ,walk_succ] at h
      have he := congrArg back h
      simp only [back_step] at he
      obtain ⟨hep,hen⟩ := ih he
      exact ⟨hep, congrArg Nat.succ hen⟩

/-- Every signed square root comes from one of the three oriented Pell orbits. -/
theorem square_iff_orbit {s r : Int} (hs : 32 ≤ s) :
    SquareTest s r ↔ ∃ seed : Pair, Seed seed ∧ ∃ n : Nat,
      let p := walk step n seed
      s = p.1+18 ∧ (r = 15*p.2 ∨ r = -(15*p.2)) := by
  constructor
  · intro h
    obtain ⟨hd, hn⟩ := (square_iff_norm s r).mp h
    let z : Int := r/15
    let oriented : Int := if 0 ≤ z then z else -z
    have hz : 0 ≤ oriented := by
      unfold oriented
      split <;> omega
    have hno : norm (s-18,oriented) = 196 := by
      change norm (s-18,z) = 196 at hn
      unfold oriented
      split
      · exact hn
      · simp only [norm] at *
        grind
    obtain ⟨seed,hseed,n,he⟩ := pell_complete (s-18,oriented) ⟨by omega,hz⟩ hno
    refine ⟨seed,hseed,n,?_⟩
    dsimp only
    rw [he]
    have hr : 15*z = r := Int.mul_ediv_cancel_of_emod_eq_zero hd
    constructor
    · omega
    · change r = 15*oriented ∨ r = -(15*oriented)
      unfold oriented
      split <;> omega
  · rintro ⟨seed,hseed,n,hp⟩
    dsimp only at hp
    have hn := (orbit_cone_norm hseed n).2
    rw [hp.1]
    rcases hp.2 with hr|hr <;> rw [hr] <;>
      simp only [SquareTest,norm] at * <;> grind

#print axioms square_iff_norm
#print axioms square_reflection
#print axioms no_middle_square
#print axioms zero_root_iff
#print axioms back_descent
#print axioms terminal_seed
#print axioms pell_complete
#print axioms orbit_unique
#print axioms square_iff_orbit

end PellReduction3558
