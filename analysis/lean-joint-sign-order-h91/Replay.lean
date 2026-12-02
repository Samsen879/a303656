import JointCertificate

open H91Joint

def main (args : List String) : IO UInt32 := do
  match args with
  | [menuPath,certPath] =>
    let payload ← IO.FS.readBinFile menuPath
    if payload != pinnedMenu.toUTF8 then
      IO.println "REJECT source menu"
      return 1
    let cert ← IO.FS.readFile certPath
    if !verify pinnedMenu cert then
      IO.println "REJECT exact joint masks"
      return 1
    IO.println s!"ACCEPT {addresses.length} addresses, {survivors.length} survivor, {(keys (verdict passC)).length} joint witnesses"
    return 0
  | _ =>
    IO.eprintln "usage: lean --run Replay.lean MENU CERTIFICATE"
    return 2
