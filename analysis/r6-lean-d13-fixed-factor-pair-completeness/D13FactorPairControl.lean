import D13FactorPair

namespace D13FactorPairControl

open D13FactorPair

def heads (_ _ U : Int) : Prop := U%64=27 ∧ U%3=2

theorem cap : Floor (2*(10215 : Int)^2+25) 14446 := by
  unfold Floor
  decide +kernel

theorem ends : Ends 10215 14446 (12505*1520325) 0 255001 := by
  unfold Ends Floor disc
  exact ⟨by decide +kernel, Or.inl (by decide +kernel)⟩

theorem radius : Floor (12505*1520325) 137882 := by
  unfold Floor
  decide +kernel

theorem real_pair_in_menu :
    (312625,60813) ∈ pairMenu 10215 14446 (12505*1520325) 0 255001 137882 := by
  apply (pair_mem radius).mpr
  unfold Band disc
  exact ⟨by decide, by decide, by decide, by decide +kernel⟩

theorem small_rebuilt :
    ∃ X Y L R : Int, Rows 12505 1520325 1 5 X Y L R ∧ X+Y=26*14363 ∧
      PhysicalHeight 10215 14363 ∧ OriginalPhase X Y 74220 3588 ∧ heads 1 5 14363 := by
  have even : (2 : Int)∣74220 := by decide
  have h := (factor_pair_complete 12505 1520325 10215 14446 0 255001 74220 3588 1 5 14363
    (by decide) (by decide) (by decide) cap.1 ends even heads).mpr
    ⟨312625,60813,by decide,by decide,by decide,
     ((pair_mem radius).mp real_pair_in_menu).2.2.2,
     by unfold Recovered; decide +kernel,
     by decide,by decide +kernel,by unfold heads; decide +kernel⟩
  obtain ⟨X,Y,L,R,row,trace,height,phase,head⟩ := h
  exact ⟨X,Y,L,R,row,trace,(physical_height (by decide) cap).mpr height,phase,head⟩

theorem swap_fails : ¬ OriginalPhase 60813 312625 74220 3588 := by
  unfold OriginalPhase
  decide +kernel

theorem exact_bottom_fails : (1,25) ∉ pairMenu 1 5 25 24 129 5 := by
  have h : Floor 25 5 := by unfold Floor; decide +kernel
  intro lost
  have bad := ((pair_mem h).mp lost).2.2.2
  unfold Band disc at bad
  have strict := bad.2
  exact (by decide +kernel :
    ¬ (((26 : Int)*1)^2-4*25<0 ∨ (2 : Int)*min 1 25<26*1-24)) strict

theorem rejected_real_allocation {X Y : Int} (xp : 0<X) (yp : 0<Y)
    (xy : X*Y=474340755069) (tr : X+Y=26*U) : ¬PhysicalHeight 31449 U := by
  have floor : Floor (2*(31449 : Int)^2+25) 44475 := by
    unfold Floor
    decide +kernel
  intro hh
  have up := ((physical_height (by decide) floor).mp hh).2
  exact negative_top xp yp xy (by unfold disc; decide +kernel : disc 44475 474340755069<0)
    (by omega)

end D13FactorPairControl

#print axioms D13FactorPairControl.small_rebuilt
#print axioms D13FactorPairControl.exact_bottom_fails
#print axioms D13FactorPairControl.rejected_real_allocation
