import ReceiverTable

namespace Controls3048

open ReceiverTable

/- Projected control constants from #3048, head
2464998aead03bf2b920cac90b03c771af8e0e91, receipt.json SHA-256
8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac. -/

def receiver43 : Receiver := ⟨24, 1, 42, 29⟩
def allowed43 : List Int := [3, 4, 5, 6, 8, 16, 20, 21, 22, 23, 27, 35, 37, 38, 39, 40]
def commonF : Int := 44207255603145529268429377537
def goodE : Int := 6561108254852050017432482925908929
def wrongE : Int := 27997029667794904577576814376090081
def u : Int := 922479390343951907914753
def projectedE : Int := 6052487142916589342622204281483847075181041891801573529537
def eLo : Int := 6052340913597920775225260228174851431103096879347420921089
def eHi : Int := 6182504721181719864649965336131991909024182184542026695705

/-- The quotient remainder is the archived observation for this projected address. -/
def recordedRemainder : Int := 1271843208732919648139162727377133257371911330240496846302

def directPair (e i : Int) : Int × Int :=
  ((radicand receiver43.lower (tableTrace receiver43 e i)) % 43,
   (radicand receiver43.upper (tableTrace receiver43 e i)) % 43)

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

theorem exact43_table : eTable 43 receiver43 = allowed43 ∧ allowed43.length = 16 := by
  decide +kernel

theorem native_coordinates :
    goodE = commonF*148417 ∧ wrongE = commonF*633313 ∧
    projectedE = goodE*u ∧ eLo ≤ projectedE ∧ projectedE ≤ eHi ∧
    u%43 = 42 ∧ goodE%43 = 37 ∧ wrongE%43 = 30 ∧
    (goodE*u)%43 = 6 ∧ (wrongE*u)%43 = 13 ∧
    0 < recordedRemainder ∧ recordedRemainder < projectedE := by
  decide +kernel

theorem good_vs_wrong :
    Inverse 43 (goodE*u) 36 ∧ Inverse 43 (wrongE*u) 10 ∧
    directPair (goodE*u) 36 = (38,25) ∧ directPair (wrongE*u) 10 = (27,14) ∧
    u%43 ∈ pullbackTable 43 goodE (eTable 43 receiver43) ∧
    u%43 ∉ pullbackTable 43 wrongE (eTable 43 receiver43) := by
  rw [exact43_table.1]
  decide +kernel

/-- The actual archived (693617,1) control has valuation exactly one at 17.
Its separate nonunit square calculation belongs to the source replay. -/
def depthOneE : Int := 30662904009686992574580179559081329
def depthOneU : Int := 197388670736701768057361

theorem native_nonunit :
    depthOneE = commonF*693617 ∧ (depthOneE*depthOneU)%17 = 0 ∧
    (depthOneE*depthOneU)%(17*17) ≠ 0 ∧
    ¬ ∃ i : Int, Inverse 17 (depthOneE*depthOneU) i := by
  exact ⟨by decide, by decide, by decide, no_inverse_of_zero (by decide) (by decide)⟩

/-- A nonzero nonunit can make both cleared squares pass. Here N=6=e*k
with e=3 and k=2, the trace is zero, and 2 is nonsquare modulo 9. -/
theorem nonunit_clearing_counterexample :
    (6 : Int) = 3*2 ∧ clearedGate 9 ⟨0,0,2,0⟩ 3 ∧
    ¬ SquareMod 9 (radicand 2 0) ∧ ¬ ∃ i : Int, Inverse 9 3 i := by
  refine ⟨by decide, ⟨?_, ?_⟩, ?_, ?_⟩
  · exact (squareCheck_spec (by decide : 0 < 9)).mp (by decide +kernel)
  · exact (squareCheck_spec (by decide : 0 < 9)).mp (by decide +kernel)
  · intro h
    have ht := (squareCheck_spec (p := 9) (by decide)).mpr h
    simp only [show squareCheck 9 (radicand 2 0) = false by decide +kernel] at ht
    contradiction
  · intro h
    have ht := (unitCheck_spec (p := 9) (by decide)).mpr h
    simp only [show unitCheck 9 3 = false by decide +kernel] at ht
    contradiction

end Controls3048

#print axioms ReceiverTable.quotient_congr
#print axioms ReceiverTable.actual_squares_direct
#print axioms ReceiverTable.actual_cleared_trace
#print axioms ReceiverTable.square_scale_unit_iff
#print axioms ReceiverTable.cleared_radicand_congr
#print axioms ReceiverTable.cleared_iff_direct
#print axioms ReceiverTable.accepts_iff_unit_and_cleared
#print axioms ReceiverTable.accepts_congr
#print axioms ReceiverTable.inverse_mul
#print axioms ReceiverTable.no_inverse_of_zero
#print axioms ReceiverTable.unitCheck_spec
#print axioms ReceiverTable.squareCheck_spec
#print axioms ReceiverTable.eTable_lookup
#print axioms ReceiverTable.pullback_lookup
#print axioms ReceiverTable.actual_squares_pullback
#print axioms Controls3048.exact43_table
#print axioms Controls3048.native_coordinates
#print axioms Controls3048.good_vs_wrong
#print axioms Controls3048.native_nonunit
#print axioms Controls3048.nonunit_clearing_counterexample
