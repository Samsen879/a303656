import PrimeCertificate
import P2Data
import StockData

namespace D13StockSource

open PrimewiseOrder D13Gaussian.Native

set_option maxRecDepth 6500
set_option maxHeartbeats 4000000

private theorem prime541 : IsPrime 541 :=
  prime_of_trial_cover (stop := 24) (by decide +kernel) (by decide +kernel)
    (.chunk (count := 22) (by decide +kernel) (.done 24))

private theorem prime5691493 : IsPrime 5691493 := by
  refine prime_of_trial_cover (stop := 2386) (by decide +kernel) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 256) (by decide +kernel) ?_
  refine .chunk (count := 80) (by decide +kernel) ?_
  exact .done 2386

private theorem prime233713 : IsPrime 233713 :=
  prime_of_one_step (a := 2) (by decide +kernel) (by decide +kernel) prime541
    (by decide +kernel) (by decide +kernel) aux233713Full aux233713Small1
    (by decide +kernel) (by decide +kernel) (by decide +kernel)

private theorem prime14022781 : IsPrime 14022781 :=
  prime_of_one_step (a := 2) (by decide +kernel) (by decide +kernel) prime233713
    (by decide +kernel) (by decide +kernel) auxQFull auxQSmall1
    (by decide +kernel) (by decide +kernel) (by decide +kernel)

private theorem prime7717664509 : IsPrime 7717664509 :=
  prime_of_one_step (a := 2) (by decide +kernel) (by decide +kernel) prime5691493
    (by decide +kernel) (by decide +kernel) auxRFull auxRSmall1
    (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem archived_p2_prime : IsPrime p2 :=
  prime_of_two_steps (a := 2) (by decide +kernel) (by decide +kernel)
    prime14022781 prime7717664509
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    nativeP2Full nativeP2Small1 nativeP2Small2
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem changed_p2_residue_rejected :
    checkReduction 2 p2 (p2-1) 14022781
      {nativeP2Small1 with residue := nativeP2Small1.residue+1} = false := by
  decide +kernel

end D13StockSource
