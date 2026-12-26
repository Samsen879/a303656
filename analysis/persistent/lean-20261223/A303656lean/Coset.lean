module

public import A303656lean.Beta

/-! A uniform phase in one residue class averages the norm density
at level n down to the norm density at the smaller level d. -/

@[expose] public noncomputable section

namespace AC.Local

open Function Grid Finset

variable {n d : ℕ} [NeZero n] [NeZero d] {T : Type*} [Fintype T]

theorem coset_card (h : d ∣ n) (a : ZMod d) :
    d * (univ.filter fun x : ZMod n => red h x = a).card = n := by
  have e := quotient_atom (red h) (red_surj h) a
  rw [avg_bit,ZMod.card,ZMod.card,← mul_div_assoc,
    div_eq_iff (Nat.cast_ne_zero.mpr (NeZero.ne n)),one_mul] at e
  exact_mod_cast e

theorem coset_image (h : d ∣ n) {a : ZMod d} {f : T → ZMod n}
    (hf : Injective f) (he : ∀ t, red h (f t) = a) (hn : d * Fintype.card T = n) :
    univ.image f = univ.filter fun b => red h b = a := by
  apply eq_of_subset_of_card_le
  · intro b hb
    obtain ⟨x,_,rfl⟩ := mem_image.mp hb
    exact mem_filter.mpr ⟨mem_univ _,he x⟩
  · rw [card_image_of_injective _ hf,card_univ]
    exact (Nat.mul_left_cancel (NeZero.pos d) ((coset_card h a).trans hn.symm)).le

theorem coset_surj (h : d ∣ n) {a : ZMod d} {f : T → ZMod n}
    (hf : Injective f) (he : ∀ t, red h (f t) = a) (hn : d * Fintype.card T = n)
    (b : ZMod n) (hb : red h b = a) : ∃ t, f t = b := by
  have hm : b ∈ univ.image f := by rw [coset_image h hf he hn]; simp [hb]
  obtain ⟨t,_,e⟩ := mem_image.mp hm
  exact ⟨t,e⟩

theorem coset_atom (h : d ∣ n) {a : ZMod d} {f : T → ZMod n}
    (hf : Injective f) (he : ∀ t, red h (f t) = a) (hn : d * Fintype.card T = n)
    (b : ZMod n) : (n:ℝ) * avg (fun t => bit (f t = b)) = d * bit (red h b = a) := by
  by_cases hb : red h b = a
  · obtain ⟨t,rfl⟩ := coset_surj h hf he hn b hb
    have hcard : (n:ℝ) = d * (Fintype.card T : ℝ) := by exact_mod_cast hn.symm
    have hu := scaled_atom t (fun _ => 1)
    simp only [mul_one] at hu
    simp only [hf.eq_iff,hcard,mul_assoc,hu,bit_of hb]
  · have hs (t : T) : f t ≠ b := fun e => hb (e ▸ he t)
    simp only [fun t => bit_not_of (hs t),avg_zero,bit_not_of hb,mul_zero]

theorem coset_beta (h : d ∣ n) {a : ZMod d} {f : T → ZMod n}
    (hf : Injective f) (he : ∀ t, red h (f t) = a) (hn : d * Fintype.card T = n) :
    avg (fun t => beta (f t)) = beta a := by
  let B := fun (t : T) (x y : ZMod n) => bit (x^2+y^2=f t)
  have e (x y : ZMod n) : (n:ℝ) * avg (fun t => B t x y) =
      (d:ℝ) * bit ((red h x)^2+(red h y)^2=a) := by
    have he' := coset_atom h hf he hn (x^2+y^2)
    have hr : red h (x^2+y^2) = red h x ^ 2 + red h y ^ 2 :=
      by change ZMod.castHom h (ZMod d) _ = _; rw [map_add,map_pow,map_pow]; rfl
    rw [hr] at he'
    exact (congrArg ((n:ℝ) * ·) (avg_congr (fun t =>
      congrArg bit (propext (eq_comm (a := x^2+y^2) (b := f t)))))).trans he'
  simp_rw [beta_avg]
  change avg (fun t => n * avg (fun x => avg (B t x))) = _
  rw [avg_mul,avg_comm (fun t x => avg (B t x)),← avg_mul]
  have g (x : ZMod n) :
      (n:ℝ) * avg (fun t => avg (B t x)) =
      (d:ℝ) * avg (fun y : ZMod d => bit ((red h x)^2+y^2=a)) := by
    rw [avg_comm (fun t y => B t x y),← avg_mul]
    simp_rw [e]
    rw [avg_mul,avg_quotient (red h) (red_surj h) (fun y => bit ((red h x)^2+y^2=a))]
  simp_rw [g]
  rw [avg_mul,avg_quotient (red h) (red_surj h)
    (fun x => avg (fun y => bit (x^2 + y^2 = a)))]

end AC.Local
