import ConditionalControls

open ConditionalBounds ConditionalControls

/-- The command-line demo supplies a fixed exact model. The file supplies only bounds. -/
def main (args : List String) : IO UInt32 := do
  match args with
  | [path] =>
    let input ← IO.FS.readFile path
    if verifyCertificate model branches input then
      IO.println "ACCEPT"
      return 0
    else
      IO.println "REJECT"
      return 1
  | _ =>
    IO.eprintln "usage: lean --run Replay.lean CERTIFICATE"
    return 2
