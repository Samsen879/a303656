module

public import A303656lean.Spin

/-! Resampling a full coset works for the pure power sum and for its
convolution with the two-square law. The Boolean flag selects that convolution. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

open Limit Function

variable {P : Finset ℕ} {p : ℕ} {q d : ℕ+}

def test {n : ℕ} (squares : Bool) (a : ZMod n) :=
  if squares then beta a else n * bit (a = 0)

theorem test_coset {m n : ℕ} [NeZero m] [NeZero n] (h : m ∣ n)
    {T : Type} [Fintype T] {f : T → ZMod n}
    (hf : Injective f) {a : ZMod m} (he : ∀ t, red h (f t) = a)
    (hs : m * Fintype.card T = n) (s : Bool) :
    avg (fun t => test s (f t)) = test s a := by
  cases s
  · simp only [test,Bool.false_eq_true,ite_false,avg_mul]
    have ha := coset_atom h hf he hs 0
    rw [map_zero,eq_comm (a := (0:ZMod m))] at ha
    exact ha
  exact coset_beta h hf he hs

def powerMean (q : ℕ+) (b : ℕ) (g : ZMod q.val → ℝ) :=
  avg (fun i : ZMod (axis q.val b) => g (powerAt q b i.val))

theorem mean_project (h : d.val ∣ q.val) (b : ℕ) (g : ZMod d.val → ℝ) :
    powerMean q b (fun a => g (red h a)) = powerMean d b g := by
  have hd := Romanoff.axis_dvd_axis h b
  rw [powerMean,powerMean,← avg_quotient (red hd) (red_surj hd)
    (fun i => g (powerAt d b i.val))]
  apply avg_congr
  intro i
  rw [powerAt_project h,red_val,ZMod.val_natCast]
  exact congrArg g (powerAt_congr _ _ (Nat.mod_modEq ..).symm)

theorem mean_shift (q : ℕ+) (b a : ℕ) (g : ZMod q.val → ℝ) :
    avg (fun i : ZMod (axis q.val b) => g (powerAt q b (i.val+a))) = powerMean q b g := by
  unfold powerMean
  rw [← avg_shift (fun i : ZMod (axis q.val b) => g (powerAt q b i.val)) (a : ZMod (axis q.val b))]
  apply avg_congr
  intro i
  apply congrArg g
  apply powerAt_congr
  rw [← ZMod.natCast_eq_natCast_iff,Nat.cast_add,ZMod.natCast_zmod_val,
    ZMod.natCast_zmod_val,add_comm]

def single (q : ℕ+) (b : ℕ) (s : Bool) (a : ZMod q.val) :=
  powerMean q b (fun z => test s (a-z))

theorem single_resample (h : d.val ∣ q.val) (b : ℕ) (s : Bool) (a : ZMod q.val)
    {T : Type} [Fintype T] [Nonempty T] (r : T → ℕ)
    (hs : d.val * Fintype.card T = q.val)
    (hi : ∀ i, Injective (fun t => powerAt q b (i+r t)))
    (he : ∀ i t, red h (powerAt q b (i+r t)) = red h (powerAt q b i)) :
    single q b s a = single d b s (red h a) := by
  unfold single
  rw [← mean_project h b (fun z => test s (red h a - z))]
  let G := fun i : ZMod (axis q.val b) => fun t : T => test s (a-powerAt q b (i.val + r t))
  have ht (t : T) : avg (fun i => G i t) = powerMean q b (fun z => test s (a-z)) :=
    mean_shift q b (r t) (fun z => test s (a-z))
  rw [← avg_const (X := T) (powerMean q b (fun z => test s (a-z)))]
  refine (avg_congr (fun t => (ht t).symm)).trans ?_
  rw [← avg_comm G]
  apply avg_congr
  intro i
  exact test_coset h (f := fun t => a - powerAt q b (i.val + r t))
    (fun _ _ e => hi i.val (sub_right_inj.mp e)) (fun t => by rw [map_sub,he]) hs s

theorem single_reduce (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p)
    (hd : d.val = reduce P q.val p) (hdq : d.val ∣ q.val) (s : Bool) (a : ZMod q.val) :
    single q (base p) s a = single d (base p) s (red hdq a) := by
  have : NeZero p := ⟨(hP p (hs hp)).ne_zero⟩
  refine single_resample hdq _ _ _
    (fun t : ZMod (p^(q.val.factorization p - depth P p)) => inc P q p * t.val)
    ?_ (spin_inj hP hs hp) ?_
  · rw [hd,ZMod.card]
    exact spin_size h
  intro i t
  have he := spin_red hP hs hp h i t.val
  rw [red_val,red_val,ZMod.natCast_eq_natCast_iff] at he ⊢
  rw [hd]
  exact he

end AC.Precision
