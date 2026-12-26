module

public import A303656lean.OrbitMass
public import A303656lean.NormTable

/-! L2 at 2. The two exponents have fixed parity and independent uniform
half-exponents. These are averages over the exact one-prime periods. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid Finset

theorem avg_pos_iff {T : Type*} [Fintype T] [Nonempty T] {f : T → ℝ}
    (hf : ∀ t, 0 ≤ f t) : 0 < avg f ↔ ∃ t, 0 < f t := by
  rw [avg,lt_div_iff₀ (card_pos_real _),zero_mul]
  constructor
  · intro h
    by_contra! hn
    exact h.not_ge (sum_nonpos (fun x _ => hn x))
  · rintro ⟨t,ht⟩
    exact sum_pos' (fun x _ => hf x) ⟨t,mem_univ _,ht⟩

def center (n : ℕ) (c : Parity) : ZMod n := 3 ^ c.1.val + 5 ^ c.2.val

theorem centers :
    center 8 (0,0) = 2 ∧ center 8 (0,1) = 6 ∧
    center 8 (1,0) = 4 ∧ center 8 (1,1) = 0 := by
  decide

theorem value_red {k l : ℕ} (hl : l ≤ k) (he : l ≤ 3) (c : Parity) (a b : ℕ) :
    red (Nat.pow_dvd_pow 2 hl) (value (2^k) c a b) = center (2^l) c := by
  have h₁ := period9.shallow he
  have h₂ := period25_two.shallow he
  unfold value center
  simp only [map_add,red_mul,red_pow]
  simp only [show (3 : ZMod (2^k)) = ((3:ℕ) : ZMod (2^k)) from rfl,
    show (5 : ZMod (2^k)) = ((5:ℕ) : ZMod (2^k)) from rfl,
    show (9 : ZMod (2^k)) = ((9:ℕ) : ZMod (2^k)) from rfl,
    show (25 : ZMod (2^k)) = ((25:ℕ) : ZMod (2^k)) from rfl,
    red_nat,h₁,h₂,one_pow,mul_one]
  rfl

def mass2 (k : ℕ) (A : ℤ) (c : Parity) :=
  avg (fun a : ZMod (2^(k-3)) =>
    avg (fun b : ZMod (2^(k-3)) =>
      beta ((A : ZMod (2^k)) - value (2^k) c a.val b.val)))

def Supports2 (k : ℕ) (A : ℤ) (c : Parity) :=
  ∃ a b : ℕ, 0 < beta ((A : ZMod (2^k)) - value (2^k) c a b)

theorem mass2_fixed (k : ℕ) (A : ℤ) (c : Parity) (a : ℕ) :
    avg (fun b : ZMod (2^(k-3)) => beta ((A : ZMod (2^k)) - value (2^k) c a b.val)) =
      beta ((A : ZMod (2^min k 3)) - center (2^min k 3) c) := by
  let n := 2^k
  let x : ZMod n := 3^c.1.val * 9^a
  let u : ZMod n := 5^c.2.val
  have hu : IsUnit u := (cast_unit (by decide : Nat.Coprime 5 2) k).pow _
  have e := residual_mass 2 25 3 period25_two hu ((A : ZMod n) - x)
  dsimp only at e
  have et (b : ZMod (2^(k-3))) :
      (A : ZMod (2^k)) - value (2^k) c a b.val =
        (A : ZMod n) - x - u * ((25:ℕ) : ZMod n)^b.val := by
    rw [value,← sub_sub]; rfl
  simp_rw [et]
  rw [e,map_sub,red_int,sub_sub,← map_add]
  have eh : x + u = value (2^k) c a 0 := by rw [value,pow_zero,mul_one]
  rw [eh,value_red (min_le_left k 3) (min_le_right ..)]

theorem mass2_eq (k : ℕ) (A : ℤ) (c : Parity) :
    mass2 k A c = beta ((A : ZMod (2^min k 3)) - center (2^min k 3) c) := by
  simp only [mass2,mass2_fixed,avg_const]

theorem mass2_pos (k : ℕ) (A : ℤ) (c : Parity) :
    0 < mass2 k A c ↔ Supports2 k A c := by
  constructor
  · intro h
    rw [mass2,avg_pos_iff (fun _ => avg_nonneg fun _ => beta_nonneg _)] at h
    obtain ⟨a,ha⟩ := h
    obtain ⟨b,hb⟩ := (avg_pos_iff (fun _ => beta_nonneg _)).mp ha
    exact ⟨a.val,b.val,hb⟩
  · rintro ⟨a,b,h⟩
    have hr := lower_rep (Nat.pow_dvd_pow 2 (min_le_left k 3)) ((beta_pos_iff _).mp h)
    rw [map_sub,red_int,value_red (min_le_left k 3) (min_le_right ..)] at hr
    rw [mass2_eq,beta_pos_iff]
    exact hr

theorem L2_two {k : ℕ} (hk : 3 ≤ k) (A : ℤ) (c : Parity) :
    mass2 k A c = (table8 (A - center 8 c) : ℝ) ∧
    (Supports2 k A c ↔ (A - center 8 c).val ∉ ({3,6,7} : Finset ℕ)) := by
  rw [← mass2_pos,mass2_eq,min_eq_right hk]
  exact ⟨beta8 _,beta8_pos _⟩

theorem L2_two_low (A : ℤ) (c : Parity) :
    mass2 2 A c = (table4 (A - center 4 c) : ℝ) ∧
    (Supports2 2 A c ↔ (A - center 4 c).val ≠ 3) ∧
    ∀ k : ℕ, k ≤ 1 → mass2 k A c = 1 ∧ Supports2 k A c := by
  rw [← mass2_pos,mass2_eq]
  refine ⟨beta4 _,beta4_pos _,?_⟩
  intro k hk
  rw [← mass2_pos,mass2_eq]
  rcases (show k = 0 ∨ k = 1 by omega) with rfl|rfl
  · exact ⟨beta1 _,zero_lt_one.trans_eq (beta1 _).symm⟩
  · exact ⟨beta2 _,zero_lt_one.trans_eq (beta2 _).symm⟩

end AC.Local
