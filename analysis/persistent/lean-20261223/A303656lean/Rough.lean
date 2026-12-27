module

public import A303656lean.Detection

/-! Small and large prime parts relative to P = n + 5. The quotient of
the order by its small-prime part is A2's r_P, including all prime powers. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

variable {n m r q : ℕ}

def Smooth (n m : ℕ) := m.primeFactors ⊆ primes n
def Rough (n r : ℕ) := ∀ p ∈ r.primeFactors, n+5 < p

def smallPart (n t : ℕ) := ∏ p ∈ t.primeFactors with p ≤ n+5, ordProj[p] t
def largePart (n t : ℕ) := ∏ p ∈ t.primeFactors with ¬p ≤ n+5, ordProj[p] t

theorem split (n : ℕ) (hq : q ≠ 0) : smallPart n q * largePart n q = q := by
  rw [smallPart,largePart,prod_filter_mul_prod_filter_not]
  exact (Nat.prod_primeFactors_pow_factorization hq).symm

theorem small_pos (n t : ℕ) : 0 < smallPart n t := prod_pos fun _ _ => Nat.ordProj_pos ..
theorem large_pos (n t : ℕ) : 0 < largePart n t := prod_pos fun _ _ => Nat.ordProj_pos ..

theorem large_dvd (n : ℕ) (hq : q ≠ 0) : largePart n q ∣ q :=
  (dvd_mul_left _ _).trans (dvd_of_eq (split n hq))

theorem large_eq (n : ℕ) (hq : q ≠ 0) :
    largePart n q = q / (∏ p ∈ primes n, ordProj[p] q) := by
  have hs : smallPart n q = ∏ p ∈ primes n, ordProj[p] q := by
    apply prod_subset
    · intro p hp
      obtain ⟨ha,hb⟩ := mem_filter.mp hp
      exact primes_iff.mpr ⟨Nat.prime_of_mem_primeFactors ha,hb⟩
    intro p hp hn
    obtain ⟨h,he⟩ := primes_iff.mp hp
    have hd : ¬ p ∣ q := fun hd => hn (mem_filter.mpr ⟨Nat.mem_primeFactors.mpr ⟨h,hd,hq⟩,he⟩)
    rw [Nat.factorization_eq_zero_of_not_dvd hd,pow_zero]
  rw [← hs]
  exact (Nat.div_eq_of_eq_mul_right (small_pos _ _) (split n hq).symm).symm

theorem product_primes {s : Finset ℕ} (hs : s ⊆ q.primeFactors) :
    (∏ p ∈ s, ordProj[p] q).primeFactors ⊆ s := by
  intro p hp
  obtain ⟨h,hd,_⟩ := Nat.mem_primeFactors.mp hp
  rw [h.prime.dvd_finsetProd_iff] at hd
  obtain ⟨r,hr,hu⟩ := hd
  have he := (Nat.prime_dvd_prime_iff_eq h (Nat.prime_of_mem_primeFactors (hs hr))).mp
    (h.dvd_of_dvd_pow hu)
  exact he.symm ▸ hr

theorem smooth_part (n q : ℕ) : Smooth n (smallPart n q) := by
  refine (product_primes (filter_subset ..)).trans ?_
  intro p hp
  obtain ⟨h,h'⟩ := mem_filter.mp hp
  exact primes_iff.mpr ⟨Nat.prime_of_mem_primeFactors h,h'⟩

theorem rough_part (n q : ℕ) : Rough n (largePart n q) := by
  intro p hp
  have h := product_primes (q := q) (s := q.primeFactors.filter (fun p => ¬p ≤ n+5))
    (filter_subset ..) hp
  exact lt_of_not_ge (mem_filter.mp h).2

theorem smooth_coprime (hm : m ≠ 0) (hr : r ≠ 0) (hs : Smooth n m) (ht : Rough n r) :
    m.Coprime r := by
  apply Nat.coprime_of_dvd
  intro p hp hd he
  exact (ht p (Nat.mem_primeFactors.mpr ⟨hp,he,hr⟩)).not_ge
    (primes_iff.mp (hs (Nat.mem_primeFactors.mpr ⟨hp,hd,hm⟩))).2

theorem smooth_axis (hm : m ≠ 0) (hs : Smooth n m) (b : ℕ) : Smooth n (axis m b) := by
  intro p hp
  have h : p.Prime := Nat.prime_of_mem_primeFactors hp
  have hd := (Nat.dvd_of_mem_primeFactors hp).trans (axis_stride hs b)
  rcases h.dvd_mul.mp hd with hd|hd
  · rw [stride] at hd
    apply primes_iff.mpr
    refine ⟨h,?_⟩
    rcases h.dvd_mul.mp hd with ht|ht
    · have := Nat.le_of_dvd (by decide) ht
      omega
    rw [tame,h.prime.dvd_finsetProd_iff] at ht
    obtain ⟨r,hr,hd⟩ := ht
    obtain ⟨h₁,h₂⟩ := primes_iff.mp hr
    exact (Nat.le_of_dvd (Nat.sub_pos_of_lt h₁.one_lt) hd).trans
      ((Nat.sub_le r 1).trans h₂)
  exact hs (Nat.mem_primeFactors.mpr ⟨h,hd,hm⟩)

theorem smooth_dvd_small (hm : m ≠ 0) (hq : q ≠ 0) (hs : Smooth n m) (hd : m ∣ q) :
    m ∣ smallPart n q := by
  apply (smooth_coprime hm (large_pos n q).ne' hs (rough_part n q)).dvd_of_dvd_mul_right
  rw [split n hq]
  exact hd

def orderTail (n d : ℕ) := largePart n (axis d 5)
instance (n d : ℕ) : NeZero (orderTail n d) := ⟨(large_pos ..).ne'⟩

theorem orderTail_eq {d : ℕ} (n : ℕ) (hd : d ≠ 0) (hr : Rough n d) :
    orderTail n d = orderOf (5:ZMod d) / (∏ p ∈ primes n, ordProj[p] (orderOf (5:ZMod d))) := by
  have he : ¬5 ∣ d := fun h => by
    have := hr 5 (Nat.mem_primeFactors.mpr ⟨by decide,h,hd⟩)
    omega
  rw [orderTail,large_eq n (NeZero.ne _),axis_order hd,
    Nat.factorization_eq_zero_of_not_dvd he,pow_zero,Nat.div_one]

def term (n d : ℕ) : ℝ := 1 / ((d:ℝ) * orderTail n d)

/-- A2 (11) for base 5, in terms of the partial sums of the nonnegative series. -/
def Uniform (c : ℝ) : Prop :=
  ∀ n (s : Finset ℕ), (∀ d ∈ s, d ≠ 0 ∧ Rough n d) → ∑ d ∈ s, term n d ≤ c

end AC.Tail
