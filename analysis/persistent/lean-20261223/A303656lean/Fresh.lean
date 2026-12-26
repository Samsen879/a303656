module

public import A303656lean.Cells
public import Mathlib.Data.Nat.Factorial.Basic

/-! A strictly larger finite tail panel. No distribution estimate is needed. -/

@[expose] public section

namespace AC

open Finset

theorem factor_three_mod_four (n : ℕ) (hn : n % 4 = 3) :
    ∃ p, Nat.Prime p ∧ p % 4 = 3 ∧ p ∣ n := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    obtain ⟨p,hp,m,hm⟩ := Nat.exists_prime_and_dvd (show n ≠ 1 by omega)
    by_cases h : p % 4 = 3
    · exact ⟨p,hp,h,⟨m,hm⟩⟩
    have hmul : (p % 4 * (m % 4)) % 4 = 3 := by rw [← Nat.mul_mod,← hm]; exact hn
    have hg : m % 4 = 3 := by
      rcases (show p % 4 = 0 ∨ p % 4 = 1 ∨ p % 4 = 2 by omega) with he|he|he <;>
        rw [he] at hmul <;> omega
    have hl : m < n := by
      rw [hm]
      exact lt_mul_of_one_lt_left (by omega) hp.one_lt
    obtain ⟨q,hq,hr,hd⟩ := ih m hl hg
    exact ⟨q,hq,hr,hm.symm ▸ dvd_mul_of_dvd_right hd p⟩

theorem inert_above (L : ℕ) : ∃ p : IP, L < p.val := by
  let t := (L+3).factorial
  have ht : 0 < t := Nat.factorial_pos _
  obtain ⟨p,hp,hm,hd⟩ := factor_three_mod_four (4*t-1) (by omega)
  have hl : L+3 < p := by
    by_contra! h
    have hd' : p ∣ 4*t := dvd_mul_of_dvd_right (Nat.dvd_factorial hp.pos h) _
    have h1 := Nat.dvd_sub hd' hd
    rw [show 4*t-(4*t-1) = 1 by omega] at h1
    exact hp.ne_one (Nat.dvd_one.mp h1)
  exact ⟨⟨p,hp,by omega,hm⟩, by change L < p; omega⟩

theorem add_fresh {L : ℕ} {V : Panel} (hv : Beyond L V) :
    ∃ U : Panel, V ⊂ U ∧ Beyond L U := by
  obtain ⟨p,hp⟩ := inert_above (max L (V.sup Subtype.val))
  have hn : p ∉ V := fun h =>
    not_le_of_gt hp ((le_sup (f := Subtype.val) h).trans (le_max_right ..))
  refine ⟨insert p V,ssubset_insert hn,?_⟩
  intro q hq
  rcases mem_insert.mp hq with h|h
  · subst q
    exact (le_max_left ..).trans_lt hp
  · exact hv _ h

theorem strict_iff_weak (L : ℕ) (b : ℝ) :
    TailBound L b ↔ ∀ V, Beyond L V → tailBill V ≤ b := by
  constructor
  · exact fun h V hv => (h V hv).le
  · intro h V hv
    obtain ⟨U,hs,hu⟩ := add_fresh hv
    exact (tailBill_strict hs).trans_le (h U hu)

end AC
