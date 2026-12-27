module

public import A303656lean.SquareCRT

/-! R4 integer corollary, with the original integer powers even at
exponent zero. Valuation one is enough for the implication. -/

@[expose] public noncomputable section

namespace AC.IntCRT

open Local

def residual (n : ℤ) (x y : ℕ) := n - ((3:ℤ)^x + 5^y)

def obstructs (p : IP) (z : Lifts) (x y : ℕ) :=
  Exact p.val 1 (residual (z p).val x y)

def jointNR (p : IP) : Prop :=
  (3:ZMod (p.val^2))^(p.val-1) = 1 ∧ (5:ZMod (p.val^2))^(p.val-1) = 1

def exceptional (n : ℕ) : Prop :=
  1 < n ∧ ¬ ∃ a b x y : ℕ, n = a^2 + b^2 + 3^x + 5^y

theorem obstruction_iff (p : IP) (z : Lifts) {n : ℤ}
    (hn : (n : ZMod (p.val^2)) = z p) (x y : ℕ) :
    obstructs p z x y ↔ Exact p.val 1 (residual n x y) := by
  have he : (n : ZMod (p.val^2)) = (((z p).val:ℤ) : ZMod (p.val^2)) := by
    rw [Int.cast_natCast,ZMod.natCast_zmod_val,hn]
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub,Nat.cast_pow] at he
  have hd : (p.val:ℤ)^2 ∣ residual (z p).val x y - residual n x y := by
    rw [residual,residual,sub_sub_sub_cancel_right]
    exact he
  exact ⟨fun h => h.move (by decide : 1 < 2) hd,fun h =>
    h.move (by decide : 1 < 2) (dvd_sub_comm.mp hd)⟩

theorem integer_point {V : Panel} {z : Lifts} {n : ℤ}
    (hn : (n : ZMod (modulus V)) = crtRep V z) {x y : ℕ}
    (ho : ∃ p ∈ V, obstructs p z x y) :
    ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^x + 5^y := by
  obtain ⟨p,hp,h⟩ := ho
  have he := (obstruction_iff p z ((crt_class V z n).mp hn p hp) x y).mp h
  intro a b hab
  have hr : residual n x y = a^2+b^2 := by rw [residual,hab]; ring
  rw [hr] at he
  exact no_odd_norm p.mod4 (by decide : Odd 1) a b he

theorem integer_CRT_for (V : Panel) (z : Lifts) (S : ℕ → ℕ → Prop)
    (ho : ∀ x y, S x y → ∃ p ∈ V, obstructs p z x y) :
    ∃ r : ℕ, r < modulus V ∧ (∀ p ∈ V, (r : ZMod (p.val^2)) = z p) ∧
      ∀ n : ℤ, (n : ZMod (modulus V)) = r → ∀ x y : ℕ, S x y →
        ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^x + 5^y := by
  exact ⟨crtRep V z,rep_lt V z,fun _ h => rep_matches V z h,
    fun _ hn x y h => integer_point hn (ho x y h)⟩

theorem integer_CRT (V : Panel) (z : Lifts)
    (ho : ∀ x y : ℕ, ∃ p ∈ V, obstructs p z x y) :
    ∀ n : ℕ, 1 < n → n ≡ crtRep V z [MOD modulus V] → exceptional n := by
  intro n hn he
  have hc : ((n:ℤ) : ZMod (modulus V)) = crtRep V z := by
    rw [Int.cast_natCast,ZMod.natCast_eq_natCast_iff]
    exact he
  refine ⟨hn,?_⟩
  rintro ⟨a,b,x,y,hab⟩
  exact integer_point hc (ho x y) a b (by exact_mod_cast hab)

theorem genuine_integer_CRT (V : Panel) (z : Lifts)
    (_hg : ∀ p ∈ V, 5 < p.val ∧ jointNR p)
    (ho : ∀ x y : ℕ, ∃ p ∈ V, Exact p.val 1 (residual (z p).val x y)) :
    ∀ n : ℕ, 1 < n → n ≡ crtRep V z [MOD ∏ p ∈ V, p.val^2] →
      ¬ ∃ a b x y : ℕ, n = a^2 + b^2 + 3^x + 5^y := by
  exact fun n hn h => (integer_CRT V z ho n hn h).2

end AC.IntCRT
