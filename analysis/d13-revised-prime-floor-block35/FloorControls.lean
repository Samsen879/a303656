import NativeFloor

namespace D13PrimeFloor

set_option maxRecDepth 6000
set_option maxHeartbeats 3000000

/-- The archived removal is material: using the original block instead of
its reduced modulus fails the same one-term unit test. -/
theorem removed_factor_control :
    removed35=3650447809 ∧ removed35 < inheritedFloor ∧ removed35%46512=1 ∧
    unreduced35 = removed35*block35.modulus ∧ removed35 ∣ unreduced35 ∧
    checkInterval block35.modulus removed35 46512 1 [1] removedInverse35=true ∧
    checkInterval unreduced35 removed35 46512 1 [1] removedInverse35=false := by
  decide +kernel

end D13PrimeFloor
