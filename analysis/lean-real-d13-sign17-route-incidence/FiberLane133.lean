import FiberModel

namespace NativeD13Sign17

set_option maxRecDepth 5000
set_option maxHeartbeats 8000000

theorem fiber133 : earlyFiber 133 = expectedFibers[3]!.2 := by
  decide +kernel

end NativeD13Sign17
