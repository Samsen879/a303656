module

public import A303656lean.PowerMean
public import A303656lean.Marginal

/-! A2 Proposition 13 on all finite quotients supported on P.
The target is always projected from the same profinite integer. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

open Limit

variable {P : Finset ℕ} {p : ℕ} {q d : ℕ+}

def two (q : ℕ+) (b c : ℕ) (s : Bool) (a : ZMod q.val) :=
  powerMean q b (fun z => single q c s (a-z))

theorem two_comm (q : ℕ+) (b c : ℕ) (s : Bool) (a : ZMod q.val) :
    two q b c s a = two q c b s a := by
  unfold two single powerMean
  rw [avg_comm]
  exact avg_congr fun _ => avg_congr fun _ => congrArg (test s) (sub_right_comm ..)

theorem two_split (p : ℕ) (q : ℕ+) (s : Bool) (a : ZMod q.val) :
    two q 3 5 s a = two q (if p=5 then 5 else 3) (base p) s a := by
  unfold base
  split
  · exact two_comm ..
  rfl

theorem two_reduce (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p)
    (hd : d.val = reduce P q.val p) (hdq : d.val ∣ q.val) (s : Bool) (a : ZMod q.val) :
    two q 3 5 s a = two d 3 5 s (red hdq a) := by
  rw [two_split p q,two_split p d,two,two,
    ← mean_project hdq _ (fun z => single d (base p) s (red hdq a-z))]
  simp_rw [single_reduce hP hs hp h hd hdq,map_sub]

def panel (P : Finset ℕ) (hP : ∀ r ∈ P, Nat.Prime r) : ℕ+ :=
  ⟨cutoff P,cutoff_pos hP⟩

theorem stabilize (hP : ∀ r ∈ P, Nat.Prime r) (q : ℕ+) (hs : q.val.primeFactors ⊆ P)
    (hq : cutoff P ∣ q.val) (s : Bool) (x : Zhat) :
    two q 3 5 s (proj q x) = two (panel P hP) 3 5 s (proj (panel P hP) x) := by
  by_cases hd : q.val ∣ cutoff P
  · have he : q = panel P hP := Subtype.ext (Nat.dvd_antisymm hd hq)
    rw [he]
  obtain ⟨p,hp,h⟩ := excess hP q.property.ne' hs hd
  have hr := hP p (hs hp)
  let d : ℕ+ := ⟨reduce P q.val p,reduce_pos hr q.property.ne'⟩
  have hdq : d.val ∣ q.val := reduce_dvd h.le
  have hd' : d.val.primeFactors ⊆ P := (Nat.primeFactors_mono hdq q.property.ne').trans hs
  have hb : cutoff P ∣ d.val := cutoff_dvd_reduce hP (hs hp) hq
  have he : red hdq (proj q x) = proj d x := x.property d q hdq
  rw [two_reduce hP hs hp h.le rfl hdq,he]
  exact stabilize hP d hd' hb s x
termination_by q.val
decreasing_by exact reduce_lt hr q.property.ne' h

theorem two_value (q : ℕ+) (a : ZMod q.val) :
    two q 3 5 true a = F q.val a.val := by
  unfold two single powerMean F
  exact avg_congr fun _ => avg_congr fun _ => (summand_beta q a _ _).symm

theorem finite_stable (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hq : cutoff P ∣ q.val) : finite q = finite (panel P hP) := by
  ext x
  rw [finite,finite,f,f,← two_value,← two_value,stabilize hP q hs hq]

theorem f_stable (hP : ∀ r ∈ P, Nat.Prime r) {n : ℕ} (hn : n ≠ 0)
    (hs : n.primeFactors ⊆ P) (hq : cutoff P ∣ n) (A : ℤ) :
    f n A = f (cutoff P) A := by
  have he (q : ℕ+) : finite q (embed A) = f q.val A := by
    apply f_congr
    rw [Int.cast_natCast,ZMod.natCast_zmod_val]
    rfl
  let q : ℕ+ := ⟨n,Nat.pos_of_ne_zero hn⟩
  exact (he q).symm.trans ((congrFun (finite_stable (q := q) hP hs hq) (embed A)).trans
    (he (panel P hP)))

end AC.Precision
