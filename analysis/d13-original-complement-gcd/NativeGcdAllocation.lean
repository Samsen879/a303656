import GcdAllocation
import StockData
import AnchorData

namespace D13GcdAllocation

open D13Gaussian.Native

set_option maxRecDepth 6500
set_option maxHeartbeats 4500000

def forbidden : Nat := topBlock*knownP

theorem native_forbidden_constants :
    0 < forbidden ∧ S = forbidden*(H*C*stockR) ∧
    forbidden.Coprime (H*C*stockR) ∧
    H.Coprime forbidden ∧ C.Coprime forbidden ∧ F.Coprime forbidden := by
  decide +kernel

theorem native_axis_gcd_split {d t : Nat} (product : d*t=S) :
    d.gcd forbidden * t.gcd forbidden = forbidden :=
  gcd_split_of_coprime_product (product.trans native_forbidden_constants.2.1)
    native_forbidden_constants.2.2.1

/-- The normalized complementary factor allocates the same part as t. -/
theorem native_complement_gcd_split {d t k : Nat}
    (product : d*t=S) (time : t=C*k) :
    d.gcd forbidden * k.gcd forbidden = forbidden := by
  have h := native_axis_gcd_split product
  rwa [time,native_forbidden_constants.2.2.2.2.1.gcd_mul_left_cancel k] at h

theorem native_raw_allocation_test {d t k requested : Nat}
    (product : d*t=S) (time : t=C*k) (part : requested ∣ forbidden) :
    requested ∣ k ↔ requested ∣ forbidden/(d.gcd forbidden) :=
  right_allocation_test native_forbidden_constants.1
    (native_complement_gcd_split product time) part

theorem native_whole_allocation_test {d t k : Nat} (product : d*t=S) (time : t=C*k) :
    topBlock*knownP ∣ k ↔ d.Coprime (topBlock*knownP) :=
  whole_allocation_test native_forbidden_constants.1 (native_complement_gcd_split product time)

theorem native_divided_time_allocation_test {d t : Nat}
    (product : d*t=S) (normalized : C ∣ t) :
    forbidden ∣ t/C ↔ d.Coprime forbidden :=
  native_whole_allocation_test product (Nat.mul_div_cancel' normalized).symm

theorem native_normalized_axis_gcd {d : Nat} (normalized : H ∣ d) :
    d.gcd forbidden = (d/H).gcd forbidden := by
  calc
    d.gcd forbidden = (H*(d/H)).gcd forbidden :=
      congrArg (·.gcd forbidden) (Nat.mul_div_cancel' normalized).symm
    _ = (d/H).gcd forbidden := native_forbidden_constants.2.2.2.1.gcd_mul_left_cancel _

theorem native_forbidden_gcd_of_scaled_axis {d u : Nat} (split : d=H*(F*u)) :
    d.gcd forbidden = u.gcd forbidden := by
  rw [split,native_forbidden_constants.2.2.2.1.gcd_mul_left_cancel,
    native_forbidden_constants.2.2.2.2.2.gcd_mul_left_cancel]

/-- This is the literal eighth index of the sign-1 row, checked only as
a phase-and-window point. Its exponent fails the original divisor test. -/
theorem exact_sign1_window_gcd_control :
    let u := rowFirst+rowStep*8
    let e := F*u
    eLower ≤ e ∧ e ≤ upper ∧ e%rowStep=signedResidue ∧ e%96=1 ∧
    (H*e).gcd forbidden=17 ∧ ¬ e ∣ originalN := by
  decide +kernel

/-- The saved mixed divisor makes an exact split in the source sector.
Its sign is 17. The exact missing share of the forbidden block is controlU. -/
theorem archived_mixed_split_gcd_control :
    let k := originalN/controlE
    let d := H*controlE
    let t := C*k
    eLower ≤ controlE ∧ controlE ≤ upper ∧ controlE%96=17 ∧
    k*controlE=originalN ∧ d*t=S ∧ t.Coprime H ∧
    d.gcd forbidden=controlU ∧ 1 < controlU ∧
    k.gcd forbidden=forbidden/controlU ∧ ¬ forbidden ∣ k := by
  decide +kernel

end D13GcdAllocation
