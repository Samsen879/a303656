import H91Counts

open H91Counts SignMasks

def main (args : List String) : IO UInt32 := do
  match args with
  | [menuPath,certPath] =>
    let payload ← IO.FS.readBinFile menuPath
    if payload != menuText.toUTF8 then
      IO.println "REJECT source menu"
      return 1
    let cert ← IO.FS.readFile certPath
    if verify menuText cert then
      IO.println s!"ACCEPT {weighted (fun _ => 1) joined} addresses, {survivorCount joined} survivors, {weighted (indicator several) joined} multi-sign, {weighted multiplicity joined} sign incidences"
      return 0
    IO.println "REJECT exact joint mask counts"
    return 1
  | _ =>
    IO.eprintln "usage: lean --run Replay.lean MENU CERTIFICATE"
    return 2
