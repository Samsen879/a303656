import PellPhases3558

namespace LowSlices3560

open PellReduction3558 (Pair SquareTest Seed square_iff_orbit step walk walk_succ)
open PellPhases3558 (red period_walk powStep)

def seed (i : Fin 3) : Pair :=
  match i.val with
  | 0 => (14,0)
  | 1 => (16,2)
  | _ => (34,8)

private theorem seed_index {p : Pair} (hp : Seed p) : ∃ i : Fin 3, p = seed i := by
  rcases hp with h|h|h
  · exact ⟨0,h⟩
  · exact ⟨1,h⟩
  · exact ⟨2,h⟩

private theorem modAdd {m a b c d : Int} (ha : a%m = c%m) (hb : b%m = d%m) :
    (a+b)%m = (c+d)%m := by
  rw [Int.add_emod a b m, ha, hb, ← Int.add_emod]

private theorem modMul {m a b c d : Int} (ha : a%m = c%m) (hb : b%m = d%m) :
    (a*b)%m = (c*d)%m := by
  rw [Int.mul_emod a b m, ha, hb, ← Int.mul_emod]

def modStep (m : Int) (p : Pair) : Pair := red m (step p)

private theorem step_red (m : Int) (p : Pair) :
    modStep m (red m p) = red m (step p) := by
  apply Prod.ext
  · exact modAdd (modMul rfl (Int.emod_emod _ _)) (modMul rfl (Int.emod_emod _ _))
  · exact modAdd (Int.emod_emod _ _) (modMul rfl (Int.emod_emod _ _))

theorem mod_walk (m : Int) (p : Pair) (n : Nat) :
    walk (modStep m) n (red m p) = red m (walk step n p) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [walk_succ, walk_succ, ih, step_red]

abbrev Returns (m : Int) (h : Nat) : Prop :=
  ∀ i : Fin 3, walk (modStep m) h (red m (seed i)) = red m (seed i)

def shiftRead (m : Int) (i : Fin 3) (j : Nat) : Int :=
  ((walk (modStep m) j (red m (seed i))).1 + 18)%m

theorem shift_read (m : Int) {h : Nat} (ret : Returns m h) (i : Fin 3) (n : Nat) :
    ((walk step n (seed i)).1+18)%m = shiftRead m i (n%h) := by
  unfold shiftRead
  rw [← period_walk _ _ (ret i) n, mod_walk]
  exact (Int.emod_add_emod _ _ _).symm

structure Prog where
  base : Int
  start : Nat
  stride : Nat

def Prog.exponent (p : Prog) (k : Nat) : Nat := p.start + p.stride*k
def Prog.value (p : Prog) (k : Nat) : Int := p.base^(p.exponent k)

private theorem product_walk (m ratio x : Int) (n : Nat) :
    walk (powStep m ratio) n (x%m) = (x*ratio^n)%m := by
  induction n with
  | zero => simp [PellReduction3558.walk]
  | succ n ih =>
    rw [walk_succ, ih, Int.pow_succ]
    change ((x*ratio^n)%m*ratio)%m = (x*(ratio^n*ratio))%m
    rw [← Int.mul_assoc]
    exact modMul (Int.emod_emod _ _) rfl

theorem prog_read (m : Int) (p : Prog) (k : Nat) :
    walk (powStep m (p.base^p.stride)) k (p.value 0%m) = p.value k%m := by
  simp only [Prog.value, Prog.exponent, Nat.mul_zero, Nat.add_zero, Int.pow_add, Int.pow_mul]
  exact product_walk _ _ _ _

/-- A checked return at the actual progression start also covers nonunit tails. -/
theorem prog_period (m : Int) (p : Prog) {d : Nat}
    (h : p.value d%m = p.value 0%m) (k : Nat) :
    p.value k%m = p.value (k%d)%m := by
  have hret : walk (powStep m (p.base^p.stride)) d (p.value 0%m) = p.value 0%m := by
    rw [prog_read, h]
  simpa only [prog_read] using period_walk _ _ hret k

/-- Full ordered seed returns and two power-tail returns, with a disjoint
    finite table. Valid for infinite progressions and without coprime moduli. -/
abbrev Certificate (m : Int) (h d e : Nat) (p q : Prog) : Prop :=
  0 < h ∧ 0 < d ∧ 0 < e ∧ Returns m h ∧
    p.value d%m = p.value 0%m ∧ q.value e%m = q.value 0%m ∧
    ∀ (i : Fin 3) (j : Fin h) (u : Fin d) (v : Fin e),
      (p.value u.val%m + q.value v.val%m)%m ≠ shiftRead m i j.val

/-- The checked table excludes every original square on both tails. -/
theorem exclude {m : Int} {h d e : Nat} {p q : Prog}
    (cert : Certificate m h d e p q) {a b : Nat} {r : Int}
    (hp : p.base = 3) (hq : q.base = 5)
    (hs : 32 < (3:Int)^a + (5:Int)^b)
    (ha : ∃ u : Nat, a = p.exponent u) (hb : ∃ v : Nat, b = q.exponent v) :
    ¬ SquareTest ((3:Int)^a + (5:Int)^b) r := by
  intro ht
  obtain ⟨u,hu⟩ := ha
  obtain ⟨v,hv⟩ := hb
  obtain ⟨k,hk,n,he,_⟩ := (square_iff_orbit (Int.le_of_lt hs)).mp ht
  obtain ⟨i,rfl⟩ := seed_index hk
  obtain ⟨hh,hd,hePos,hr,hpRet,hqRet,disjoint⟩ := cert
  have hproof := disjoint i ⟨n%h,Nat.mod_lt _ hh⟩ ⟨u%d,Nat.mod_lt _ hd⟩ ⟨v%e,Nat.mod_lt _ hePos⟩
  apply hproof
  change (p.value (u%d)%m + q.value (v%e)%m)%m = shiftRead m i (n%h)
  rw [← prog_period m p hpRet, ← prog_period m q hqRet, ← Int.add_emod]
  have heq : p.value u + q.value v = (walk step n (seed i)).1+18 := by
    simpa only [Prog.value, ← hu, ← hv, hp, hq] using he
  rw [heq, shift_read m hr i n]

set_option maxRecDepth 8192 in
theorem cert_a0 : Certificate 120 60 1 2 ⟨3,0,0⟩ ⟨5,1,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_b0 : Certificate 120 60 4 1 ⟨3,1,1⟩ ⟨5,0,0⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_b1 : Certificate 162 27 1 1 ⟨3,4,1⟩ ⟨5,1,0⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a1 : Certificate 120 60 1 2 ⟨3,1,0⟩ ⟨5,1,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a4 : Certificate 120 60 1 2 ⟨3,4,0⟩ ⟨5,1,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a5 : Certificate 120 60 1 2 ⟨3,5,0⟩ ⟨5,1,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a6_high_b : Certificate 125 250 1 1 ⟨3,6,0⟩ ⟨5,3,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a7 : Certificate 504 12 1 6 ⟨3,7,0⟩ ⟨5,1,1⟩ := by decide

set_option maxRecDepth 8192 in
theorem cert_a3_odd_b : Certificate 1650 150 1 5 ⟨3,3,0⟩ ⟨5,3,2⟩ := by decide

theorem a0_excluded {a b : Nat} {r : Int}
    (ha : a = 0) (hs : 32 < (3:Int)^a+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^a+(5:Int)^b) r := by
  have hb : 1 ≤ b := by
    by_cases h : b = 0
    · subst a
      subst b
      omega
    · omega
  exact exclude cert_a0 rfl rfl hs ⟨0,ha⟩ ⟨b-1,by unfold Prog.exponent; simp; omega⟩

theorem b0_excluded {a b : Nat} {r : Int}
    (hb : b = 0) (hs : 32 < (3:Int)^a+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^a+(5:Int)^b) r := by
  have ha : 1 ≤ a := by
    by_cases h : a = 0
    · subst a
      subst b
      omega
    · omega
  exact exclude cert_b0 rfl rfl hs ⟨a-1,by unfold Prog.exponent; simp; omega⟩ ⟨0,hb⟩

theorem b1_excluded {a b : Nat} {r : Int}
    (hb : b = 1) (hs : 32 < (3:Int)^a+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^a+(5:Int)^b) r := by
  have ha : 4 ≤ a := by
    by_cases hh : 4 ≤ a
    · exact hh
    · have hs' : a=0 ∨ a=1 ∨ a=2 ∨ a=3 := by omega
      rcases hs' with h|h|h|h <;> rw [h,hb] at hs <;> omega
  exact exclude cert_b1 rfl rfl hs ⟨a-4,by unfold Prog.exponent; simp; omega⟩ ⟨0,hb⟩

theorem b_le1_excluded (a b : Nat) (r : Int) (hb : b ≤ 1)
    (hs : 32 < (3:Int)^a+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^a+(5:Int)^b) r := by
  have : b = 0 ∨ b = 1 := by omega
  exact this.elim (fun h => b0_excluded h hs) (fun h => b1_excluded h hs)

private theorem square_root_value {s r k : Int} (h : 15*(s-4)*(s-32)=k*k) :
    SquareTest s r ↔ r=k ∨ r= -k := by
  unfold SquareTest
  rw [h]
  constructor
  · intro h'
    have hz : (r-k)*(r+k)=0 := by grind
    exact (Int.mul_eq_zero.mp hz).elim (fun h => Or.inl (by omega)) (fun h => Or.inr (by omega))
  · rintro (hr|hr) <;> rw [hr] <;> grind

private theorem pow_ge81 {a : Nat} (ha : 4 ≤ a) : 81 ≤ (3:Int)^a := by
  have h : (3:Int)^a = 81 * (3:Int)^(a-4) := by
    calc
      _ = (3:Int)^(4+(a-4)) := congrArg (fun n : Nat => (3:Int)^n) (by omega)
      _ = _ := by rw [Int.pow_add]; rfl
  have p : 0 < (3:Int)^(a-4) := Int.pow_pos (by decide)
  omega

/-- The b=0 boundary classification, even when the original s>32 cut is removed. -/
theorem b0_all_shifts (a : Nat) (r : Int) :
    SquareTest ((3:Int)^a+1) r ↔
      (a=0 ∧ (r=30 ∨ r= -30)) ∨ (a=1 ∧ r=0) := by
  by_cases ha : 4 ≤ a
  · have h := pow_ge81 ha
    have h' : 32 < (3:Int)^a+(5:Int)^0 := by simp; omega
    have no := b0_excluded (b:=0) (r:=r) rfl h'
    change ¬ SquareTest ((3:Int)^a+1) r at no
    simp [no] <;> omega
  · have h : a=0 ∨ a=1 ∨ a=2 ∨ a=3 := by omega
    rcases h with h|h|h|h <;> subst a
    · have h2 : SquareTest 2 r ↔ r=30 ∨ r= -30 := square_root_value (by decide)
      change SquareTest 2 r ↔ _
      simpa using h2
    · have h4 : SquareTest 4 r ↔ r=0 := by
        simpa using (square_root_value (s:=4) (r:=r) (k:=0) (by decide))
      change SquareTest 4 r ↔ _
      simpa using h4
    · have h10 : ¬ SquareTest 10 r :=
        PellReduction3558.no_middle_square (by decide) (by decide)
      change SquareTest 10 r ↔ _
      simp [h10]
    · have h28 : ¬ SquareTest 28 r :=
        PellReduction3558.no_middle_square (by decide) (by decide)
      change SquareTest 28 r ↔ _
      simp [h28]

/-- The b=1 boundary classification, with the exact s=32 zero root included. -/
theorem b1_all_shifts (a : Nat) (r : Int) :
    SquareTest ((3:Int)^a+5) r ↔ a=3 ∧ r=0 := by
  by_cases ha : 4 ≤ a
  · have hp := pow_ge81 ha
    have h' : 32 < (3:Int)^a+(5:Int)^1 := by simp; omega
    have no := b1_excluded (b:=1) (r:=r) rfl h'
    change ¬ SquareTest ((3:Int)^a+5) r at no
    simp [no] <;> omega
  · have h : a=0 ∨ a=1 ∨ a=2 ∨ a=3 := by omega
    rcases h with h|h|h|h <;> subst a
    · have h6 : ¬ SquareTest 6 r :=
        PellReduction3558.no_middle_square (by decide) (by decide)
      change SquareTest 6 r ↔ _
      simp [h6]
    · have h8 : ¬ SquareTest 8 r :=
        PellReduction3558.no_middle_square (by decide) (by decide)
      change SquareTest 8 r ↔ _
      simp [h8]
    · have h14 : ¬ SquareTest 14 r :=
        PellReduction3558.no_middle_square (by decide) (by decide)
      change SquareTest 14 r ↔ _
      simp [h14]
    · have h32 : SquareTest 32 r ↔ r=0 := by
        simpa using (square_root_value (s:=32) (r:=r) (k:=0) (by decide))
      change SquareTest 32 r ↔ _
      simpa using h32

theorem small_a_excluded {a b : Nat} {r : Int}
    (ha : a=0 ∨ a=1 ∨ a=4 ∨ a=5 ∨ a=7)
    (hs : 32 < (3:Int)^a+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^a+(5:Int)^b) r := by
  by_cases hb : b ≤ 1
  · exact b_le1_excluded a b r hb hs
  · rcases ha with ha0|ha1|ha4|ha5|ha7
    · exact a0_excluded ha0 hs
    · exact exclude cert_a1 rfl rfl hs ⟨0,ha1⟩ ⟨b-1,by unfold Prog.exponent; simp; omega⟩
    · exact exclude cert_a4 rfl rfl hs ⟨0,ha4⟩ ⟨b-1,by unfold Prog.exponent; simp; omega⟩
    · exact exclude cert_a5 rfl rfl hs ⟨0,ha5⟩ ⟨b-1,by unfold Prog.exponent; simp; omega⟩
    · exact exclude cert_a7 rfl rfl hs ⟨0,ha7⟩ ⟨b-1,by unfold Prog.exponent; simp; omega⟩

theorem a6_iff {b : Nat} (r : Int) (hs : 32 < (3:Int)^6+(5:Int)^b) :
    SquareTest ((3:Int)^6+(5:Int)^b) r ↔ b=2 ∧ (r=2850 ∨ r= -2850) := by
  constructor
  · intro ht
    have hb : b = 2 := by
      by_cases h1 : b ≤ 1
      · exact False.elim (b_le1_excluded 6 b r h1 hs ht)
      · by_cases h2 : b = 2
        · exact h2
        · have reject := exclude cert_a6_high_b rfl rfl hs (r := r) ⟨0,rfl⟩
            ⟨b-3,by unfold Prog.exponent; simp; omega⟩
          exact False.elim (reject ht)
    subst b
    have hr : (r-2850)*(r+2850) = 0 := by
      change r*r = 2850*2850 at ht
      grind
    exact ⟨rfl,(Int.mul_eq_zero.mp hr).elim (fun h => Or.inl (by omega)) (fun h => Or.inr (by omega))⟩
  · rintro ⟨hb,hr|hr⟩ <;> subst b <;> subst r <;> unfold SquareTest <;> decide

theorem a3_odd_b_excluded {b : Nat} {r : Int} (hb : b%2 = 1)
    (hs : 32 < (3:Int)^3+(5:Int)^b) :
    ¬ SquareTest ((3:Int)^3+(5:Int)^b) r := by
  by_cases h : b ≤ 1
  · exact b_le1_excluded 3 b r h hs
  · exact exclude cert_a3_odd_b rfl rfl hs ⟨0,rfl⟩
      ⟨(b-3)/2,by change b = 3+2*((b-3)/2); omega⟩

/-- The x-coordinate alone returns at step 3 modulo 162. The actual
    b=1 certificate requires the full 27-step return. -/
theorem false_return162 :
    walk (modStep 162) 3 (red 162 (seed 0)) = (14,72) ∧
    ¬ Returns 162 3 ∧ Returns 162 27 := by decide

theorem root_controls :
    SquareTest 34 30 ∧ SquareTest 52 (-120) ∧ SquareTest 754 2850 ∧
    SquareTest 32 0 ∧ ¬ SquareTest 34 31 := by
  unfold SquareTest
  decide

#print axioms prog_period
#print axioms exclude
#print axioms b_le1_excluded
#print axioms b0_all_shifts
#print axioms b1_all_shifts
#print axioms small_a_excluded
#print axioms a6_iff
#print axioms a3_odd_b_excluded
#print axioms false_return162
#print axioms root_controls

end LowSlices3560
