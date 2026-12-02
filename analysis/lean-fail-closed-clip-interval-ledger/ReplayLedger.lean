import LedgerControls

open ClipLedger ClipLedger.Controls

def main : IO Unit := do
  if !(wholeCertificate 16001 original full &&
      wholeCertificate 8472 prefixOriginal prefixReport &&
      !(wholeCertificate 16001 original prefixReport) &&
      !(wholeCertificate 16001 prefixOriginal prefixReport) &&
      checkCoverage 16001 stretched &&
      !(wholeCertificate 16001 original stretched) &&
      !(checkCoverage 16001 overlap) && !(checkCoverage 16001 gap) &&
      checkCoverage 2 duplicateKey && !(wholeCertificate 2 duplicateKey duplicateKey)) then
    throw (IO.userError "D13 clip ledger replay failed")
  IO.println "Three-plan, four-clip ledger covers [0,16001)."
  IO.println "Two-plan prefix covers [0,8472) and fails whole coverage at 16001."
  IO.println "Stretching one clip hides a geometric omission but fails manifest matching."
  IO.println "Gap, overlap, and duplicate-key countercontrols rejected."
