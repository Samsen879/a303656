import FiniteStock
import NativeF34Data
import StockDigitData
import Native74593StockData

namespace Native74593Stock

open FiniteStock JointReceiverCut ReceiverReconstruction
open Native74593StockData
open NativeF34Data (A S B g U N F G L0 L1)

set_option maxHeartbeats 18000000
set_option maxRecDepth 16000
set_option exponentiation.threshold 100000

def E : Int := denominator*74593
def chart : Chart where
  receiver := ⟨A,S,B,g,U⟩
  rootsWindow := ⟨L0,L1⟩
  precision := 11
  scale := E
  numerator := N
  quotient := N/E
  traceUnit := g
  traceSlope := 13*(F*G)*E
  eLo := Native74593StockData.eLo
  eHi := Native74593StockData.eHi
  tileLo := Native74593StockData.tileLo
  tileHi := Native74593StockData.tileHi
  residue := uLo
  stride := Native74593StockData.stride
  phaseMod := 32
  phase := 17
  stock := StockDigitData.owner31
  factor := id

def rows : List Row := addressInverses.map (fun p => ⟨p.1,p.2⟩)

theorem source_parameters :
    E = 3297551817205434464719952558617441 ∧
    U%4294967296 = 1694572635 ∧ N = E*(N/E) ∧ S = g*(F*G)*N ∧ 0 < E ∧
    E*(uLo-stride) < eLo ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ eHi < E*(uHi+stride) ∧
    E*uLo%32 = 17 ∧ tileLo = uLo+6*stride ∧ tileHi = uLo+9*stride ∧
    uLo ≤ tileLo ∧ tileLo ≤ tileHi ∧ tileHi ≤ uHi := by
  unfold E
  decide

def SignedTile (u : Int) : Prop :=
  tileLo ≤ u ∧ u ≤ tileHi ∧ stride ∣ u-uLo

theorem original_tile_domain {u : Int} (h : SignedTile u) : Domain chart u := by
  obtain ⟨_,_,_,_,hE,_,hlo,hhi,_,hphase,_,_,h1,_,h2⟩ := source_parameters
  have hd : (32:Int) ∣ u-uLo := Int.dvd_trans (by decide : (32:Int) ∣ stride) h.2.2
  have hu : u%32 = uLo%32 := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.dvd_iff_emod_eq_zero.mp hd)
  have hp : E*u%32 = 17 := by
    rw [Int.mul_emod E u,hu,← Int.mul_emod,hphase]
  have he1 := Int.mul_le_mul_of_nonneg_left (Int.le_trans h1 h.1) (Int.le_of_lt hE)
  have he2 := Int.mul_le_mul_of_nonneg_left (Int.le_trans h.2.1 h2) (Int.le_of_lt hE)
  exact ⟨⟨h.1,h.2.1⟩,⟨Int.le_trans hlo he1,Int.le_trans he2 hhi⟩,h.2.2,hp⟩

theorem both_physical_cuts {u k : Int} (h : SignedTile u)
    (hk : 0 ≤ k) (hQ : (E*u)*k = N) :
    (E*tileLo ≤ E*u ∧ E*u ≤ E*tileHi) ∧
      -((-N)/(E*tileHi)) ≤ k ∧ k ≤ N/(E*tileLo) := by
  have hE := Int.le_of_lt source_parameters.2.2.2.2.1
  have ha := Int.mul_le_mul_of_nonneg_left h.1 hE
  have hb := Int.mul_le_mul_of_nonneg_left h.2.1 hE
  exact ⟨⟨ha,hb⟩,quotient_window (by decide) hk ha hb hQ⟩

theorem tile_complete :
    points chart = addressInverses.map Prod.fst ∧ (points chart).length = 4 := by decide

theorem screen_controls :
    rows.map (keep chart) = [true,false,true,true] ∧ factors chart rows = retained ∧
    Int.gcd tileHi (modulus chart) = 11 := by decide

theorem surviving_signed_root_pair :
    (64,168) ∈ shortlist 11 (project 11 chart.receiver
      (trace chart tileLo (projectedK chart ⟨tileLo,119⟩))) := by decide

theorem authentic_certificate :
    modProduct chart.stock retained = receipt ∧
      Int.gcd receipt chart.stock = 1 ∧ verify chart rows receipt = true := by decide

theorem passing_projection_fails_stock : ¬ tileLo ∣ StockDigitData.owner31 :=
  retained_factor_excluded (r := ⟨tileLo,119⟩)
    authentic_certificate.2.2 (by decide) (by decide) (by decide)

def duplicateRows : List Row := rows.take 2 ++ rows.take 1 ++ rows.drop 3
def omittedRows : List Row := rows.dropLast

/-- The duplicate and omission have valid recomputed unit folds. Coverage
must fail independently of the stock-product check. -/
theorem inventory_mutations :
    let dr := modProduct chart.stock (factors chart duplicateRows)
    let mr := modProduct chart.stock (factors chart omittedRows)
    duplicateRows.length = rows.length ∧
    checkProduct chart.stock (factors chart duplicateRows) dr = true ∧
    verify chart duplicateRows dr = false ∧
    checkProduct chart.stock (factors chart omittedRows) mr = true ∧
    verify chart omittedRows mr = false := by decide

/-- An injected factor from the true stock fails the unit test even
when its residue receipt is correct. -/
theorem genuine_nonunit_control :
    modProduct chart.stock [chart.stock] = 0 ∧
    checkProduct chart.stock [chart.stock] 0 = false := by decide

theorem checked_singleton_exclusion {u k L M : Int} (h : SignedTile u)
    (hQ : (E*u)*k = N)
    (hR : ReceiverRoots chart.receiver ⟨L0,L1⟩ (trace chart u k) L M) :
    ¬ u ∣ StockDigitData.owner31 := by
  have hl : 1 < u := Int.lt_of_lt_of_le (by decide : (1:Int) < tileLo) h.1
  exact verified_excludes authentic_certificate.2.2 (original_tile_domain h) hQ hR hl

end Native74593Stock

#print axioms Native74593Stock.source_parameters
#print axioms Native74593Stock.original_tile_domain
#print axioms Native74593Stock.both_physical_cuts
#print axioms Native74593Stock.tile_complete
#print axioms Native74593Stock.screen_controls
#print axioms Native74593Stock.surviving_signed_root_pair
#print axioms Native74593Stock.authentic_certificate
#print axioms Native74593Stock.inventory_mutations
#print axioms Native74593Stock.genuine_nonunit_control
#print axioms Native74593Stock.checked_singleton_exclusion
#print axioms Native74593Stock.passing_projection_fails_stock
