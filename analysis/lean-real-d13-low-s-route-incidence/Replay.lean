import Proofs

open RouteKernel NativeD13 StockCover

def main : IO Unit := do
  let exactRows := checkIncidence 323 firstU stepU lateGates actualRoutes expectedIncidence
  let omittedRows := checkIncidence 323 firstU stepU lateGates actualRoutes missedRoute
  let cover := checkCover stock actualEdges selected
  let badCover := checkCover stock actualEdges [30]
  let hidden := checkCover stock (projectEdges actualRoutes missedRoute) [30]
  let sameLanes := laneUnion 323 missedRoute == laneUnion 323 expectedIncidence
  IO.println s!"Native rules {actualRoutes.length}, compatible lanes {repr (laneUnion 323 actualRows)}"
  IO.println s!"Exact incidence {exactRows}, stock edges {repr actualEdges}, cover {repr selected} accepted {cover}"
  IO.println s!"Omitted route incidence {omittedRows}, same lane union {sameLanes}, block 30 covers forged table {hidden}, intact table {badCover}"
  unless exactRows && !omittedRows && cover && !badCover && hidden && sameLanes do
    throw (IO.userError "unexpected D13 route replay result")
