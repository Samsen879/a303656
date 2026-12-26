module

public import A303656lean.Matching
public import A303656lean.Resampling
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Nat.ChineseRemainder

/-! Two cyclic axes. All shapes consist only of two positive moduli. -/

@[expose] public noncomputable section

namespace AC

open Finset Function
open scoped Classical

structure Grid where
  h : ℕ
  g : ℕ
  hpos : 0 < h
  gpos : 0 < g

namespace Grid

instance (A : Grid) : NeZero A.h := ⟨A.hpos.ne'⟩
instance (A : Grid) : NeZero A.g := ⟨A.gpos.ne'⟩

abbrev Torus (A : Grid) := ZMod A.h × ZMod A.g

def size (A : Grid) := A.h * A.g
def H (A : Grid) := max A.h A.g
def primes (A : Grid) := A.size.primeFactors
def top (A : Grid) := A.primes.sup id

theorem size_pos (A : Grid) : 0 < A.size := Nat.mul_pos A.hpos A.gpos
theorem H_pos (A : Grid) : 0 < A.H := A.hpos.trans_le (le_max_left ..)

@[simp] theorem card_torus (A : Grid) : Fintype.card A.Torus = A.size := by
  rw [Fintype.card_prod, ZMod.card, ZMod.card]
  rfl

theorem mem_primes {A : Grid} {j : ℕ} : j ∈ A.primes ↔ j.Prime ∧ j ∣ A.h * A.g := by
  rw [primes, Nat.mem_primeFactors, and_iff_left A.size_pos.ne']
  rfl

theorem primes_eq (A : Grid) : A.primes = A.h.primeFactors ∪ A.g.primeFactors :=
  Nat.primeFactors_mul A.hpos.ne' A.gpos.ne'

theorem le_top {A : Grid} {j : ℕ} (hj : j ∈ A.primes) : j ≤ A.top := le_sup (f := id) hj

theorem top_mem {A : Grid} (ha : A.primes.Nonempty) : A.top ∈ A.primes := by
  obtain ⟨j, hj, he⟩ := exists_mem_eq_sup A.primes ha id
  rw [top, he]
  exact hj

def primary (A : Grid) (j : ℕ) : Grid :=
  ⟨ordProj[j] A.h, ordProj[j] A.g, Nat.ordProj_pos .., Nat.ordProj_pos ..⟩

def low (A : Grid) (j : ℕ) : Grid :=
  ⟨ordCompl[j] A.h, ordCompl[j] A.g,
    Nat.ordCompl_pos j A.hpos.ne', Nat.ordCompl_pos j A.gpos.ne'⟩

def common (A B : Grid) : Grid :=
  ⟨A.h.gcd B.h, A.g.gcd B.g, Nat.gcd_pos_of_pos_left _ A.hpos,
    Nat.gcd_pos_of_pos_left _ A.gpos⟩

def quotientH (A d : Grid) : ℕ := max (A.h / d.h) (A.g / d.g)

def Fits (A M : Grid) : Prop := A.h ∣ M.h ∧ A.g ∣ M.g

variable {A B M d : Grid}

theorem fits_self (A : Grid) : A.Fits A := ⟨dvd_refl _, dvd_refl _⟩

theorem Fits.trans (h : A.Fits B) (h' : B.Fits M) : A.Fits M :=
  ⟨h.1.trans h'.1, h.2.trans h'.2⟩

theorem Fits.primes_subset (h : A.Fits M) : A.primes ⊆ M.primes := by
  intro j hj
  rw [mem_primes] at hj ⊢
  exact ⟨hj.1, hj.2.trans (mul_dvd_mul h.1 h.2)⟩

theorem primary_fits (A : Grid) (j : ℕ) : (A.primary j).Fits A :=
  ⟨Nat.ordProj_dvd .., Nat.ordProj_dvd ..⟩

theorem low_fits (A : Grid) (j : ℕ) : (A.low j).Fits A :=
  ⟨Nat.ordCompl_dvd .., Nat.ordCompl_dvd ..⟩

theorem Fits.primary_fit (h : A.Fits M) (j : ℕ) : (A.primary j).Fits (M.primary j) :=
  ⟨Nat.ordProj_dvd_ordProj_of_dvd M.hpos.ne' h.1 j,
   Nat.ordProj_dvd_ordProj_of_dvd M.gpos.ne' h.2 j⟩

theorem low_not_mem (A : Grid) {k : ℕ} (hk : k.Prime) : k ∉ (A.low k).primes := by
  intro h
  exact (hk.dvd_mul.mp (mem_primes.mp h).2).elim
    (Nat.not_dvd_ordCompl hk A.hpos.ne') (Nat.not_dvd_ordCompl hk A.gpos.ne')

theorem common_left (A B : Grid) : (A.common B).Fits A :=
  ⟨Nat.gcd_dvd_left .., Nat.gcd_dvd_left ..⟩

theorem common_right (A B : Grid) : (A.common B).Fits B :=
  ⟨Nat.gcd_dvd_right .., Nat.gcd_dvd_right ..⟩

def red {m n : ℕ} (h : m ∣ n) : ZMod n →+ ZMod m :=
  (ZMod.castHom h (ZMod m)).toAddMonoidHom

theorem red_surj {m n : ℕ} (h : m ∣ n) : Surjective (red h) :=
  ZMod.castHom_surjective h

@[simp] theorem red_nat {m n : ℕ} (h : m ∣ n) (a : ℕ) :
    red h (a : ZMod n) = (a : ZMod m) :=
  map_natCast (ZMod.castHom h (ZMod m)) a

theorem red_val {m n : ℕ} [NeZero n] (h : m ∣ n) (a : ZMod n) :
    red h a = (a.val : ZMod m) :=
  (congrArg (red h) (ZMod.natCast_zmod_val a)).symm.trans (red_nat h a.val)

theorem red_comp {m n t : ℕ} [NeZero t] (h : m ∣ n) (h' : n ∣ t) (x : ZMod t) :
    red h (red h' x) = red (h.trans h') x := by
  rw [red_val h', red_nat, red_val (h.trans h')]

def Fits.proj (h : A.Fits M) : M.Torus →+ A.Torus :=
  (red h.1).prodMap (red h.2)

theorem Fits.proj_surj (h : A.Fits M) : Surjective h.proj := by
  rintro ⟨x, y⟩
  obtain ⟨a, ha⟩ := red_surj h.1 x
  obtain ⟨b, hb⟩ := red_surj h.2 y
  exact ⟨(a,b), Prod.ext ha hb⟩

theorem Fits.proj_comp (h : A.Fits B) (h' : B.Fits M) (x : M.Torus) :
    h.proj (h'.proj x) = (h.trans h').proj x :=
  Prod.ext (red_comp h.1 h'.1 x.1) (red_comp h.2 h'.2 x.2)

theorem proj_nat (h : A.Fits M) (a b : ℕ) :
    h.proj (a, b) = ((a : ZMod A.h), (b : ZMod A.g)) :=
  Prod.ext (red_nat h.1 a) (red_nat h.2 b)

theorem lift_axis {l m n : ℕ} [NeZero l] [NeZero m] (hl : l ∣ n) (hm : m ∣ n)
    (x : ZMod l) (y : ZMod m)
    (he : red (Nat.gcd_dvd_left l m) x = red (Nat.gcd_dvd_right l m) y) :
    ∃ z : ZMod n, red hl z = x ∧ red hm z = y := by
  rw [red_val, red_val, ZMod.natCast_eq_natCast_iff] at he
  obtain ⟨a, ha, hb⟩ := Nat.chineseRemainder' he
  refine ⟨a, ?_, ?_⟩
  · rw [red_nat, (ZMod.natCast_eq_natCast_iff ..).mpr ha, ZMod.natCast_zmod_val]
  · rw [red_nat, (ZMod.natCast_eq_natCast_iff ..).mpr hb, ZMod.natCast_zmod_val]

theorem lift_pair (ha : A.Fits M) (hb : B.Fits M) (x : A.Torus) (y : B.Torus)
    (he : (A.common_left B).proj x = (A.common_right B).proj y) :
    ∃ z : M.Torus, ha.proj z = x ∧ hb.proj z = y := by
  obtain ⟨s, hs, hs'⟩ := lift_axis ha.1 hb.1 x.1 y.1 (congrArg Prod.fst he)
  obtain ⟨t, ht, ht'⟩ := lift_axis ha.2 hb.2 x.2 y.2 (congrArg Prod.snd he)
  exact ⟨(s,t), Prod.ext hs ht, Prod.ext hs' ht'⟩

theorem eq_of_parts_axis {n k : ℕ} [NeZero n] (hk : k.Prime) {x y : ZMod n}
    (hp : red (Nat.ordProj_dvd n k) x = red (Nat.ordProj_dvd n k) y)
    (hl : red (Nat.ordCompl_dvd n k) x = red (Nat.ordCompl_dvd n k) y) : x = y := by
  rw [red_val, red_val, ZMod.natCast_eq_natCast_iff] at hp hl
  have h := (Nat.modEq_and_modEq_iff_modEq_mul
    ((Nat.coprime_ordCompl hk (NeZero.ne n)).pow_left (n.factorization k))).mp ⟨hp, hl⟩
  rw [Nat.ordProj_mul_ordCompl_eq_self] at h
  simpa only [ZMod.natCast_zmod_val] using (ZMod.natCast_eq_natCast_iff ..).mpr h

theorem eq_of_parts {k : ℕ} (hk : k.Prime) {x y : A.Torus}
    (hp : (A.primary_fits k).proj x = (A.primary_fits k).proj y)
    (hl : (A.low_fits k).proj x = (A.low_fits k).proj y) : x = y :=
  Prod.ext (eq_of_parts_axis hk (congrArg Prod.fst hp) (congrArg Prod.fst hl))
    (eq_of_parts_axis hk (congrArg Prod.snd hp) (congrArg Prod.snd hl))

theorem quotientH_low (A : Grid) (k : ℕ) :
    A.quotientH (A.low k) = (A.primary k).H := by
  simp only [quotientH, low, primary, H, Nat.div_div_self (Nat.ordProj_dvd A.h k) A.hpos.ne',
    Nat.div_div_self (Nat.ordProj_dvd A.g k) A.gpos.ne']

theorem grid_hits_le (h : d.Fits A) {F : A.Torus → Prop} (hf : Matching F) (u : d.Torus) :
    hits h.proj F u ≤ min (A.h / d.h) (A.g / d.g) := by
  have hb := hits_le (red h.1) (red h.2) (red_surj h.1) (red_surj h.2) hf u
  simp only [ZMod.card] at hb
  exact hb

theorem grid_density {F : A.Torus → Prop} (hf : Matching F) :
    avg (fun x => bit (F x)) ≤ 1 / (A.H : ℝ) := by
  simpa only [ZMod.card, H] using matching_density hf

theorem grid_bMean_le (h : d.Fits A) {F : A.Torus → Prop} (hf : Matching F) (u : d.Torus) :
    bMean h.proj F u ≤ 1 / (A.quotientH d : ℝ) := by
  have hb := bMean_rect_le (red h.1) (red h.2) (red_surj h.1) (red_surj h.2) hf u
  simp only [ZMod.card] at hb
  exact hb

theorem low_fraction (A : Grid) (k : ℕ) (F : A.Torus → Prop) (u : (A.low k).Torus) :
    bMean (A.low_fits k).proj F u =
      (hits (A.low_fits k).proj F u : ℝ) / (A.primary k).size := by
  let h := A.low_fits k
  have hb := bMean_rect (red h.1) (red h.2) (red_surj h.1) (red_surj h.2) F u
  simp only [ZMod.card] at hb
  simp only [size, low, primary, Nat.cast_mul,
    Nat.div_div_self (Nat.ordProj_dvd A.h k) A.hpos.ne',
    Nat.div_div_self (Nat.ordProj_dvd A.g k) A.gpos.ne'] at hb ⊢
  exact hb

end Grid
end AC
