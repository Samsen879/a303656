import PellBinary3557

namespace NativeSplit3557

open SplitReflection3557 FreshnessLock3557 InertPrime3557 NestedSplit3557 PellBinary3557

def base : Nat := 347536890
def stride : Nat := 89256597474000

set_option maxRecDepth 4096

theorem matrix_returns : MatrixReturn 30 base ∧ MatrixReturn 30 stride :=
  ⟨matrix_return_of_coeff (fuel:=30) (by decide) (by decide),
    matrix_return_of_coeff (fuel:=47) (by decide) (by decide)⟩

theorem wrong_stride : ¬ MatrixReturn 30 (stride+1) := by
  intro h
  have hread := first_column_read (m:=30) (n:=stride+1) (fuel:=47)
    (a:=4) (b:=1) (by decide) (by decide)
  rw [h.1] at hread
  exact (by decide : (red 30 (1,0)).1 ≠ 4%30) hread

private theorem exact_base_lock (s p a b w : Int)
    (hbase : coeff (p^2) 30 base=(a,b)) (hstride : coeff (p^2) 47 stride=(1,0))
    (hres : (70*((a+3*b)*(a+3*b))+4-s)%(p^2)=p*w) (hd : Depth p 1 (p*w)) :
    ∀ r : Nat, Depth p 1 (height (orbit (base+stride*r))-s) := by
  have hr := ordered_return_of_coeff (fuel:=47) (n:=stride) (by decide) hstride
  have hc := height_read (s:=s) (fuel:=30) (n:=base) (by decide) hbase
  have hh : (height (orbit base)-s)%(p^(1+1)) =
      (((70*((a+3*b)*(a+3*b))+4-s)%(p^2))%(p^(1+1))) := by
    simpa only [Int.emod_emod] using hc
  rw [hres] at hh
  exact lock_stride (h:=stride) hr (Nat.dvd_refl _) ((depth_congr hh).mpr hd)

private theorem prime_of_trial (p : Nat) (hp : 2≤p)
    (ht : ∀ d : Fin p, 2≤d.val → p%d.val≠0) : IsPrime p := by
  refine ⟨hp,?_⟩
  intro d hd
  have hpos : 0<p := by omega
  have hle := Nat.le_of_dvd hpos hd
  by_cases h1 : d=1
  · exact Or.inl h1
  by_cases h2 : d=p
  · exact Or.inr h2
  have hdpos : 0<d := by
    by_cases he : d=0
    · simp [he] at hd
      omega
    · omega
  have hmin : 2≤d := by omega
  exact False.elim (ht ⟨d,by omega⟩ hmin (Nat.mod_eq_zero_of_dvd hd))

def p11 : InertMark := ⟨11,1,prime_of_trial 11 (by decide) (by decide),by decide,by decide⟩
def p47 : InertMark := ⟨47,1,prime_of_trial 47 (by decide) (by decide),by decide,by decide⟩
def p59 : InertMark := ⟨59,1,prime_of_trial 59 (by decide) (by decide),by decide,by decide⟩
def p67 : InertMark := ⟨67,1,prime_of_trial 67 (by decide) (by decide),by decide,by decide⟩
def p251 : InertMark := ⟨251,1,prime_of_trial 251 (by decide) (by decide),by decide,by decide⟩

def BaseLocks (j : Nat) : Prop :=
  p47.Holds 2 j ∧ p59.Holds 6 j ∧ p251.Holds 10 j

def SplitLocks (j : Nat) : Prop :=
  p67.Holds 34 j ∧ p11.Holds 52 j ∧ p47.Holds 754 j

private theorem native_height (r : Nat) : 754<height (orbit (base+stride*r)) := by
  have hs := tail_above (e:=0) (k:=1) (by decide)
  change 754<height (orbit 681) at hs
  have he : 681≤base := by decide
  exact Int.lt_of_lt_of_le hs (height_mono (Nat.le_trans he (Nat.le_add_right _ _)))

/-- The published replay supplies these six exact depth-one
    rows. All addresses in the original progression satisfy them. -/
theorem actual_six_locks (r : Nat) :
    MatrixReturn 30 (base+stride*r) ∧ BaseLocks (base+stride*r) ∧
      SplitLocks (base+stride*r) := by
  have hh := native_height r
  have h2 := exact_base_lock 2 47 1618 511 13 (by decide) (by decide) (by decide) (by decide) r
  have h6 := exact_base_lock 6 59 2755 1315 22 (by decide) (by decide) (by decide) (by decide) r
  have h10 := exact_base_lock 10 251 60534 40680 191 (by decide) (by decide) (by decide) (by decide) r
  have h34 := exact_base_lock 34 67 3125 1478 54 (by decide) (by decide) (by decide) (by decide) r
  have h52 := exact_base_lock 52 11 1 44 10 (by decide) (by decide) (by decide) (by decide) r
  have h754 := exact_base_lock 754 47 1618 511 44 (by decide) (by decide) (by decide) (by decide) r
  have marked (w : InertMark) (s : Int) (hs : s≤754)
      (hd : Depth (w.prime:Int) w.depth (height (orbit (base+stride*r))-s)) :
      w.Holds s (base+stride*r) :=
    ⟨Int.sub_pos_of_lt (Int.lt_of_le_of_lt hs hh),hd⟩
  have hm : MatrixReturn 30 (base+stride*r) :=
    matrix_return_progression matrix_returns.1 matrix_returns.2 r
  have hbase : BaseLocks (base+stride*r) :=
    ⟨marked p47 2 (by decide) h2,marked p59 6 (by decide) h6,marked p251 10 (by decide) h10⟩
  have hsplit : SplitLocks (base+stride*r) :=
    ⟨marked p67 34 (by decide) h34,marked p11 52 (by decide) h52,marked p47 754 (by decide) h754⟩
  exact ⟨hm,hbase,hsplit⟩

open SplitLabels3563 (label)
open PellReduction3558 (SquareTest)

/-- The generic refinement applied to the same archived full-return
    progression, preserving its real 2/6/10 locks and avoiding their primes. -/
theorem actual_fresh_extension :
    ∃ (i h : Nat) (a b c : InertMark), 0<h ∧
      a.prime∉([47,59,251]:List Nat) ∧ b.prime∉(a.prime::[47,59,251]) ∧
      c.prime∉(b.prime::a.prime::[47,59,251]) ∧
      MatrixReturn 30 (base+stride*i) ∧ MatrixReturn 30 (stride*h) ∧
      (∀ r, MatrixReturn 30 (base+stride*(i+h*r)) ∧ BaseLocks (base+stride*(i+h*r)) ∧
        a.Holds 34 (base+stride*(i+h*r)) ∧ b.Holds 52 (base+stride*(i+h*r)) ∧
        c.Holds 754 (base+stride*(i+h*r))) ∧
      ∀ A B : Nat, 32<label A B → (∃ R : Int, SquareTest (label A B) R) →
        ∃ w : InertMark, (w=a ∨ w=b ∨ w=c) ∧
          ∀ r, w.Holds (label A B) (base+stride*(i+h*r)) :=
  all_split_labels_on_returns (by decide : 0<stride) matrix_returns.1 matrix_returns.2
    [47,59,251] BaseLocks (fun r => (actual_six_locks r).2.1)

end NativeSplit3557

#print axioms NativeSplit3557.matrix_returns
#print axioms NativeSplit3557.wrong_stride
#print axioms NativeSplit3557.actual_six_locks
#print axioms NativeSplit3557.actual_fresh_extension
