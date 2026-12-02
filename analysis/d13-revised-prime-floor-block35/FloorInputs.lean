import ProgressionFloor
import NativeFactorRoute
import FloorData

namespace D13PrimeFloor

open RouteKernel PrimewiseOrder

set_option maxRecDepth 10000
set_option maxHeartbeats 4000000

def block35 : StockCover.Block := NativeD13.stock[5]'(by decide +kernel)

theorem cutoff_threshold :
    inheritedFloor = 4230241393 ∧ revisedFloor = 5190672568 ∧
    D13FactorRoute.upper/D13FactorRoute.scale = 139852715053901899673197607380 ∧
    (revisedFloor-1)^3 ≤ D13FactorRoute.upper/D13FactorRoute.scale ∧
    D13FactorRoute.upper < D13FactorRoute.scale*revisedFloor^3 ∧
    D13FactorRoute.scale*inheritedFloor^3 < D13FactorRoute.upper ∧
    revisedFloor < 20205053356 ∧ 20205053356 < NativeD13.primeFloor := by
  decide +kernel

theorem block35_progression_identity :
    block35.id=35 ∧ block35∈NativeD13.stock ∧ (35,46512)∈NativeD13.orders ∧
    orderFloor inheritedFloor 46512=progressionFirst ∧ progressionCount=20649 ∧
    progressionFirst+46512*(progressionCount-1)=5190646177 ∧
    5190692689=progressionFirst+46512*progressionCount ∧
    revisedFloor-1 < progressionFirst+46512*progressionCount := by
  decide +kernel


end D13PrimeFloor
