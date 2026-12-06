import FullStateReturn3557
import SplitLabels3563

namespace NestedSplit3557

open SplitReflection3557 FreshnessLock3557 FullStateReturn3557 InertPrime3557

/-- Both columns of the original Pell matrix must return. -/
def MatrixReturn (m : Int) (j : Nat) : Prop :=
  walk (modStep m) j (red m (1,0))=red m (1,0) ∧
  walk (modStep m) j (red m (0,1))=red m (0,1)

theorem matrix_return_add {m : Int} {i j : Nat}
    (hi : MatrixReturn m i) (hj : MatrixReturn m j) : MatrixReturn m (i+j) := by
  rcases hi with ⟨hi₁,hi₂⟩
  rcases hj with ⟨hj₁,hj₂⟩
  exact ⟨by rw [walk_add,hi₁,hj₁],by rw [walk_add,hi₂,hj₂]⟩

theorem matrix_return_progression {m : Int} {e k : Nat}
    (he : MatrixReturn m e) (hk : MatrixReturn m k) (r : Nat) :
    MatrixReturn m (e+k*r) := by
  induction r with
  | zero => simpa using he
  | succ r ih => rw [Nat.mul_succ,← Nat.add_assoc]; exact matrix_return_add ih hk

theorem matrix_return_mul {m : Int} {k : Nat} (hk : MatrixReturn m k) (r : Nat) :
    MatrixReturn m (k*r) := by
  have h := matrix_return_progression (e:=0) (by exact ⟨rfl,rfl⟩) hk r
  simpa using h

structure InertMark where
  prime : Nat
  depth : Nat
  ordinaryPrime : IsPrime prime
  inert : prime%4=3
  odd : depth%2=1

def InertMark.Holds (w : InertMark) (s : Int) (j : Nat) : Prop :=
  0<height (orbit j)-s ∧ Depth (w.prime:Int) w.depth (height (orbit j)-s)

private theorem min_height (j : Nat) : 74+(j:Int)≤height (orbit j) := by
  induction j with
  | zero => decide
  | succ j ih =>
    have hs := height_succ j
    omega

/-- Arbitrarily high starting points are found inside any positive-stride
    progression. The numeric choice is uniform for the three split shifts. -/
theorem tail_above {e k : Nat} (hk : 0<k) :
    754<height (orbit (e+k*681)) := by
  have hi := Nat.mul_le_mul_right 681 hk
  have hh := min_height (e+k*681)
  omega

theorem flatten (e k i h r : Nat) :
    (e+k*i)+(k*h)*r = e+k*(i+h*r) := by
  rw [Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]

/-- An arbitrary pointwise invariant is retained by one refinement. This
    includes earlier prime depths on this very progression. -/
theorem add_lock {s R : Int} {e k : Nat} (forbidden : List Nat) (P : Nat → Prop)
    (hs : 32<s) (hR : R*R=15*(s-4)*(s-32))
    (hheight : s<height (orbit e)) (hk : 0<k)
    (hP : ∀ r, P (e+k*r)) :
    ∃ (i h : Nat) (w : InertMark), 0<h ∧ w.prime∉forbidden ∧
      ∀ r, P (e+k*(i+h*r)) ∧ w.Holds s (e+k*(i+h*r)) := by
  obtain ⟨i,p,n,h,hp,hp4,hn,hout,hh,hdepth⟩ :=
    fresh_from_original_square forbidden hs hR hheight hk
  exact ⟨i,h,⟨p,n,hp,hp4,hn⟩,hh,hout,fun r => ⟨hP _,hdepth r⟩⟩

/-- Common witnesses for the three original labels. A supplied invariant
    is preserved, and all three primes can be kept outside a common list. -/
theorem three_locks {e k : Nat} (hk : 0<k) (forbidden : List Nat)
    (P : Nat → Prop) (hP : ∀ r, P (e+k*r)) :
    ∃ (i h : Nat) (a b c : InertMark), 0<h ∧
      a.prime∉forbidden ∧ b.prime∉(a.prime::forbidden) ∧
      c.prime∉(b.prime::a.prime::forbidden) ∧
      ∀ r, P (e+k*(i+h*r)) ∧ a.Holds 34 (e+k*(i+h*r)) ∧
        b.Holds 52 (e+k*(i+h*r)) ∧ c.Holds 754 (e+k*(i+h*r)) := by
  let E := e+k*681
  have hE : 754<height (orbit E) := tail_above hk
  have hPE (r : Nat) : P (E+k*r) := by
    change P ((e+k*681)+k*r)
    simpa [Nat.mul_add,Nat.add_assoc] using hP (681+r)
  obtain ⟨i₁,h₁,a,hh₁,ha,hA⟩ :=
    add_lock (s:=34) (R:=30) forbidden P (by decide) (by decide) (by omega) hk hPE
  let E₁ := E+k*i₁
  let K₁ := k*h₁
  have h₁pos : 0<K₁ := Nat.mul_pos hk hh₁
  have hE₁ : 754<height (orbit E₁) :=
    Int.lt_of_lt_of_le hE (height_mono (Nat.le_add_right _ _))
  have hPA (r : Nat) : P (E₁+K₁*r) ∧ a.Holds 34 (E₁+K₁*r) := by
    change P ((E+k*i₁)+(k*h₁)*r) ∧ a.Holds 34 ((E+k*i₁)+(k*h₁)*r)
    rw [flatten]
    exact hA r
  obtain ⟨i₂,h₂,b,hh₂,hb,hB⟩ :=
    add_lock (s:=52) (R:=120) (e:=E₁) (k:=K₁) (a.prime::forbidden) (fun j => P j ∧ a.Holds 34 j)
      (by decide) (by decide) (by omega) h₁pos hPA
  let E₂ := E₁+K₁*i₂
  let K₂ := K₁*h₂
  have h₂pos : 0<K₂ := Nat.mul_pos h₁pos hh₂
  have hE₂ : 754<height (orbit E₂) :=
    Int.lt_of_lt_of_le hE₁ (height_mono (Nat.le_add_right _ _))
  have hPAB (r : Nat) : (P (E₂+K₂*r) ∧ a.Holds 34 (E₂+K₂*r)) ∧
      b.Holds 52 (E₂+K₂*r) := by
    change (P ((E₁+K₁*i₂)+(K₁*h₂)*r) ∧ a.Holds 34 ((E₁+K₁*i₂)+(K₁*h₂)*r)) ∧
      b.Holds 52 ((E₁+K₁*i₂)+(K₁*h₂)*r)
    rw [flatten]
    exact hB r
  obtain ⟨i₃,h₃,c,hh₃,hc,hC⟩ :=
    add_lock (s:=754) (R:=2850) (e:=E₂) (k:=K₂) (b.prime::a.prime::forbidden)
      (fun j => (P j ∧ a.Holds 34 j) ∧ b.Holds 52 j)
      (by decide) (by decide) hE₂ h₂pos hPAB
  let I := 681+(i₁+h₁*(i₂+h₂*i₃))
  let H := h₁*(h₂*h₃)
  have address (r : Nat) : E₂+K₂*(i₃+h₃*r)=e+k*(I+H*r) := by
    simp only [E₂,K₂,E₁,K₁,E,I,H,Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]
  refine ⟨I,H,a,b,c,Nat.mul_pos hh₁ (Nat.mul_pos hh₂ hh₃),ha,hb,hc,?_⟩
  intro r
  obtain ⟨⟨⟨hp,hma⟩,hmb⟩,hmc⟩ := hC r
  rw [address] at hp hma hmb hmc
  exact ⟨hp,hma,hmb,hmc⟩

open SplitLabels3563 (label)
open PellReduction3558 (SquareTest)

/-- The one common progression covers every exponent label in the full,
    strict split classification. Both original matrix columns stay fixed. -/
theorem all_split_labels_on_returns {m : Int} {e k : Nat}
    (hk : 0<k) (he : MatrixReturn m e) (hstep : MatrixReturn m k)
    (forbidden : List Nat) (P : Nat → Prop) (hP : ∀ r, P (e+k*r)) :
    ∃ (i h : Nat) (a b c : InertMark), 0<h ∧
      a.prime∉forbidden ∧ b.prime∉(a.prime::forbidden) ∧
      c.prime∉(b.prime::a.prime::forbidden) ∧
      MatrixReturn m (e+k*i) ∧ MatrixReturn m (k*h) ∧
      (∀ r, MatrixReturn m (e+k*(i+h*r)) ∧ P (e+k*(i+h*r)) ∧
        a.Holds 34 (e+k*(i+h*r)) ∧ b.Holds 52 (e+k*(i+h*r)) ∧
        c.Holds 754 (e+k*(i+h*r))) ∧
      ∀ A B : Nat, 32<label A B → (∃ R : Int, SquareTest (label A B) R) →
        ∃ w : InertMark, (w=a ∨ w=b ∨ w=c) ∧
          ∀ r, w.Holds (label A B) (e+k*(i+h*r)) := by
  obtain ⟨i,h,a,b,c,hh,ha,hb,hc,locks⟩ := three_locks hk forbidden P hP
  refine ⟨i,h,a,b,c,hh,ha,hb,hc,matrix_return_progression he hstep i,
    matrix_return_mul hstep h,fun r => ⟨matrix_return_progression he hstep _,locks r⟩,?_⟩
  intro A B hs hR
  rcases (SplitLabels3563.value_classification A B hs).mp hR with h | h | h
  · exact ⟨a,Or.inl rfl,fun r => h ▸ (locks r).2.1⟩
  · exact ⟨b,Or.inr (Or.inl rfl),fun r => h ▸ (locks r).2.2.1⟩
  · exact ⟨c,Or.inr (Or.inr rfl),fun r => h ▸ (locks r).2.2.2⟩

end NestedSplit3557

#print axioms NestedSplit3557.matrix_return_progression
#print axioms NestedSplit3557.tail_above
#print axioms NestedSplit3557.add_lock
#print axioms NestedSplit3557.three_locks
#print axioms NestedSplit3557.all_split_labels_on_returns
