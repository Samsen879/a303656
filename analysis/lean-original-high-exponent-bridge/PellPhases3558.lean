import PellReduction3558

namespace PellPhases3558

open PellReduction3558

def doubleStep (p : Pair) : Pair := step (step p)
def chartStep (p : Pair) : Pair := (p.2,62*p.2-p.1-1080)
def chartStart (p : Pair) : Pair := (p.1+18,(doubleStep p).1+18)

theorem chart_start_step (p : Pair) :
    chartStep (chartStart p) = chartStart (doubleStep p) := by
  apply Prod.ext
  · rfl
  · simp only [chartStep,chartStart,doubleStep,step]
    omega

theorem chart_walk (p : Pair) (j : Nat) :
    walk chartStep j (chartStart p) = chartStart (walk doubleStep j p) := by
  induction j generalizing p with
  | zero => rfl
  | succ j ih => simpa only [walk, chart_start_step] using ih (doubleStep p)

theorem double_walk (p : Pair) (j : Nat) :
    walk step (2*j) p = walk doubleStep j p := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Nat.mul_succ, walk_add, ih, walk_succ doubleStep]
    rfl

/-- Six ordered phase starts, in seed order and with even index before odd. -/
def phase (i : Fin 6) : Pair :=
  match i.val with
  | 0 => (32,452)
  | 1 => (74,3434)
  | 2 => (34,754)
  | 3 => (112,5812)
  | 4 => (52,2032)
  | _ => (274,15874)

theorem exact_phase {p : Pair} (hs : Seed p) (n : Nat) :
    ∃ i : Fin 6, (walk step n p).1+18 = (walk chartStep (n/2) (phase i)).1 := by
  have half : n = n%2 + 2*(n/2) := (Nat.mod_add_div n 2).symm
  have hd : walk step n p = walk doubleStep (n/2) (walk step (n%2) p) := by
    calc
      _ = walk step (n%2+2*(n/2)) p := congrArg (fun m => walk step m p) half
      _ = _ := by rw [walk_add,double_walk]
  rw [hd]
  have convert := chart_walk (walk step (n%2) p) (n/2)
  change ∃ i : Fin 6, (chartStart (walk doubleStep (n/2) (walk step (n%2) p))).1 = _
  rw [← convert]
  have hp : n%2 = 0 ∨ n%2 = 1 := by omega
  rcases hs with h|h|h <;> subst p <;> rcases hp with h0|h1
  · exact ⟨0,by rw [h0]; rfl⟩
  · exact ⟨1,by rw [h1]; rfl⟩
  · exact ⟨2,by rw [h0]; rfl⟩
  · exact ⟨3,by rw [h1]; rfl⟩
  · exact ⟨4,by rw [h0]; rfl⟩
  · exact ⟨5,by rw [h1]; rfl⟩

theorem square_to_phase {s r : Int} (hs : 32 ≤ s) (ht : SquareTest s r) :
    ∃ i : Fin 6, ∃ j : Nat, s = (walk chartStep j (phase i)).1 := by
  obtain ⟨p,hp,n,he,_⟩ := (square_iff_orbit hs).mp ht
  obtain ⟨i,hi⟩ := exact_phase hp n
  exact ⟨i,n/2,he.trans hi⟩

/-- Exact finite-state return implies reduction of the time index. -/
theorem period_walk (f : α → α) (x : α) {q : Nat}
    (ret : walk f q x = x) (n : Nat) :
    walk f n x = walk f (n%q) x := by
  have h (t : Nat) : walk f (q*t) x = x := by
    induction t with
    | zero => rfl
    | succ t ih => rw [Nat.mul_succ, walk_add, ih, ret]
  calc
    _ = walk f (n%q+q*(n/q)) x := congrArg (fun t => walk f t x) (Nat.mod_add_div n q).symm
    _ = _ := by rw [Nat.add_comm, walk_add, h]

def red (m : Int) (p : Pair) : Pair := (p.1%m,p.2%m)
def modChartStep (m : Int) (p : Pair) : Pair := red m (chartStep p)

private theorem sub_mod_congr {m a b u v : Int}
    (ha : a%m = u%m) (hb : b%m = v%m) : (a-b)%m = (u-v)%m := by
  rw [Int.sub_emod a b m, ha,hb, ← Int.sub_emod]

private theorem mul_mod_congr {m a b u v : Int}
    (ha : a%m = u%m) (hb : b%m = v%m) : (a*b)%m = (u*v)%m := by
  rw [Int.mul_emod a b m, ha,hb, ← Int.mul_emod]

private theorem modChart_red (m : Int) (p : Pair) :
    modChartStep m (red m p) = red m (chartStep p) := by
  apply Prod.ext
  · exact Int.emod_emod _ _
  · exact sub_mod_congr
      (sub_mod_congr (mul_mod_congr rfl (Int.emod_emod _ _)) (Int.emod_emod _ _)) rfl

theorem modular_chart (m : Int) (p : Pair) (j : Nat) :
    walk (modChartStep m) j (red m p) = red m (walk chartStep j p) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [walk_succ,walk_succ,ih]
    exact modChart_red m _

def powStep (m base x : Int) : Int := (x*base)%m

theorem pow_read (m base : Int) (offset n : Nat) :
    walk (powStep m base) n (base^offset%m) = base^(offset+n)%m := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [walk_succ, ih, Nat.add_succ, Int.pow_succ]
    exact mul_mod_congr (Int.emod_emod _ _) rfl

/-- Once the tail start returns, its power at any offset is read at the
    canonical residue of that offset. The base can be a nonunit. -/
theorem power_tail_period (m base : Int) (offset p : Nat)
    (h : base^(offset+p)%m = base^offset%m) (n : Nat) :
    base^(offset+n)%m = base^(offset+n%p)%m := by
  have hret : walk (powStep m base) p (base^offset%m) = base^offset%m := by
    rw [pow_read, h]
  simpa only [pow_read] using period_walk _ _ hret n

def period360 (i : Fin 6) : Nat :=
  if i.val = 1 ∨ i.val = 2 ∨ i.val = 5 then 3 else 6

theorem periods360 : ∀ i : Fin 6,
    walk (modChartStep 360) (period360 i) (red 360 (phase i)) = red 360 (phase i) := by decide

/-- The coarse masks forced before the separate mod-60 exponent restrictions. -/
abbrev Coarse (i : Fin 6) (a b : Nat) : Prop :=
  (i.val = 0 ∧ a%4 = 3 ∧ b%2 = 1) ∨
  ((i.val = 2 ∨ i.val = 5) ∧ a%4 = 2 ∧ b%2 = 0) ∨
  ((i.val = 3 ∨ i.val = 4) ∧ a%4 = 3 ∧ b%2 = 0)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 6000000 in
private theorem finite_gate360 :
    ∀ (i : Fin 6) (u : Fin 4) (v : Fin 6) (j : Fin 6),
      j.val < period360 i →
      (((3:Int)^(8+u.val))%360 + ((5:Int)^(3+v.val))%360)%360 =
        (walk (modChartStep 360) j.val (red 360 (phase i))).1 →
      Coarse i (8+u.val) (3+v.val) := by decide

/-- Modulo 360 recovers the parity/phase gates of the high-exponent chart. -/
theorem coarse_gate {i : Fin 6} {a b j : Nat} (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h : (3:Int)^a + (5:Int)^b = (walk chartStep j (phase i)).1) : Coarse i a b := by
  have hperiod : 0 < period360 i ∧ period360 i ≤ 6 := by
    unfold period360
    split <;> decide
  let u : Fin 4 := ⟨(a-8)%4,Nat.mod_lt _ (by decide)⟩
  let v : Fin 6 := ⟨(b-3)%6,Nat.mod_lt _ (by decide)⟩
  let t : Fin 6 := ⟨j%(period360 i),Nat.lt_of_lt_of_le (Nat.mod_lt _ hperiod.1) hperiod.2⟩
  have hta : 8+(a-8) = a := by omega
  have htb : 3+(b-3) = b := by omega
  have h3 : (3:Int)^a%360 = (3:Int)^(8+u.val)%360 := by
    rw [← hta]
    exact power_tail_period 360 3 8 4 (by decide) (a-8)
  have h5 : (5:Int)^b%360 = (5:Int)^(3+v.val)%360 := by
    rw [← htb]
    exact power_tail_period 360 5 3 6 (by decide) (b-3)
  have hshift : (walk (modChartStep 360) t.val (red 360 (phase i))).1 =
      (walk chartStep j (phase i)).1 % 360 := by
    change (walk (modChartStep 360) (j%period360 i) (red 360 (phase i))).1 = _
    rw [← period_walk _ _ (periods360 i) j, modular_chart]
    rfl
  have hgate := finite_gate360 i u v t (Nat.mod_lt _ hperiod.1)
  have hh : Coarse i (8+u.val) (3+v.val) := by
    apply hgate
    rw [← h3, ← h5, ← Int.add_emod, h, hshift]
  have hma : (8+u.val)%4 = a%4 := by change (8+(a-8)%4)%4 = _; omega
  have hmb : (3+v.val)%2 = b%2 := by change (3+(b-3)%6)%2 = _; omega
  unfold Coarse at hh ⊢
  rwa [hma,hmb] at hh

theorem original_high_to_coarse_phase (a b : Nat) (r : Int) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (hs : 32 ≤ (3:Int)^a + (5:Int)^b)
    (ht : SquareTest ((3:Int)^a + (5:Int)^b) r) :
    ∃ i : Fin 6, ∃ j : Nat,
      (3:Int)^a + (5:Int)^b = (walk chartStep j (phase i)).1 ∧ Coarse i a b := by
  obtain ⟨i,j,h⟩ := square_to_phase hs ht
  exact ⟨i,j,h,coarse_gate ha hb h⟩

/-- The actual skipped 74 phase fails the high-exponent label gate. -/
theorem phase74_rejected {a b j : Nat} (ha : 8 ≤ a) (hb : 3 ≤ b) :
    (3:Int)^a + (5:Int)^b ≠ (walk chartStep j (phase 1)).1 := by
  intro h
  have hh := coarse_gate ha hb h
  have hn : ¬ Coarse (1 : Fin 6) a b := by simp
  exact hn hh

theorem boundary_and_signed_controls :
    SquareTest 32 0 ∧ SquareTest 34 30 ∧ SquareTest 34 (-30) ∧
    SquareTest 52 120 ∧ SquareTest 754 2850 ∧ ¬ SquareTest 34 (-31) ∧
    back (56,14) = (14,0) ∧ ¬ (4*(14:Int) < 56) := by
  unfold SquareTest
  decide

#print axioms exact_phase
#print axioms square_to_phase
#print axioms period_walk
#print axioms power_tail_period
#print axioms periods360
#print axioms coarse_gate
#print axioms original_high_to_coarse_phase
#print axioms phase74_rejected
#print axioms boundary_and_signed_controls

end PellPhases3558
