module

public import A303656lean.Numerator
public import Mathlib.Data.Nat.Factorization.LCM

/-! Prime support of the joint period D and the lower joint period r.
I counts distinct primes only, including those common to the two axes. -/

@[expose] public noncomputable section

namespace AC

open Finset

theorem primeFactors_lcm {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    (a.lcm b).primeFactors = a.primeFactors ∪ b.primeFactors := by
  have hc := (Nat.lcm_pos (Nat.pos_of_ne_zero ha) (Nat.pos_of_ne_zero hb)).ne'
  exact Subset.antisymm
    ((Nat.primeFactors_mono (Nat.lcm_dvd_mul a b) (mul_ne_zero ha hb)).trans_eq
      (Nat.primeFactors_mul ha hb))
    (union_subset (Nat.primeFactors_mono (Nat.dvd_lcm_left a b) hc)
      (Nat.primeFactors_mono (Nat.dvd_lcm_right a b) hc))

theorem primeFactors_low {n k : ℕ} (hn : n ≠ 0) (hk : k.Prime) :
    (ordCompl[k] n).primeFactors = n.primeFactors.erase k := by
  ext p
  rw [mem_erase]
  constructor
  · intro h
    exact ⟨fun e => Nat.not_dvd_ordCompl hk hn (e ▸ (Nat.mem_primeFactors.mp h).2.1),
      Nat.primeFactors_mono (Nat.ordCompl_dvd n k) hn h⟩
  · rintro ⟨hne,h⟩
    obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp h
    have hh : p ∣ ordProj[k] n * ordCompl[k] n := by
      rw [Nat.ordProj_mul_ordCompl_eq_self]
      exact hd
    have hn' : ¬p ∣ ordProj[k] n := fun he =>
      hne ((Nat.prime_dvd_prime_iff_eq hp hk).mp (hp.dvd_of_dvd_pow he))
    exact Nat.mem_primeFactors.mpr
      ⟨hp, (hp.dvd_mul.mp hh).resolve_left hn', (Nat.ordCompl_pos k hn).ne'⟩

def I (n : ℕ) : ℝ := infl schedC n.primeFactors

theorem I_pos (n : ℕ) : 0 < I n := infl_pos validC _

@[simp] theorem I_one : I 1 = 1 := by simp [I,infl]

theorem I_mul {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) (hc : a.Coprime b) :
    I (a * b) = I a * I b := by
  simp only [I,infl,Nat.primeFactors_mul ha hb,prod_union hc.disjoint_primeFactors]

theorem I_lcm_mul_gcd {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    I (a.lcm b) * I (a.gcd b) = I a * I b := by
  simp only [I,infl,primeFactors_lcm ha hb,Nat.primeFactors_gcd ha hb,prod_union_inter]

theorem I_lcm {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    I (a.lcm b) = I a * I b / I (a.gcd b) :=
  (eq_div_iff (I_pos _).ne').mpr (I_lcm_mul_gcd ha hb)

theorem I_mono {a b : ℕ} (hs : a.primeFactors ⊆ b.primeFactors) : I a ≤ I b := by
  have hle (j : ℕ) : 1 ≤ 1 / (1 - schedC j) :=
    (one_le_div (gap_pos (validC j).2)).mpr (sub_le_self _ (validC j).1.le)
  have hh : 1 ≤ infl schedC (b.primeFactors \ a.primeFactors) :=
    one_le_prod₀ (fun j _ => hle j)
  calc
    _ ≤ infl schedC (b.primeFactors \ a.primeFactors) * I a :=
      le_mul_of_one_le_left (I_pos a).le hh
    _ = _ := prod_sdiff hs

namespace Grid

def D (A : Grid) := A.h.lcm A.g
def remD (A : Grid) (k : ℕ) := (A.low k).D

variable (A B : Grid) (k : ℕ)

theorem D_pos : 0 < A.D := Nat.lcm_pos A.hpos A.gpos
theorem remD_pos : 0 < A.remD k := (A.low k).D_pos
theorem h_dvd_D : A.h ∣ A.D := Nat.dvd_lcm_left ..
theorem g_dvd_D : A.g ∣ A.D := Nat.dvd_lcm_right ..
theorem h_le_D : A.h ≤ A.D := Nat.le_of_dvd A.D_pos A.h_dvd_D
theorem g_le_D : A.g ≤ A.D := Nat.le_of_dvd A.D_pos A.g_dvd_D

theorem primes_D : A.D.primeFactors = A.primes := by
  rw [D,primeFactors_lcm A.hpos.ne' A.gpos.ne',primes_eq]

theorem remD_eq : A.remD k = ordCompl[k] A.D := by
  refine Nat.eq_of_factorization_eq (A.remD_pos k).ne'
    (Nat.ordCompl_pos k A.D_pos.ne').ne' ?_
  intro j
  rw [remD,D,Nat.factorization_lcm (A.low k).hpos.ne' (A.low k).gpos.ne',
    Finsupp.sup_apply,Nat.factorization_ordCompl,D,Nat.factorization_lcm A.hpos.ne' A.gpos.ne']
  simp only [low,Nat.factorization_ordCompl,Finsupp.erase_apply,Finsupp.sup_apply]
  split <;> simp

theorem primary_H {k : ℕ} (hk : k.Prime) :
    (A.primary k).H = ordProj[k] A.D := by
  rw [D,Nat.factorization_lcm A.hpos.ne' A.gpos.ne',Finsupp.sup_apply]
  change max (k ^ A.h.factorization k) (k ^ A.g.factorization k) =
    k ^ max (A.h.factorization k) (A.g.factorization k)
  rcases le_total (A.h.factorization k) (A.g.factorization k) with hl|hl
  · rw [max_eq_right hl,max_eq_right (Nat.pow_le_pow_right hk.pos hl)]
  · rw [max_eq_left hl,max_eq_left (Nat.pow_le_pow_right hk.pos hl)]

theorem D_decompose {k : ℕ} (hk : k.Prime) :
    (A.primary k).H * A.remD k = A.D := by
  rw [primary_H A hk, remD_eq, Nat.ordProj_mul_ordCompl_eq_self]

theorem remD_dvd : A.remD k ∣ A.D := by
  rw [remD_eq]
  exact Nat.ordCompl_dvd ..

theorem remD_le : A.remD k ≤ A.D := Nat.le_of_dvd A.D_pos (A.remD_dvd k)

theorem lower_eq {k : ℕ} (hk : k.Prime) (ht : A.top = k) :
    A.lower k = (A.remD k).primeFactors := by
  rw [remD_eq,primeFactors_low A.D_pos.ne' hk,primes_D]
  ext j
  rw [lower,mem_filter,mem_erase]
  exact ⟨fun ⟨h,l⟩ => ⟨l.ne,h⟩,
    fun ⟨ne,h⟩ => ⟨h,lt_of_le_of_ne ((le_top h).trans_eq ht) ne⟩⟩

theorem lower_union {k : ℕ} (hk : k.Prime) (ha : A.top = k) (hb : B.top = k) :
    infl schedC (A.lower k ∪ B.lower k) = I ((A.remD k).lcm (B.remD k)) := by
  rw [lower_eq A hk ha,lower_eq B hk hb,I,
    primeFactors_lcm (A.remD_pos k).ne' (B.remD_pos k).ne']

end Grid

end AC
