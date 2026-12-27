module

public import A303656lean.RatioKernel

/-! Finite reindexing x = u*z. Smoothness is expressed as an inclusion
of prime supports, with positivity separate from that inclusion. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def smooth (M S : ℕ) := (odds M).filter fun u => u.primeFactors ⊆ S.primeFactors
def clean (M S q : ℕ) := (odds M).filter fun z => z.Coprime (S*q)

theorem mem_smooth {M S u : ℕ} : u ∈ smooth M S ↔
    Odd u ∧ u ≤ M ∧ u.primeFactors ⊆ S.primeFactors := by
  rw [smooth,mem_filter,mem_odds,and_assoc]

theorem mem_clean {M S q z : ℕ} : z ∈ clean M S q ↔
    Odd z ∧ z ≤ M ∧ z.Coprime (S*q) := by
  rw [clean,mem_filter,mem_odds,and_assoc]

theorem supported_coprime {S u z : ℕ} (hu : 0 < u) (hs : u.primeFactors ⊆ S.primeFactors)
    (hz : z.Coprime S) : u.Coprime z := by
  apply Nat.coprime_of_dvd
  intro p hp hd
  have h := (Nat.mem_primeFactors.mp (hs (Nat.mem_primeFactors.mpr ⟨hp,hd,hu.ne'⟩))).2.1
  exact hp.coprime_iff_not_dvd.mp (Nat.Coprime.of_dvd_left h hz.symm)

theorem split_exists {S x : ℕ} (hs : 0 < S) (hx : 0 < x) :
    ∃ u z : ℕ, u*z = x ∧ u.primeFactors ⊆ S.primeFactors ∧ z.Coprime S := by
  induction x using Nat.strong_induction_on with
  | ind x ih =>
    by_cases h : x.Coprime S
    · exact ⟨1,x,one_mul _,by simp,h⟩
    obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd (mt Nat.coprime_iff_gcd_eq_one.mpr h)
    obtain ⟨hp₁,hp₂⟩ := Nat.dvd_gcd_iff.mp hd
    have hy := Nat.div_pos (Nat.le_of_dvd hx hp₁) hp.pos
    obtain ⟨u,z,he,hu,hz⟩ := ih _ (Nat.div_lt_self hx hp.one_lt) hy
    have hup : 0 < u := Nat.pos_of_dvd_of_pos (he ▸ dvd_mul_right u z) hy
    refine ⟨p*u,z,by rw [mul_assoc,he,Nat.mul_div_cancel' hp₁],?_,hz⟩
    rw [Nat.primeFactors_mul hp.ne_zero hup.ne']
    exact union_subset (Nat.primeFactors_mono hp₂ hs.ne') hu

theorem smooth_clean_cop {M S q u z : ℕ} (hu : u ∈ smooth M S) (hz : z ∈ clean M S q) :
    u.Coprime z := by
  obtain ⟨ho,_,hs⟩ := mem_smooth.mp hu
  exact supported_coprime (odd_pos ho) hs
    (Nat.coprime_mul_iff_right.mp (mem_clean.mp hz).2.2).1

theorem split_unique {M S q u v z w : ℕ} (hu : u ∈ smooth M S) (hv : v ∈ smooth M S)
    (hz : z ∈ clean M S q) (hw : w ∈ clean M S q) (he : u*z = v*w) :
    u = v ∧ z = w := by
  have e : u = v := Nat.dvd_antisymm
    ((smooth_clean_cop hu hw).dvd_of_dvd_mul_right (he ▸ dvd_mul_right u z))
    ((smooth_clean_cop hv hz).dvd_of_dvd_mul_right (he.symm ▸ dvd_mul_right v w))
  exact ⟨e,Nat.mul_left_cancel (odd_pos (mem_smooth.mp hv).1) (by rwa [e] at he)⟩

theorem split_low {M S q x : ℕ} (hs : 0 < S) (hq : q.Prime) (hx : x ∈ lows M q) :
    ∃ u ∈ smooth M S, ∃ z ∈ clean M S q, u*z = x := by
  obtain ⟨ho,hm,hd⟩ := mem_lows.mp hx
  obtain ⟨u,z,he,hu,hz⟩ := split_exists hs (odd_pos ho)
  have h₁ : u ∣ x := he ▸ dvd_mul_right _ _
  have h₂ : z ∣ x := he ▸ dvd_mul_left _ _
  refine ⟨u,mem_smooth.mpr ⟨ho.of_dvd_nat h₁,(Nat.le_of_dvd (odd_pos ho) h₁).trans hm,hu⟩,
    z,mem_clean.mpr ⟨ho.of_dvd_nat h₂,(Nat.le_of_dvd (odd_pos ho) h₂).trans hm,
      Nat.coprime_mul_iff_right.mpr ⟨hz,?_⟩⟩,he⟩
  exact Nat.Coprime.of_dvd_left h₂ (hq.coprime_iff_not_dvd.mpr hd).symm

theorem join_low {M S q u z : ℕ} (hq : q.Prime) (hqs : ¬q ∣ S)
    (hu : u ∈ smooth M S) (hz : z ∈ clean M S q) (hm : u*z ≤ M) :
    u*z ∈ lows M q := by
  obtain ⟨ho,_,hs⟩ := mem_smooth.mp hu
  obtain ⟨ho',_,hc⟩ := mem_clean.mp hz
  refine mem_lows.mpr ⟨ho.mul ho',hm,?_⟩
  intro hd
  rcases hq.dvd_mul.mp hd with h|h
  · exact hqs (Nat.mem_primeFactors.mp
      (hs (Nat.mem_primeFactors.mpr ⟨hq,h,(odd_pos ho).ne'⟩))).2.1
  · exact (hq.coprime_iff_not_dvd.mp (Nat.coprime_mul_iff_right.mp hc).2.symm) h

theorem sum_split {M S q : ℕ} (hs : 0 < S) (hq : q.Prime) (hqs : ¬q ∣ S)
    (f : ℕ → ℝ) (hf : ∀ x, M < x → f x = 0) :
    ∑ x ∈ lows M q, f x = ∑ u ∈ smooth M S, ∑ z ∈ clean M S q, f (u*z) := by
  let T := smooth M S ×ˢ clean M S q
  let U := T.filter (fun a => a.1*a.2 ≤ M)
  have e : ∑ a ∈ T, f (a.1*a.2) = ∑ a ∈ U, f (a.1*a.2) := by
    symm
    apply sum_subset (filter_subset ..)
    exact fun a ha hn => hf _ (lt_of_not_ge (fun h => hn (mem_filter.mpr ⟨ha,h⟩)))
  rw [← sum_product' _ _ (fun u z => f (u*z)),e]
  symm
  refine sum_nbij (fun a => a.1*a.2) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro a ha
    obtain ⟨ht,hm⟩ := mem_filter.mp ha
    exact join_low hq hqs (mem_product.mp ht).1 (mem_product.mp ht).2 hm
  · intro a ha b hb he
    obtain ⟨hu,hz⟩ := mem_product.mp (mem_filter.mp ha).1
    obtain ⟨hv,hw⟩ := mem_product.mp (mem_filter.mp hb).1
    exact Prod.ext (split_unique hu hv hz hw he).1 (split_unique hu hv hz hw he).2
  · intro x hx
    obtain ⟨u,hu,z,hz,e⟩ := split_low hs hq hx
    exact ⟨(u,z),mem_filter.mpr ⟨mem_product.mpr ⟨hu,hz⟩,
      e.trans_le (mem_lows.mp hx).2.1⟩,e⟩

theorem W_outside {M q x : ℕ} (C : Shape → ℕ → ℝ) (s : Shape)
    (hq : q.Prime) (hx : M < x) : W M q C s x = 0 := by
  have he : js s M q x = ∅ := by
    refine eq_empty_iff_forall_notMem.mpr fun j hj => hx.not_ge ?_
    have hp := lt_of_le_of_lt (Nat.zero_le M) hx
    exact (Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos s.apos s.bpos)
      (pow_pos hq.pos j)) hp) (dvd_mul_left ..)).trans ((mem_js hq hp).mp hj).2.1
  rw [W,he,sum_empty,mul_zero]

end AC.Ratio
