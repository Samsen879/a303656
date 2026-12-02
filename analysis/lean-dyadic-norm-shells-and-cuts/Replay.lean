import Native

open DyadicShell DyadicShell.Controls EvenNorm OddGapBridge

def main : IO Unit := do
  unless profile fourRows Occurrence.n == [4,6,0,0] &&
      profile eightRows Occurrence.n == [3,6,4,0] do
    throw (IO.userError "native shell count mismatch")
  IO.println "PASS native gap 4 shells [4, 6, 0, 0] and gap 8 shells [3, 6, 4, 0]"
  unless fourReduced.map (raise 2) == fourRows.filter (fun p => p.n%4==0) &&
      eightReduced.map (raise 2) == eightRows.filter (fun p => p.n%4==0) do
    throw (IO.userError "twice-doubled chart mismatch")
  IO.println "PASS two canonical doublings reproduce each residue-zero shell"
  unless floorCut 2 8 7 == -1 && floorCut 2 8 8 == 0 &&
      endpointRows.map (fun p => p.r.pair) == [zeroPair] &&
      endpointReducedRows.map (raise 2) == endpointRows &&
      excludedEndpointRows.map Occurrence.n == [1] do
    throw (IO.userError "half-open endpoint mismatch")
  IO.println "PASS zero atom included on (7,8] and excluded on (8,9]"
