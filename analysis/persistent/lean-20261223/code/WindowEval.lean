import A303656lean.Rectangles

open AC.Limit AC.Window

#eval IO.println <| (List.range 65).map r2
#eval IO.println <| (List.range 33).map (fun n => ((domain n).card, totalR n))
#eval IO.println <| [2, 64, 125, 256, 1024, 4096, 16384, 65536, 262144].map
  (fun X => [width 3 X, width 5 X, (box X).card, (strip X).card])
