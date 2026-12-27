module

import Mathlib
import A303656lean

/-! Build the entire pinned Mathlib together with the audited library. -/

#check @AC.dcrit
#check @AC.Energy.T_iff_equal
#check @AC.Ratio.T_iff_ratio
#check @AC.Local.N_implies_LP
#check @AC.IntCRT.genuine_integer_CRT
#check @AC.Tail.A2_of_L8
#check @AC.Limit.V_from_I3
#check @AC.Energy.T_iff_integral
#check @AC.IntCRT.L1_lift
#check @AC.Limit.from_inputs

/- Typed signatures of the second-run entry points. -/
#check (AC.Tail.A2_of_PS02 : AC.Tail.PS02 → AC.Limit.A2)
#check (AC.Tail.H_PS_of_PS02 : AC.Tail.PS02 → AC.Tail.H_PS)
#check (AC.Tail.H_PS_proved : AC.Tail.H_PS)
#check (AC.Tail.primeTail : AC.Tail.PrimeTail 38400)
#check (AC.Tail.A2_unconditional : AC.Limit.A2)
#check (AC.Tail.POS_iff_LP_unconditional : AC.Limit.POS ↔ AC.Local.LP)
#check (AC.Limit.first_W : AC.Limit.First)
#check (AC.Limit.second_of_Chamizo : AC.Corr.Chamizo2022 → AC.Limit.Second)
#check (AC.Limit.I3_of_Chamizo : AC.Corr.Chamizo2022 → AC.Limit.I3)
#check (AC.Limit.V_of_Chamizo : AC.Corr.Chamizo2022 → AC.Limit.V)
#check (AC.density_zero_of_LP : AC.Corr.Chamizo2022 → AC.Local.LP → AC.Limit.DensityZero)
#check (AC.density_zero_of_NoCover : AC.Corr.Chamizo2022 → AC.NoCover → AC.Limit.DensityZero)
#check (AC.density_zero :
  AC.Corr.Chamizo2022 → AC.OldCertificate → AC.TailCondition → AC.Limit.DensityZero)
