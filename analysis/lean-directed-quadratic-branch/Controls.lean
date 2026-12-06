import Envelope

namespace QuadraticCert.Controls

def candidate : Point := ⟨1, -1⟩

def favorablePoint : Point := ⟨2, -1⟩

def good : Quadratic := ⟨3, 2, -2, ⟨2, 1, 2⟩⟩

/-- At the candidate plus (u,v), this branch has value 6 + u² - 4v². -/
def indefinite : Quadratic := ⟨3, -2, -8, ⟨-1, 0, 4⟩⟩

def directedScore : Point → Rat := envelope indefinite [good]

theorem valid_certificate : checkCandidate indefinite [good] good candidate = true := by
  decide +kernel

theorem global_maximum (p : Point) : directedScore p ≤ 5 := by
  have hx := maximize_envelope_of_check indefinite [good] good candidate valid_certificate p
  have hv : directedScore candidate = 5 := by decide +kernel
  change directedScore p ≤ directedScore candidate at hx
  rwa [hv] at hx

theorem maximum_attained : directedScore candidate = 5 := by
  decide +kernel

def midpoint (u v : Point) : Point := ⟨(u.x + v.x) / 2, (u.y + v.y) / 2⟩

def leftPoint : Point := ⟨0, 2⟩
def rightPoint : Point := ⟨2, 2⟩

theorem nonconcave_envelope :
    indefinite.form.eval ⟨1, 0⟩ < 0 ∧ 0 < indefinite.form.eval ⟨0, 1⟩ ∧
    directedScore leftPoint = -29 ∧ directedScore rightPoint = -29 ∧
    directedScore (midpoint leftPoint rightPoint) = -30 ∧
    directedScore (midpoint leftPoint rightPoint) <
      (directedScore leftPoint + directedScore rightPoint) / 2 := by
  decide +kernel

/-- The affine cut meets the good branch below its peak. -/
def affineCut : Quadratic := ⟨2, 1, 0, ⟨0, 0, 0⟩⟩

theorem broken_contact :
    good ∈ good :: [affineCut] ∧ good.checkCenter candidate = true ∧ good.form.checkPSD = true ∧
    envelope good [affineCut] candidate < good.eval candidate ∧
    checkCandidate good [affineCut] good candidate = false ∧
    envelope good [affineCut] candidate < envelope good [affineCut] ⟨3 / 2, -1⟩ := by
  decide +kernel

theorem broken_psd :
    indefinite ∈ [indefinite] ∧ indefinite.checkCenter candidate = true ∧
    envelope indefinite [] candidate = indefinite.eval candidate ∧
    indefinite.form.checkPSD = false ∧
    checkCandidate indefinite [] indefinite candidate = false ∧
    envelope indefinite [] candidate < envelope indefinite [] favorablePoint := by
  decide +kernel

theorem broken_center :
    good ∈ [good] ∧ good.form.checkPSD = true ∧
    envelope good [] favorablePoint = good.eval favorablePoint ∧
    good.checkCenter favorablePoint = false ∧
    checkCandidate good [] good favorablePoint = false ∧
    envelope good [] favorablePoint < envelope good [] candidate := by
  decide +kernel

/-- The chosen branch has the right value at the center but is absent from this envelope. -/
def unsupported : Quadratic := { indefinite with constant := 2 }

theorem broken_upper_branch :
    good ∉ [unsupported] ∧ good.checkCenter candidate = true ∧ good.form.checkPSD = true ∧
    envelope unsupported [] candidate = good.eval candidate ∧
    checkCandidate unsupported [] good candidate = false ∧
    good.eval favorablePoint < envelope unsupported [] favorablePoint ∧
    envelope unsupported [] candidate < envelope unsupported [] favorablePoint := by
  decide +kernel

def flat : Quadratic := ⟨4, 0, 0, ⟨0, 0, 1⟩⟩
def flatCenter : Point := ⟨7, 0⟩

theorem degenerate_valid : checkCandidate flat [] flat flatCenter = true := by
  decide +kernel

theorem degenerate_max (p : Point) : envelope flat [] p ≤ 4 := by
  have hx := maximize_envelope_of_check flat [] flat flatCenter degenerate_valid p
  have hv : envelope flat [] flatCenter = 4 := by decide +kernel
  rwa [hv] at hx

theorem boundary_forms :
    (⟨1, 1, 1⟩ : Form).checkPSD = true ∧
    (⟨1, 2, 1⟩ : Form).checkPSD = false ∧
    (⟨0, 1, 0⟩ : Form).checkPSD = false ∧
    envelope flat [] ⟨-3, 0⟩ = envelope flat [] flatCenter := by
  decide +kernel

end QuadraticCert.Controls
