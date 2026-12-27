module

public import A303656lean.DivisorInverse

/-! Multiplicativity of the one- and two-variable divisor transforms. -/

@[expose] public noncomputable section

namespace AC

open Finset

theorem cop_sub {a b m n : ℕ} (h : m.Coprime n) (ha : a ∣ m) (hb : b ∣ n) :
    a.Coprime b := Nat.Coprime.of_dvd_right hb (Nat.Coprime.of_dvd_left ha h)

theorem divs_mul_sum {m n : ℕ} (hm : 0 < m) (hn : 0 < n) (hc : m.Coprime n) (f : ℕ → ℝ) :
    ∑ a ∈ (m*n).divisors, f a =
      ∑ b ∈ m.divisors, ∑ c ∈ n.divisors, f (b*c) := by
  rw [← sum_product' _ _ (fun b c => f (b*c))]
  symm
  apply sum_nbij (fun z => z.1 * z.2)
  · intro z hz
    obtain ⟨h₁,h₂⟩ := mem_product.mp hz
    exact Nat.mem_divisors.mpr ⟨mul_dvd_mul (Nat.dvd_of_mem_divisors h₁)
      (Nat.dvd_of_mem_divisors h₂),(Nat.mul_pos hm hn).ne'⟩
  · intro x hx y hy he
    obtain ⟨hx₁,hx₂⟩ := mem_product.mp hx
    obtain ⟨hy₁,hy₂⟩ := mem_product.mp hy
    change x.1 * x.2 = y.1 * y.2 at he
    have hd (a b : ℕ) (ha : a ∈ m.divisors) (hb : b ∈ n.divisors) : a.Coprime b :=
      cop_sub hc (Nat.dvd_of_mem_divisors ha) (Nat.dvd_of_mem_divisors hb)
    have e : x.1 = y.1 := Nat.dvd_antisymm
      ((hd _ _ hx₁ hy₂).dvd_of_dvd_mul_right (he ▸ dvd_mul_right x.1 x.2))
      ((hd _ _ hy₁ hx₂).dvd_of_dvd_mul_right (he.symm ▸ dvd_mul_right y.1 y.2))
    rw [e] at he
    exact Prod.ext e (Nat.mul_left_cancel (Nat.pos_of_mem_divisors hy₁) he)
  · intro a ha
    obtain ⟨b,c,hb,hc,he⟩ := Nat.dvd_mul.mp (Nat.dvd_of_mem_divisors ha)
    exact ⟨(b,c),mem_product.mpr ⟨Nat.mem_divisors.mpr ⟨hb,hm.ne'⟩,
      Nat.mem_divisors.mpr ⟨hc,hn.ne'⟩⟩,he⟩
  · exact fun _ _ => rfl

theorem mu_mul {m n : ℕ} (hc : m.Coprime n) : mu (m*n) = mu m * mu n := by
  rw [mu,mu,mu,ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hc,Int.cast_mul]

def MultPos (f : ℕ → ℝ) : Prop :=
  ∀ {m n : ℕ}, 0 < m → 0 < n → m.Coprime n → f (m*n) = f m * f n

theorem invDiv_mult {f : ℕ → ℝ} (hf : MultPos f) : MultPos (invDiv f) := by
  intro m n hm hn hc
  rw [invDiv,divs_mul_sum hm hn hc,invDiv,invDiv,sum_mul]
  apply sum_congr rfl
  intro a ha
  rw [mul_sum]
  apply sum_congr rfl
  intro b hb
  have h₁ := Nat.dvd_of_mem_divisors ha
  have h₂ := Nat.dvd_of_mem_divisors hb
  rw [Nat.mul_div_mul_comm h₁ h₂,mu_mul (cop_sub hc (Nat.div_dvd_of_dvd h₁)
    (Nat.div_dvd_of_dvd h₂)),hf (Nat.pos_of_mem_divisors ha) (Nat.pos_of_mem_divisors hb)
      (cop_sub hc h₁ h₂)]
  ring

@[simp] theorem invDiv_one (f : ℕ → ℝ) : invDiv f 1 = f 1 := by simp [invDiv,mu]

theorem invDiv_pp (f : ℕ → ℝ) {p : ℕ} (hp : p.Prime) (i : ℕ) :
    invDiv f (p^(i+1)) = f (p^(i+1)) - f (p^i) := by
  have h (j : ℕ) := sum_invDiv f (pow_pos hp.pos j)
  simp_rw [Nat.sum_divisors_prime_pow hp] at h
  rw [← h (i+1),← h i,sum_range_succ _ (i+1),add_sub_cancel_left]

def mixed (f : ℕ → ℝ) (a b : ℕ) := invPair (fun x y => f (x*y)) a b

theorem mixed_comm (f : ℕ → ℝ) (a b : ℕ) : mixed f a b = mixed f b a := by
  rw [mixed,mixed,invPair,invPair,sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by rw [mul_comm (mu _),mul_comm _ (_ : ℕ)]

theorem mixed_one (f : ℕ → ℝ) (a : ℕ) : mixed f a 1 = invDiv f a := by
  simp only [mixed,invPair_eq,invDiv_one,mul_one]

theorem mixed_pp (f : ℕ → ℝ) {p : ℕ} (hp : p.Prime) (i j : ℕ) :
    mixed f (p^(i+1)) (p^(j+1)) = f (p^(i+j+2)) - f (p^(i+j+1)) -
      (f (p^(i+j+1)) - f (p^(i+j))) := by
  rw [mixed,invPair_eq,invDiv_pp _ hp,invDiv_pp _ hp,invDiv_pp _ hp]
  simp only [← pow_add,show i + 1 + (j + 1) = i+j+2 by omega,
    show i + 1 + j = i+j+1 by omega,show i + (j + 1) = i+j+1 by omega]

theorem mixed_mult {f : ℕ → ℝ} (hf : MultPos f) {a b m n : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) (hn : 0 < n)
    (hc : (a*b).Coprime (m*n)) :
    mixed f (a*m) (b*n) = mixed f a b * mixed f m n := by
  have ham := cop_sub hc (dvd_mul_right a b) (dvd_mul_right m n)
  have hbn := cop_sub hc (dvd_mul_left b a) (dvd_mul_left n m)
  unfold mixed invPair
  rw [divs_mul_sum ha hm ham,sum_mul]
  apply sum_congr rfl
  intro x hx
  simp_rw [divs_mul_sum hb hn hbn]
  rw [sum_comm,sum_mul]
  apply sum_congr rfl
  intro y hy
  rw [mul_sum]
  apply sum_congr rfl
  intro u hu
  rw [mul_sum]
  apply sum_congr rfl
  intro v hv
  have ha' := Nat.dvd_of_mem_divisors hx
  have hb' := Nat.dvd_of_mem_divisors hy
  have hm' := Nat.dvd_of_mem_divisors hu
  have hn' := Nat.dvd_of_mem_divisors hv
  rw [Nat.mul_div_mul_comm ha' hm',Nat.mul_div_mul_comm hb' hn',
    mu_mul (cop_sub ham (Nat.div_dvd_of_dvd ha') (Nat.div_dvd_of_dvd hm')),
    mu_mul (cop_sub hbn (Nat.div_dvd_of_dvd hb') (Nat.div_dvd_of_dvd hn')),
    mul_mul_mul_comm x u y v,hf
      (Nat.mul_pos (Nat.pos_of_mem_divisors hx) (Nat.pos_of_mem_divisors hy))
      (Nat.mul_pos (Nat.pos_of_mem_divisors hu) (Nat.pos_of_mem_divisors hv))
      (cop_sub hc (mul_dvd_mul ha' hb') (mul_dvd_mul hm' hn'))]
  ring

end AC
