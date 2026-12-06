import Proofs

open RouteKernel NativeD13Sign17 StockCover

def main : IO Unit := do
  let exactRows := checkIncidence 323 firstU stepU lateGates actualRoutes expectedIncidence
  let exactFibers := actualFibers == expectedFibers
  let cover := checkCover stock actualEdges selected
  let endpoint := checkEndpoints firstU nativeSize
  let shifted := checkEndpoints (firstU+stepU) (nativeSize-1)
  let omitted := checkIncidence 323 firstU stepU lateGates actualRoutes missedRoute
  let intact30 := checkCover stock actualEdges [30]
  let forged30 := checkCover stock (projectEdges actualRoutes missedRoute) [30]
  IO.println s!"Key (1,17), phase {phase}: {actualRoutes.length} rules, edges {repr actualEdges}, cover {repr selected} accepted {cover}"
  IO.println s!"Exact incidence {exactRows}, fibers {exactFibers}, lane sizes {repr (actualFibers.map fun row => (row.1,row.2.length))}"
  IO.println s!"Signed physical endpoints {physicalE 0} and {physicalE (nativeSize-1)}, accepted {endpoint}"
  IO.println s!"Inward first endpoint accepted {shifted}, omitted route accepted {omitted}, block 30 covers truncated {forged30}, intact {intact30}"
  unless exactRows && exactFibers && cover && endpoint && !shifted && !omitted &&
      !intact30 && forged30 && physicalE 0 == expectedFirstE &&
      physicalE (nativeSize-1) == expectedLastE do
    throw (IO.userError "unexpected signed D13 route replay result")
