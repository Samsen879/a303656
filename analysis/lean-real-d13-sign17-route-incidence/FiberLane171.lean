import FiberModel

namespace NativeD13Sign17

set_option maxRecDepth 5000
set_option maxHeartbeats 8000000

theorem fiber171 : earlyFiber 171 = expectedFibers[4]!.2 := by
  decide +kernel

end NativeD13Sign17
