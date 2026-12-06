import Gaussian
import AnchorData

namespace D13Gaussian.Native

set_option exponentiation.threshold 25000
set_option maxRecDepth 5000
set_option maxHeartbeats 2500000

theorem exact_anchor_geometry : Corners B C U A S a b d t x y := by
  constructor <;> decide +kernel

theorem exact_anchor_identity :
    U % 2^32 = expectedTag ∧ expectedTag = 1694572635 ∧ signedLeft x y < 0 ∧
      0 < signedHeight x y ∧ ¬ H ∣ d := by
  decide +kernel

theorem exact_anchor_traces :
    signedLeft x y + 13*(a : Int) = b ∧ signedHeight x y + 13*(d : Int) = t :=
  oriented_traces (by decide +kernel) (by decide +kernel) exact_anchor_geometry

theorem original_stock_and_head :
    0 < H ∧ C = 3^22610 ∧ S = (H*C)*originalN ∧
      13*H*(upper*upper) < C*originalN := by
  decide +kernel

/-- Native constants and height bound are fixed. The candidate supplies the
original oriented representation, complementary split, phase and in-window bound. -/
theorem original_sign1_witnesses {a₁ b₁ d₁ t₁ u : Nat} {x₁ y₁ : Int}
    (ha : 0 < a₁) (hd : 0 < d₁) (hCorners : Corners B C U A S a₁ b₁ d₁ t₁ x₁ y₁)
    (hSplit : d₁ = H*(F*u)) (hPhase : (F*u) % 96 = 1) (hUpper : F*u ≤ upper) :
    ∃ k T L M : Nat, t₁ = 3^22610*k ∧ 0 < T ∧
      D13Gate19.Equations F (3^22610) originalN H (26*(U-B)) A u k T L M :=
  witnesses_from_signed_gaussian ha hd original_stock_and_head.1 hCorners hSplit
    (by rw [← original_stock_and_head.2.1]; exact original_stock_and_head.2.2.1)
    hPhase hUpper
    (by rw [← original_stock_and_head.2.1]; exact original_stock_and_head.2.2.2)

end D13Gaussian.Native
