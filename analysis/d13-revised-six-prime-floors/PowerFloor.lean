import ProgressionFloor

namespace D13PrimeFloor

open RouteKernel

/-- Balanced exact product on indices `[lo, lo + 2^depth)`. -/
def powerChunk (a step lo : Nat) : Nat → Nat
  | 0 => a + step*lo
  | d+1 => powerChunk a step lo d * powerChunk a step (lo+2^d) d

private theorem divisor_in_power_chunk {a step lo k d e : Nat}
    (hLo : lo ≤ k) (hHi : k < lo+2^d) (hTerm : e ∣ a+step*k) :
    e ∣ powerChunk a step lo d := by
  induction d generalizing lo with
  | zero =>
    have hi : k = lo := by simp only [Nat.pow_zero] at hHi; omega
    simpa only [powerChunk,hi] using hTerm
  | succ d ih =>
    rw [powerChunk]
    by_cases h : k < lo+2^d
    · exact Nat.dvd_mul_right_of_dvd (ih hLo h) _
    · rw [Nat.pow_succ, Nat.mul_two, ← Nat.add_assoc] at hHi
      exact Nat.dvd_mul_left_of_dvd (ih (Nat.le_of_not_gt h) hHi) _

def checkPowerChunk (m a step lo depth inverse : Nat) : Bool :=
  (powerChunk a step lo depth % m * inverse) % m == 1

theorem power_chunk_sound {m a step lo depth inverse k e : Nat}
    (ok : checkPowerChunk m a step lo depth inverse = true)
    (hLo : lo ≤ k) (hHi : k < lo+2^depth)
    (hM : e ∣ m) (hTerm : e ∣ a+step*k) : e = 1 := by
  have hPow := (Nat.dvd_mod_iff hM).mpr (divisor_in_power_chunk hLo hHi hTerm)
  have hRem := (Nat.dvd_mod_iff hM).mpr (Nat.dvd_mul_right_of_dvd hPow inverse)
  rw [beq_iff_eq.mp ok] at hRem
  exact Nat.dvd_one.mp hRem

inductive PowerCover (m a step : Nat) : Nat → Nat → Prop
  | done (stop : Nat) : PowerCover m a step stop stop
  | chunk {lo depth stop inverse : Nat}
      (ok : checkPowerChunk m a step lo depth inverse = true)
      (tail : PowerCover m a step (lo+2^depth) stop) : PowerCover m a step lo stop

theorem power_cover_sound {m a step lo stop k e : Nat}
    (cover : PowerCover m a step lo stop) (hLo : lo ≤ k) (hHi : k < stop)
    (hM : e ∣ m) (hTerm : e ∣ a+step*k) : e=1 := by
  induction cover with
  | done stop => omega
  | @chunk lo depth stop inverse ok tail ih =>
    by_cases h : k < lo+2^depth
    · exact power_chunk_sound ok hLo h hM hTerm
    · exact ih (Nat.le_of_not_gt h) hHi

theorem exclude_power_cover_residue {m lo hi step p n : Nat}
    (hm : 1 < step) (hLo : lo ≤ p) (hHi : p ≤ hi)
    (hRes : p%step=1%step) (hEnd : hi < orderFloor lo step+step*n)
    (cover : PowerCover m (orderFloor lo step) step 0 n) (hDiv : p∣m) : p=1 := by
  obtain ⟨k,hk,hVal⟩ := index_of_residue hm hLo hHi hRes hEnd
  exact power_cover_sound cover (Nat.zero_le _) hk hDiv (hVal ▸ Nat.dvd_refl p)

end D13PrimeFloor
