module

public import A303656lean.Tame

/-! A finite modulus depending only on the prime set. Eliminate one
excess prime power at a time, without changing any other coordinate. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

variable {p n : ℕ} {P : Finset ℕ}

def cutoff (P : Finset ℕ) := ∏ p ∈ P, p ^ depth P p

theorem cutoff_pos (hP : ∀ r ∈ P, Nat.Prime r) : 0 < cutoff P :=
  prod_pos fun r hr => pow_pos (hP r hr).pos _

theorem depth_pos (hP : ∀ r ∈ P, Nat.Prime r) (hp : p ∈ P) : 0 < depth P p := by
  have he := (local_period hP hp).order 1
  have hc := (base_coprime (hP p hp)).pow_left (stride P)
  rw [pow_one] at he
  have hd : orderOf ((base p ^ stride P:ℕ) : ZMod p) ∣ p-1 := by
    have hu := Nat.ModEq.pow_totient hc
    rw [Nat.totient_prime (hP p hp),← ZMod.natCast_eq_natCast_iff,
      Nat.cast_pow,Nat.cast_one] at hu
    exact orderOf_dvd_iff_pow_eq_one.mpr hu
  by_contra! h
  rw [he,Nat.eq_zero_of_le_zero h,Nat.sub_zero,pow_one] at hd
  have := (hP p hp).one_lt
  have := Nat.le_of_dvd (by omega) hd
  omega

theorem cutoff_primes (hP : ∀ r ∈ P, Nat.Prime r) :
    (cutoff P).primeFactors = P := by
  ext p
  constructor
  · intro hp
    obtain ⟨h,hd,_⟩ := Nat.mem_primeFactors.mp hp
    rw [cutoff,h.prime.dvd_finsetProd_iff] at hd
    obtain ⟨r,hr,hd⟩ := hd
    exact ((Nat.prime_dvd_prime_iff_eq h (hP r hr)).mp (h.dvd_of_dvd_pow hd)).symm ▸ hr
  intro hp
  exact Nat.mem_primeFactors.mpr ⟨hP p hp, Nat.dvd_of_pow_dvd (depth_pos hP hp)
    (dvd_prod_of_mem (fun r => r^depth P r) hp),(cutoff_pos hP).ne'⟩

theorem cutoff_depth (hP : ∀ r ∈ P, Nat.Prime r) (hp : p ∈ P) :
    (cutoff P).factorization p = depth P p := by
  have hc : p.Coprime (∏ r ∈ P.erase p, r ^ depth P r) := by
    apply Nat.Coprime.prod_right
    intro r hr
    obtain ⟨he,hm⟩ := mem_erase.mp hr
    exact ((Nat.coprime_primes (hP p hp) (hP r hm)).mpr (Ne.symm he)).pow_right _
  have hd := (hP p hp).coprime_iff_not_dvd.mp hc
  have hn : 0 < ∏ r ∈ P.erase p, r ^ depth P r :=
    prod_pos fun r hr => pow_pos (hP r (mem_of_mem_erase hr)).pos _
  rw [cutoff,← mul_prod_erase P (fun r => r ^ depth P r) hp,
      Nat.factorization_mul (pow_ne_zero _ (hP p hp).ne_zero) hn.ne',add_apply,
      Nat.factorization_eq_zero_of_not_dvd hd,add_zero,Nat.factorization_pow_self (hP p hp)]

def reduce (P : Finset ℕ) (n p : ℕ) := p ^ depth P p * ordCompl[p] n

theorem reduce_dvd (h : depth P p ≤ n.factorization p) : reduce P n p ∣ n := by
  exact (Nat.mul_dvd_mul (Nat.pow_dvd_pow p h) (dvd_refl (ordCompl[p] n))).trans
    (dvd_of_eq (Nat.ordProj_mul_ordCompl_eq_self n p))

theorem reduce_pos (hp : p.Prime) (hn : n ≠ 0) : 0 < reduce P n p :=
  Nat.mul_pos (pow_pos hp.pos _) (Nat.ordCompl_pos _ hn)

theorem reduce_lt (hp : p.Prime) (hn : n ≠ 0) (h : depth P p < n.factorization p) :
    reduce P n p < n :=
  (Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_right hp.one_lt h)
    (Nat.ordCompl_pos _ hn)).trans_eq (Nat.ordProj_mul_ordCompl_eq_self n p)

theorem cutoff_dvd_reduce (hP : ∀ r ∈ P, Nat.Prime r) (hp : p ∈ P) (h : cutoff P ∣ n) :
    cutoff P ∣ reduce P n p := by
  have he := Nat.mul_dvd_mul (dvd_refl (ordProj[p] (cutoff P))) (Nat.ordCompl_dvd_ordCompl_of_dvd h p)
  rw [Nat.ordProj_mul_ordCompl_eq_self,cutoff_depth hP hp] at he
  exact he

theorem excess (hP : ∀ r ∈ P, Nat.Prime r) (hn : n ≠ 0)
    (hs : n.primeFactors ⊆ P) (h : ¬ n ∣ cutoff P) :
    ∃ p ∈ n.primeFactors, depth P p < n.factorization p := by
  rw [← Nat.factorization_le_iff_dvd hn (cutoff_pos hP).ne'] at h
  by_contra! he
  apply h
  intro p
  by_cases hp : p ∈ n.primeFactors
  · rw [cutoff_depth hP (hs hp)]
    exact he p hp
  have hz : n.factorization p = 0 := by
    rw [Nat.factorization_eq_zero_iff]
    rw [Nat.mem_primeFactors] at hp
    tauto
  rw [hz]
  exact Nat.zero_le _

end AC.Precision
