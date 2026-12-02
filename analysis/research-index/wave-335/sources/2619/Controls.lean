import H91
import Inert

open MovingOffset

namespace Controls

abbrev wControl : Int := 1995589395946
abbrev yControl : Int := 6360495053733130
abbrev aControl : Int := 7969
abbrev bControl : Int := 504

example :
    h91D aControl bControl = 31^2 ∧
    aControl % 31 = (8*bControl) % 31 ∧ Int.gcd aControl bControl = 1 := by decide +kernel

example : h91V (h91D aControl bControl) bControl = 1765775^2 + 1828454^2 := by decide +kernel
example : check (h91 aControl bControl) (.integral wControl yControl) = true := by decide +kernel
example :
    check (h91 aControl bControl) (.norm 21095375574144200 yControl) = true := by decide +kernel
example :
    decoded (h91 aControl bControl) (.norm 21095375574144200 yControl) =
      ((wControl : Rat), (yControl : Rat)) := by decide +kernel
example : check (h91 aControl bControl) (.integral wControl (yControl+1)) = false := by decide +kernel

private def synthetic : Conic := ⟨-2, 1, 15/8, 3/2, -3⟩
example : synthetic.target = 19/4 := by decide +kernel
example : check synthetic (.norm (1/2) (3/2)) = true := by decide +kernel
example : decoded synthetic (.norm (1/2) (3/2)) = ((5/12 : Rat), (3/2 : Rat)) := by decide +kernel

private def fixed : Conic := ⟨11, 0, 1, 0, 0⟩
example : Norm fixed.A fixed.target 0 1 := by unfold Norm; decide +kernel
example : check fixed (.norm 0 1) = false ∧ check fixed (.offset (-7/3) 1) = true := by decide +kernel

private def zeroTarget : Conic := ⟨2, 0, 0, 1, 3⟩
example : check zeroTarget (.norm 0 0) = true ∧
    decoded zeroTarget (.norm 0 0) = ((-1/3 : Rat), 0) := by decide +kernel

private def linearInput : Conic := ⟨0, 3, 1, 4, 2⟩
example : linearInput.linearOffset 7 = 2 ∧
    check linearInput (.offset 2 7) = true ∧ check linearInput (.norm 3 7) = false := by decide +kernel

private def pellMul (m : Nat) (v w : Nat × Nat) : Nat × Nat :=
  ((v.1*w.1+10*v.2*w.2)%m, (v.1*w.2+v.2*w.1)%m)

private def pellPow (m : Nat) (base : Nat × Nat) (n : Nat) : Nat × Nat :=
  if h : n = 0 then (1 % m, 0)
  else
    let half := pellPow m base (n/2)
    let square := pellMul m half half
    if n % 2 = 0 then square else pellMul m base square
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by decide)

private def fixtureResidues (m : Nat) (j n : Nat) : Nat × Nat :=
  let (a, b5) := pellMul (5*m)
    (pellPow (5*m) (7969,2520) j) (pellPow (5*m) (39480499,12484830) n)
  (a % m, b5 / 5)

-- n = 35100037 + L*(t0 + D*T), with L, D, t0 and T from #2605's pinned replay.
private def nFixture : Nat :=
  2329040355409204099433518584219344478252484091607242909930705967710614853040894970738641209076354155010945752995223153365530171918692980356125166172021833205226434967430829534771306713727317406499918513681751186693694734379580611529175543907415985787742345168603613695221896609144499286738644344499437231881428012979786844165289252979107012388788892722287089387071705801792068658955432867421754305011074822659932347656334857436063212300037

abbrev p : Nat := 1954987
abbrev pSquared : Int := 3821974170169

-- Only the large closed computations below use Lean's native evaluator.
theorem fixture_controls :
    fixtureResidues 121 100 nFixture = (88,13) ∧
    fixtureResidues (p*p) 100 nFixture = (752320022450,1193897285927) := by native_decide

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
theorem prime_fixture : PrimeByDivisors p := by
  apply primeOfTrial p 1399 (by decide) (by decide)
  decide +kernel

theorem residue_fixture : residueBlock p 11 0 21 = true := by native_decide

theorem norm_target_val_one (a b : Int) (ha : a % pSquared = 752320022450)
    (hb : b % pSquared = 1193897285927) :
    h91V (h91D a b) b % pSquared = 777518 * (p : Int) := by
  rw [h91V_mod, ha, hb]
  decide

theorem actualInertRejected (a b : Int) (ha : a % pSquared = 752320022450)
    (hb : b % pSquared = 1193897285927) :
    ¬ ∃ w y, Ordinate (h91 a b) w y := by
  let V := h91V (h91D a b) b
  have hmod : V % pSquared = 777518 * (p : Int) := norm_target_val_one a b ha hb
  have hv : (p : Int) ∣ V := by
    have hp : (p : Int) ∣ pSquared := by decide
    have hm : (p : Int) ∣ V % pSquared := by rw [hmod]; simp
    have hd := Int.dvd_trans hp (Int.dvd_self_sub_emod (x := V) (m := pSquared))
    have hsum := Int.dvd_add hd hm
    rwa [Int.sub_add_cancel] at hsum
  have hExact : ¬ (p : Int)^2 ∣ V := by
    intro hd
    have hz := Int.emod_eq_zero_of_dvd hd
    change V % pSquared = 0 at hz
    rw [hmod] at hz
    exact (by decide : 777518 * (p : Int) ≠ 0) hz
  have veto := rejectInert p (by decide) 11 V prime_fixture
    (noRootOfBlock p 11 (by decide) 21 (by decide) residue_fixture) hv hExact
  rintro ⟨w,y,h⟩
  exact veto ⟨_, _, h91_forward a b h⟩

theorem marked11Rejected (a b : Int) (ha : a % 121 = 88) (hb : b % 121 = 13) :
    ¬ ∃ w y, Ordinate (h91 a b) w y := by
  have hmod : h91V (h91D a b) b % 121 = 55 := by rw [h91V_mod, ha, hb]; decide
  have veto := rejectRamified11 _ hmod
  rintro ⟨w,y,h⟩
  exact veto ⟨_, _, h91_forward a b h⟩

#print axioms MovingOffset.exists_iff_norm
#print axioms MovingOffset.check_sound
#print axioms MovingOffset.rejectInert
#print axioms Controls.marked11Rejected
#print axioms Controls.actualInertRejected
#print axioms Controls.fixture_controls

end Controls
