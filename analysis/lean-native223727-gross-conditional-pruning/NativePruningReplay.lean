import NativePruningControls

open A303656.NativePruning NativeOverlapControls

def main (args : List String) : IO UInt32 := do
  match args with
  | [kind, modelPath, certPath] =>
    let mode ←
      if kind == "conditional" then pure (some Mode.conditional)
      else if kind == "gross" then pure (some Mode.gross)
      else pure none
    let some mode := mode | return 2
    let payload ← IO.FS.readBinFile modelPath
    if payload != upstreamPayload.toUTF8 then
      IO.println "REJECT model"
      return 1
    let cert ← IO.FS.readFile certPath
    match verify mode upstreamPayload cert with
    | none =>
      IO.println "REJECT bounds"
      return 1
    | some ids =>
      IO.println s!"KEEP {repr ids}"
      return 0
  | _ =>
    IO.eprintln "usage: lean --run NativePruningReplay.lean {conditional|gross} MODEL CERTIFICATE"
    return 2
