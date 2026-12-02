import PackedConvolution

namespace PackedConvolution

/-- Bit length with the engine's zero convention for its shift loop. -/
def bitLength (n : Nat) : Nat := if n = 0 then 0 else n.log2 + 1

theorem bitLength_bound (n : Nat) : n < 2 ^ bitLength n := by
  by_cases h : n = 0
  · simp [h, bitLength]
  · simpa [bitLength, h] using Nat.lt_log2_self (n := n)

/-- The exact number of shifts needed to reduce the unsigned value to zero. -/
theorem shift_zero_iff (n k : Nat) : n >>> k = 0 ↔ bitLength n ≤ k := by
  rw [Nat.shiftRight_eq_div_pow, Nat.div_eq_zero_iff_lt (Nat.two_pow_pos _)]
  by_cases h : n = 0
  · simp [h, bitLength, Nat.two_pow_pos]
  · rw [bitLength, if_neg h, ← Nat.log2_lt h]
    rfl

def wordBase : Nat := 2^64

def slotWords (bits overlap : Nat) : Nat := (2*bits + bitLength overlap + 63) / 64

def slotRadix (words : Nat) : Nat := wordBase^words

theorem slot_bits_cover (bits overlap : Nat) :
    2*bits + bitLength overlap ≤ 64 * slotWords bits overlap := by
  let width := 2*bits + bitLength overlap
  have he := Nat.mod_add_div (width + 63) 64
  have hl := Nat.mod_lt (width + 63) (by decide : 0 < 64)
  change width ≤ 64 * ((width+63)/64)
  omega

theorem engine_width_safe (modulus overlap : Nat) :
    overlap * ((modulus-1) * (modulus-1)) <
      slotRadix (slotWords (bitLength modulus) overlap) := by
  have hMod := bitLength_bound modulus
  have hOverlap := bitLength_bound overlap
  have hc : modulus - 1 ≤ 2 ^ bitLength modulus := by omega
  calc
    overlap * ((modulus-1) * (modulus-1)) ≤
        overlap * (2^bitLength modulus * 2^bitLength modulus) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul hc hc)
    _ < 2^bitLength overlap * (2^bitLength modulus * 2^bitLength modulus) :=
      Nat.mul_lt_mul_of_pos_right hOverlap (Nat.mul_pos (Nat.two_pow_pos _) (Nat.two_pow_pos _))
    _ = 2^(2*bitLength modulus + bitLength overlap) := by
      rw [Nat.two_mul, Nat.pow_add, Nat.pow_add]
      ac_rfl
    _ ≤ slotRadix (slotWords (bitLength modulus) overlap) := by
      unfold slotRadix wordBase
      rw [← Nat.pow_mul]
      exact Nat.pow_le_pow_right (by decide : 0 < 2) (slot_bits_cover _ _)

theorem engine_digit {modulus : Nat} {xs ys : List Nat}
    (hx : ∀ a ∈ xs, a < modulus) (hy : ∀ b ∈ ys, b < modulus) (k : Nat) :
    let w := slotWords (bitLength modulus) (min xs.length ys.length)
    digit (slotRadix w) (pack (slotRadix w) xs * pack (slotRadix w) ys) k =
      diagonal xs ys k := by
  dsimp only
  exact digit_convolution (fun a ha => Nat.le_pred_of_lt (hx a ha))
    (fun b hb => Nat.le_pred_of_lt (hy b hb)) (engine_width_safe _ _) k

theorem pack_append (base : Nat) (xs ys : List Nat) :
    pack base (xs++ys) = pack base xs + base^xs.length * pack base ys := by
  induction xs with
  | nil => simp [pack]
  | cons a as ih =>
    simp only [List.cons_append, pack, ih, List.length_cons, Nat.pow_succ',
      Nat.mul_add, Nat.mul_assoc, Nat.add_assoc]

theorem pack_bound {base : Nat} {xs : List Nat}
    (hDigits : ∀ a ∈ xs, a < base) : pack base xs < base^xs.length := by
  induction xs with
  | nil => simp [pack]
  | cons a as ih =>
    have ha := hDigits a List.mem_cons_self
    have ht := ih (fun b hb => hDigits b (List.mem_cons_of_mem _ hb))
    have hm := Nat.mul_le_mul_left base (show pack base as + 1 ≤ base^as.length by omega)
    rw [Nat.mul_succ] at hm
    simp only [pack, List.length_cons, Nat.pow_succ']
    omega

theorem pack_drop {base : Nat} (hBase : 0 < base) (xs : List Nat)
    (hDigits : ∀ a ∈ xs, a < base) (n : Nat) :
    pack base (xs.drop n) = pack base xs / base^n := by
  induction n generalizing xs with
  | zero => simp
  | succ n ih =>
    cases xs with
    | nil => simp [pack]
    | cons a as =>
      have ha := hDigits a List.mem_cons_self
      simp only [List.drop_succ_cons, pack, Nat.pow_succ', ← Nat.div_div_eq_div_mul,
        Nat.add_mul_div_left _ _ hBase, Nat.div_eq_of_lt ha, Nat.zero_add]
      exact ih as (fun b hb => hDigits b (List.mem_cons_of_mem _ hb))

theorem pack_take {base : Nat} (hBase : 0 < base) (xs : List Nat)
    (hDigits : ∀ a ∈ xs, a < base) (n : Nat) :
    pack base (xs.take n) = pack base xs % base^n := by
  by_cases hn : n ≤ xs.length
  · have hLen := List.length_take_of_le (l := xs) hn
    have hBound := pack_bound (xs := xs.take n)
      (fun a ha => hDigits a (List.mem_of_mem_take ha))
    rw [hLen] at hBound
    have hPack := pack_append base (xs.take n) (xs.drop n)
    rw [List.take_append_drop, hLen] at hPack
    rw [hPack, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hBound]
  · have hLe : xs.length ≤ n := by omega
    have hBound := Nat.lt_of_lt_of_le (pack_bound hDigits) (Nat.pow_le_pow_right hBase hLe)
    rw [List.take_of_length_le hLe, Nat.mod_eq_of_lt hBound]

/-- The exact product fits the intended number of output words for nonempty operands. -/
theorem engine_buffer_capacity {modulus : Nat} {xs ys : List Nat}
    (hxLen : 0 < xs.length) (hyLen : 0 < ys.length)
    (hx : ∀ a ∈ xs, a < modulus) (hy : ∀ b ∈ ys, b < modulus) :
    let w := slotWords (bitLength modulus) (min xs.length ys.length)
    pack (slotRadix w) xs * pack (slotRadix w) ys <
      wordBase ^ (w * (xs.length + ys.length - 1)) := by
  dsimp only
  rw [← pack_convolve, Nat.pow_mul, ← length_convolve hxLen hyLen]
  exact pack_bound (convolution_digits (fun a ha => Nat.le_pred_of_lt (hx a ha))
    (fun b hb => Nat.le_pred_of_lt (hy b hb)) (engine_width_safe _ _))

/-- Joining already padded little-endian slots is the same integer packing at both radices. -/
theorem pack_word_slots (words : Nat) (slots : List (List Nat))
    (hWidth : ∀ s ∈ slots, s.length = words) :
    pack wordBase slots.flatten = pack (slotRadix words) (slots.map (pack wordBase)) := by
  induction slots with
  | nil => rfl
  | cons a as ih =>
    have hA := hWidth a List.mem_cons_self
    have hTail := ih (fun s hs => hWidth s (List.mem_cons_of_mem _ hs))
    simp only [List.flatten_cons, List.map_cons, pack_append, hA, slotRadix, pack, hTail]

/-- The exact contiguous little-endian word slice used by the engine's import step. -/
theorem pack_word_slice (buf : List Nat) (hDigits : ∀ x ∈ buf, x < wordBase)
    (words k : Nat) :
    pack wordBase ((buf.drop (words*k)).take words) =
      digit (slotRadix words) (pack wordBase buf) k := by
  have hPos : 0 < wordBase := Nat.two_pow_pos _
  have hDrop : ∀ a ∈ buf.drop (words*k), a < wordBase :=
    fun a ha => hDigits a (List.mem_of_mem_drop ha)
  rw [pack_take hPos _ hDrop, pack_drop hPos _ hDigits]
  simp only [digit, slotRadix, Nat.pow_mul]

/-- If the exported buffer represents the exact product, unpacking a slot gives the
ordinary convolution coefficient reduced modulo the same stock. -/
theorem engine_buffer_mod {modulus : Nat} {xs ys buf : List Nat}
    (hx : ∀ a ∈ xs, a < modulus) (hy : ∀ b ∈ ys, b < modulus)
    (hBuf : ∀ v ∈ buf, v < wordBase) (k : Nat)
    (hExport : let w := slotWords (bitLength modulus) (min xs.length ys.length)
      pack wordBase buf = pack (slotRadix w) xs * pack (slotRadix w) ys) :
    let w := slotWords (bitLength modulus) (min xs.length ys.length)
    pack wordBase ((buf.drop (w*k)).take w) % modulus = diagonal xs ys k % modulus := by
  dsimp only at hExport ⊢
  rw [pack_word_slice _ hBuf, hExport, engine_digit hx hy]

end PackedConvolution
