import WordSlots

namespace PackedConvolutionControls

open PackedConvolution

def stock : Nat := 2^32 + 1
def samples : List Nat := [2^32, 2^32]
def productWords : List Nat := [0, 1, 0, 2, 0, 1]

theorem composite_width :
    stock = 641 * 6700417 ∧ bitLength stock = 33 ∧
    slotWords (bitLength stock) (min samples.length samples.length) = 2 := by
  decide +kernel

theorem composite_ordinary :
    (List.range 3).map (diagonal samples samples) = [2^64, 2^65, 2^64] := by
  decide +kernel

/-- Exercise the proved engine slice theorem with a real two-word coefficient slot. -/
theorem composite_word_slice (k : Nat) :
    pack wordBase ((productWords.drop (2*k)).take 2) % stock =
      diagonal samples samples k % stock := by
  have ha : ∀ a ∈ samples, a < stock := by
    intro a ha
    have he : a = 2^32 := by simpa [samples] using ha
    subst a
    decide +kernel
  have hb : ∀ a ∈ productWords, a < wordBase := by
    intro a ha
    have he : a = 0 ∨ a = 1 ∨ a = 2 := by
      simp [productWords] at ha
      omega
    rcases he with rfl | rfl | rfl <;> decide +kernel
  have hExport : pack wordBase productWords = pack (slotRadix 2) samples * pack (slotRadix 2) samples := by
    decide +kernel
  simpa only [composite_width.2.2] using
    engine_buffer_mod (buf := productWords) ha ha hb k (by simpa only [composite_width.2.2] using hExport)

theorem composite_reduced_outputs :
    (List.range 3).map (fun k => pack wordBase ((productWords.drop (2*k)).take 2) % stock) = [1,2,1] := by
  decide +kernel

/-- One word holds every input. The first output equals the radix and its carry
increments the next coefficient, which would otherwise fit in that word. -/
theorem insufficient_one_word :
    diagonal [2^32, 1] [2^32] 0 = wordBase ∧
    diagonal [2^32, 1] [2^32] 1 = 2^32 ∧
    digit wordBase (pack wordBase [2^32, 1] * pack wordBase [2^32]) 0 = 0 ∧
    digit wordBase (pack wordBase [2^32, 1] * pack wordBase [2^32]) 1 = 2^32+1 := by
  decide +kernel

end PackedConvolutionControls

#print axioms PackedConvolution.length_convolve
#print axioms PackedConvolution.pack_add
#print axioms PackedConvolution.pack_scale
#print axioms PackedConvolution.pack_convolve
#print axioms PackedConvolution.coeff_convolve
#print axioms PackedConvolution.diagonal_comm
#print axioms PackedConvolution.diagonal_bound
#print axioms PackedConvolution.digit_pack
#print axioms PackedConvolution.convolution_digits
#print axioms PackedConvolution.digit_convolution
#print axioms PackedConvolution.bitLength_bound
#print axioms PackedConvolution.shift_zero_iff
#print axioms PackedConvolution.slot_bits_cover
#print axioms PackedConvolution.engine_width_safe
#print axioms PackedConvolution.engine_digit
#print axioms PackedConvolution.pack_append
#print axioms PackedConvolution.pack_bound
#print axioms PackedConvolution.pack_drop
#print axioms PackedConvolution.pack_take
#print axioms PackedConvolution.engine_buffer_capacity
#print axioms PackedConvolution.pack_word_slots
#print axioms PackedConvolution.pack_word_slice
#print axioms PackedConvolution.engine_buffer_mod
#print axioms PackedConvolutionControls.composite_width
#print axioms PackedConvolutionControls.composite_ordinary
#print axioms PackedConvolutionControls.composite_word_slice
#print axioms PackedConvolutionControls.composite_reduced_outputs
#print axioms PackedConvolutionControls.insufficient_one_word
