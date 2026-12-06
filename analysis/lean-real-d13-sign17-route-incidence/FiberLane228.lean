import FiberModel

namespace NativeD13Sign17

set_option maxRecDepth 5000
set_option maxHeartbeats 8000000

theorem fiber228 : earlyFiber 228 = expectedFibers[5]!.2 := by
  decide +kernel

end NativeD13Sign17
