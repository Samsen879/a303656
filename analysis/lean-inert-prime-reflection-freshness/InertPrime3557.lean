import Std

namespace InertPrime3557

/-- Ordinary primality by positive divisors. -/
abbrev IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

abbrev ExactPow (p e n : Nat) : Prop := p^e ∣ n ∧ ¬ p^(e+1) ∣ n

private theorem residue_product_three (a b : Nat) (h : (a*b)%4=3) :
    (a%4=3 ∧ b%4=1) ∨ (a%4=1 ∧ b%4=3) := by
  have table : ∀ x y : Fin 4, (x.val*y.val)%4=3 →
      (x.val=3 ∧ y.val=1) ∨ (x.val=1 ∧ y.val=3) := by decide
  rw [Nat.mul_mod] at h
  exact table ⟨a%4,Nat.mod_lt _ (by decide)⟩ ⟨b%4,Nat.mod_lt _ (by decide)⟩ h

/-- Descend to a proper divisor that remains 3 modulo 4. -/
theorem prime_three_dvd (n : Nat) (h : n%4=3) :
    ∃ p, IsPrime p ∧ p%4=3 ∧ p ∣ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    have hn : 2≤n := by omega
    classical
    by_cases hp : IsPrime n
    · exact ⟨n,hp,h,Nat.dvd_refl _⟩
    have hex : ∃ d, d ∣ n ∧ d ≠ 1 ∧ d ≠ n := by
      apply Classical.byContradiction
      intro hm
      apply hp
      refine ⟨hn,?_⟩
      intro d hd
      by_cases h1 : d=1
      · exact Or.inl h1
      by_cases h2 : d=n
      · exact Or.inr h2
      exact False.elim (hm ⟨d,hd,h1,h2⟩)
    obtain ⟨d,hd,hd1,hdn⟩ := hex
    obtain ⟨b,he⟩ := hd
    have hdpos : 0<d := by
      apply Classical.byContradiction
      intro hzero
      have : d=0 := by omega
      simp [this] at he
      omega
    have hbpos : 0<b := by
      apply Classical.byContradiction
      intro hzero
      have : b=0 := by omega
      simp [this] at he
      omega
    have dl : d<n := by
      have := Nat.le_of_dvd (by omega : 0<n) (show d∣n from ⟨b,he⟩)
      omega
    have bl : b<n := by
      have hm := Nat.mul_lt_mul_of_pos_right (show 1<d by omega) hbpos
      simpa [he,Nat.one_mul] using hm
    rcases residue_product_three d b (he ▸ h) with hdb | hdb
    · obtain ⟨p,hp,hm,hpd⟩ := ih d dl hdb.1
      exact ⟨p,hp,hm,Nat.dvd_trans hpd ⟨b,he⟩⟩
    · obtain ⟨p,hp,hm,hpb⟩ := ih b bl hdb.2
      exact ⟨p,hp,hm,Nat.dvd_trans hpb ⟨d,he.trans (Nat.mul_comm d b)⟩⟩

/-- Strip the exact power, with no primality assumption. -/
theorem strip_power (p n : Nat) (hp : 1<p) (hn : 0<n) :
    ∃ e m, 0<m ∧ ¬ p∣m ∧ n=p^e*m := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hd : p∣n
    · obtain ⟨u,he⟩ := hd
      have hu : 0<u := by
        apply Classical.byContradiction
        intro hzero
        have : u=0 := by omega
        simp [this] at he
        omega
      have hul : u<n := by
        have hm := Nat.mul_lt_mul_of_pos_right hp hu
        simpa [he,Nat.one_mul] using hm
      obtain ⟨e,m,hm,hpm,hh⟩ := ih u hul hu
      refine ⟨e+1,m,hm,hpm,?_⟩
      rw [he,hh,Nat.pow_succ]
      ac_rfl
    · exact ⟨0,n,hn,hd,by simp⟩

private theorem exact_of_strip {p n e m : Nat} (hp : 0<p)
    (hpm : ¬ p∣m) (he : n=p^e*m) : ExactPow p e n := by
  refine ⟨⟨m,he⟩,?_⟩
  rw [he,Nat.pow_succ]
  exact fun h => hpm (Nat.dvd_of_mul_dvd_mul_left (Nat.pow_pos hp) h)

private theorem even_power_mod_four {p e : Nat} (hp : p%4=3) (he : e%2=0) :
    p^e%4=1 := by
  have hsq : p^2%4=1 := by rw [Nat.pow_succ,Nat.pow_one,Nat.mul_mod,hp]
  have hpow (j : Nat) : (p^2)^j%4=1 := by
    induction j with
    | zero => rfl
    | succ j ih =>
      rw [Nat.pow_succ,Nat.mul_mod,ih,hsq]
  have hdecomp : e=2*(e/2) := by omega
  calc
    p^e%4 = (p^2)^(e/2)%4 := congrArg (fun r : Nat => r%4)
      ((congrArg (fun j : Nat => p^j) hdecomp).trans (Nat.pow_mul _ _ _))
    _ = 1 := hpow _

private theorem prime_gcd_one {p q : Nat} (hp : IsPrime p) (hq : IsPrime q) (hne : p≠q) :
    Nat.gcd p q=1 := by
  rcases hp.2 _ (Nat.gcd_dvd_left p q) with h | h
  · exact h
  · have hd : p∣q := h ▸ Nat.gcd_dvd_right p q
    rcases hq.2 _ hd with h1 | h2
    · have := hp.1
      omega
    · exact (hne h2).elim

private theorem pow_dvd_mul_iff {p q m : Nat} {e f : Nat} (hg : Nat.gcd p q=1) :
    p^e∣q^f*m ↔ p^e∣m := by
  have h := Nat.pow_gcd_pow_of_gcd_eq_one (k:=e) (l:=f) hg
  simpa [h] using (Nat.dvd_gcd_mul_iff_dvd_mul (k:=p^e) (n:=q^f) (m:=m)).symm

/-- Every natural number 3 modulo 4 has an ordinary prime 3 modulo 4
    at positive odd exact valuation. -/
theorem odd_inert_prime (n : Nat) (hn : n%4=3) :
    ∃ p e, IsPrime p ∧ p%4=3 ∧ e%2=1 ∧ ExactPow p e n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    have hpos : 0<n := by omega
    obtain ⟨p,hp,hp4,hpd⟩ := prime_three_dvd n hn
    have hp1 : 1<p := hp.1
    obtain ⟨e,m,hm,hpm,he⟩ := strip_power p n hp1 hpos
    have hepos : e≠0 := by
      intro hzero
      have he' : n=m := by simpa [hzero] using he
      exact hpm (he' ▸ hpd)
    by_cases hodd : e%2=1
    · exact ⟨p,e,hp,hp4,hodd,exact_of_strip (by omega) hpm he⟩
    · have heven : e%2=0 := by omega
      have hm4 := (residue_product_three (p^e) m (he ▸ hn))
      rw [even_power_mod_four hp4 heven] at hm4
      have hr : m%4=3 := by rcases hm4 with h | h <;> omega
      have hml : m<n := by
        have hh := Nat.mul_lt_mul_of_pos_right (Nat.one_lt_pow hepos hp1) hm
        simpa [he,Nat.one_mul] using hh
      obtain ⟨q,f,hq,hq4,hfo,hfD⟩ := ih m hml hr
      have hqd : q∣m := Nat.dvd_of_pow_dvd (by omega) hfD.1
      have hne : q≠p := fun h => hpm (h ▸ hqd)
      have hg := prime_gcd_one hq hp hne
      refine ⟨q,f,hq,hq4,hfo,?_⟩
      rw [he]
      exact ⟨(pow_dvd_mul_iff hg).mpr hfD.1, fun h => hfD.2 ((pow_dvd_mul_iff hg).mp h)⟩

/-- Signed interface. The divisibility checks are ordinary integer divisibility. -/
theorem positive_integer (n : Int) (hn : 0<n) (hr : n%4=3) :
    ∃ p e, IsPrime p ∧ p%4=3 ∧ e%2=1 ∧
      (p:Int)^e ∣ n ∧ ¬ (p:Int)^(e+1) ∣ n := by
  have hcast : (n.toNat:Int)=n := Int.toNat_of_nonneg (by omega)
  have hmod : ((n.toNat%4:Nat):Int)=3 := by
    rw [Int.natCast_emod,hcast]
    exact hr
  have hmodNat : n.toNat%4=3 := by exact_mod_cast hmod
  obtain ⟨p,e,hp,hp4,he,hD⟩ := odd_inert_prime n.toNat hmodNat
  refine ⟨p,e,hp,hp4,he,?_⟩
  rw [← hcast,← Int.natCast_pow,← Int.natCast_pow,Int.natCast_dvd_natCast,
    Int.natCast_dvd_natCast]
  exact hD

end InertPrime3557

#print axioms InertPrime3557.prime_three_dvd
#print axioms InertPrime3557.strip_power
#print axioms InertPrime3557.odd_inert_prime
#print axioms InertPrime3557.positive_integer
