import Std

namespace PrimeValuation

/-- Primality stated by its positive divisors. -/
def Prime (p : Nat) : Prop :=
  1 < p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

theorem prime_of_trial (p B : Nat) (hp : 1 < p) (bound : p < (B+1)^2)
    (test : (List.range (B-1)).all (fun t => decide (¬ (t+2 ∣ p))) = true) :
    Prime p := by
  refine ⟨hp, ?_⟩
  intro d hd
  obtain ⟨k, h⟩ := hd
  by_cases one : d = 1
  · exact Or.inl one
  by_cases other : k = 1
  · exact Or.inr (by simpa [other] using h.symm)
  have positive : 0 < d * k := h ▸ (show 0 < p by omega)
  have dpos : 0 < d := Nat.pos_of_ne_zero (by intro e; simp [e] at positive)
  have kpos : 0 < k := Nat.pos_of_ne_zero (by intro e; simp [e] at positive)
  have least (b : Nat) (hb : b ∣ p) (h₂ : 2 ≤ b) : B < b := by
    by_cases below : b ≤ B
    · have ht : b-2 ∈ List.range (B-1) := List.mem_range.mpr (by omega)
      have reject := List.all_eq_true.mp test (b-2) ht
      have eq : b-2+2 = b := by omega
      rw [eq] at reject
      exact False.elim ((of_decide_eq_true reject) hb)
    · omega
  have dlarge := least d ⟨k,h⟩ (by omega)
  have klarge := least k ⟨d, h.trans (Nat.mul_comm d k)⟩ (by omega)
  have tooLarge := Nat.mul_le_mul dlarge klarge
  rw [← h, ← Nat.pow_two] at tooLarge
  exact False.elim (Nat.not_le_of_lt bound tooLarge)

theorem dvd_or_dvd {p a b : Nat} (prime : Prime p) (h : p ∣ a*b) : p ∣ a ∨ p ∣ b := by
  obtain ⟨x,y,hx,hy,eq⟩ := Nat.dvd_mul.mp h
  rcases prime.2 x ⟨y,eq.symm⟩ with one | same
  · have e : y = p := by simpa [one] using eq
    exact Or.inr (e ▸ hy)
  · exact Or.inl (same ▸ hx)

/-- Count exact divisions by p. The two guards also define boundary inputs. -/
def vp (p n : Nat) : Nat :=
  if h : 1 < p ∧ 0 < n ∧ p ∣ n then vp p (n/p) + 1 else 0
termination_by n
decreasing_by exact Nat.div_lt_self h.2.1 h.1

theorem decomposition {p n : Nat} (hp : 1 < p) (hn : 0 < n) :
    ∃ u, n = p^(vp p n) * u ∧ ¬ p ∣ u := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases d : p ∣ n
    · have pos : 0 < n/p := Nat.div_pos (Nat.le_of_dvd hn d) (by omega)
      obtain ⟨u, eq, no⟩ := ih (n/p) (Nat.div_lt_self hn hp) pos
      refine ⟨u, ?_, no⟩
      have factor : n = (n/p)*p := (Nat.div_mul_cancel d).symm
      rw [vp, dif_pos ⟨hp, hn, d⟩, Nat.pow_succ]
      calc
        n = (n/p)*p := factor
        _ = (p^vp p (n/p) * u)*p := congrArg (· * p) eq
        _ = (p^vp p (n/p) * p)*u := by ac_rfl
    · exact ⟨n, by rw [vp, dif_neg (fun h => d h.2.2), Nat.pow_zero, Nat.one_mul], d⟩

theorem dvd_form {p e u k : Nat} (hp : 1 < p) (free : ¬ p ∣ u) :
    p^k ∣ p^e*u ↔ k ≤ e := by
  constructor
  · intro d
    by_cases h : k ≤ e
    · exact h
    · have next := Nat.dvd_trans (Nat.pow_dvd_pow p (show e+1 ≤ k by omega)) d
      rw [Nat.pow_succ] at next
      exact False.elim (free ((Nat.mul_dvd_mul_iff_left (Nat.pow_pos (by omega))).mp next))
  · exact fun h => Nat.dvd_trans (Nat.pow_dvd_pow p h) (Nat.dvd_mul_right _ _)

theorem dvd_iff_le {p n k : Nat} (hp : 1 < p) (hn : 0 < n) :
    p^k ∣ n ↔ k ≤ vp p n := by
  obtain ⟨u,eq,free⟩ := decomposition hp hn
  exact (Iff.of_eq (congrArg (fun m => p^k ∣ m) eq)).trans (dvd_form hp free)

theorem one {p : Nat} (hp : 1 < p) : vp p 1 = 0 := by
  rw [vp, dif_neg]
  intro h
  exact Nat.ne_of_gt hp (Nat.eq_one_of_dvd_one h.2.2)

theorem mul {p a b : Nat} (prime : Prime p) (ha : 0 < a) (hb : 0 < b) :
    vp p (a*b) = vp p a + vp p b := by
  obtain ⟨u,eqA,freeA⟩ := decomposition prime.1 ha
  obtain ⟨v,eqB,freeB⟩ := decomposition prime.1 hb
  have free : ¬ p ∣ u*v := fun d => (dvd_or_dvd prime d).elim freeA freeB
  have form : a*b = p^(vp p a + vp p b)*(u*v) := by
    rw [Nat.pow_add]
    calc
      a*b = (p^vp p a * u)*(p^vp p b * v) := by rw [← eqA, ← eqB]
      _ = _ := by ac_rfl
  have same (k : Nat) : k ≤ vp p (a*b) ↔ k ≤ vp p a + vp p b :=
    ((dvd_iff_le prime.1 (Nat.mul_pos ha hb)).symm.trans
      (Iff.of_eq (congrArg (fun n => p^k ∣ n) form))).trans (dvd_form prime.1 free)
  exact Nat.le_antisymm ((same _).mp (Nat.le_refl _)) ((same _).mpr (Nat.le_refl _))

end PrimeValuation

#print axioms PrimeValuation.prime_of_trial
#print axioms PrimeValuation.dvd_iff_le
#print axioms PrimeValuation.mul
