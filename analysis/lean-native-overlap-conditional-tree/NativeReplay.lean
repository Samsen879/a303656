import NativeOverlapControls

open A303656.NativeOverlap

def main (args : List String) : IO UInt32 := do
  match args with
  | [modelPath, certPath] =>
    let payload ← IO.FS.readFile modelPath
    let cert ← IO.FS.readFile certPath
    if verifyNative payload cert then
      IO.println "ACCEPT"
      return 0
    else
      IO.println (if modelMatches payload then "REJECT bounds" else "REJECT model")
      return 1
  | _ =>
    IO.eprintln "usage: lean --run NativeReplay.lean MODEL CERTIFICATE"
    return 2
