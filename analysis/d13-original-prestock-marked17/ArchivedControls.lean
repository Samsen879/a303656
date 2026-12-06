import Marked17

namespace D13Eligibility

open D13Gaussian.Native

set_option maxRecDepth 7500
set_option maxHeartbeats 5000000

def savedK : Nat := originalN/controlE
def savedT : Nat := C*savedK-13*H*controlE
def savedL2 : Nat := sigma-savedT*savedT
def savedM2 : Nat := upperSigma-savedT*savedT

def squareRead (p r : Nat) : Bool :=
  (List.range p).any (fun x => (x*x)%p == r)

private theorem square_read_of_square {p : Nat} (hp : 0<p) (x : Nat) :
    squareRead p ((x*x)%p)=true :=
  List.any_eq_true.mpr
    ⟨x%p,List.mem_range.mpr (Nat.mod_lt _ hp),beq_iff_eq.mpr (Nat.mul_mod x x p).symm⟩

/-- A literal qp3 divisor, not a phase-only address. Its original
sign is 17 and its partial local tests genuinely pass. -/
theorem archived_mixed_passes_local_pair :
    eLower≤controlE ∧ controlE≤upper ∧ controlE=F*controlU ∧ controlE%96=17 ∧
    controlE*savedK=originalN ∧ 0<savedT ∧ 0<savedL2 ∧ savedL2<savedM2 ∧
    savedT+13*H*controlE=C*savedK ∧ prestockGate17 controlE ∧
    squareRead 17 (savedL2%17)=true ∧ squareRead 17 (savedM2%17)=true ∧
    squareRead 19 (savedL2%19)=true ∧ squareRead 19 (savedM2%19)=true := by
  unfold prestockGate17
  decide +kernel

theorem archived_mixed_mod23 :
    savedL2%23=11 ∧ savedM2%23=21 ∧
      squareRead 23 11=false ∧ squareRead 23 21=false := by
  decide +kernel

theorem archived_mixed_exact_squares_fail :
    (¬ ∃ L, L*L=savedL2) ∧ (¬ ∃ M, M*M=savedM2) := by
  have ⟨hl,hm,hnl,hnm⟩ := archived_mixed_mod23
  constructor
  · rintro ⟨L,hL⟩
    have h := square_read_of_square (by decide : 0<23) L
    rw [hL,hl,hnl] at h
    contradiction
  · rintro ⟨M,hM⟩
    have h := square_read_of_square (by decide : 0<23) M
    rw [hM,hm,hnm] at h
    contradiction

/-- A positive mark would contribute a known-stock factor to the raw
allocation gcd if it were realized by a genuine exponent. -/
theorem seventeen_mark_divides_allocation_gcd {e : Nat} (mark : 17∣e) :
    17 ∣ e.gcd (topBlock*knownP) :=
  Nat.dvd_gcd mark (Nat.dvd_mul_left_of_dvd native_mark_constants.2.2.2.2.2.2.2.2.2 topBlock)

end D13Eligibility
