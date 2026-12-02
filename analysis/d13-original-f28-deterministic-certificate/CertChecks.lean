import InverseData

namespace D13TopCert

set_option maxRecDepth 8000
set_option maxHeartbeats 2200000

theorem checked_archived_chain : checkChain top rows inverseRows leaf = true := by
  decide +kernel

def changedFirst : Row :=
  let head := rows[0]'(by decide +kernel)
  { head with a := (head.a+1)%head.n, b := (head.b+head.n-head.x)%head.n }

theorem changed_curve_keeps_point :
    changedFirst.y^2 % changedFirst.n =
      (changedFirst.x^3+changedFirst.a*changedFirst.x+changedFirst.b) % changedFirst.n := by
  decide +kernel

theorem changed_curve_rejected :
    checkChain top (changedFirst :: rows.drop 1) inverseRows leaf = false := by
  decide +kernel

theorem leaf_trial_division :
    ∀ d : Fin 449, 1 < d.val → ¬ d.val ∣ leaf := by decide +kernel

end D13TopCert
