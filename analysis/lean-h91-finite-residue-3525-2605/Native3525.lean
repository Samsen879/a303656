import FiniteResidue

namespace Native3525
open FiniteResidue

def gamma : Pair := (39480499,2496966)
def frozenE : Nat := 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
def frozenS : Nat := 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

theorem pell_readouts :
    redact 23 gamma = (10,17) ∧
    pell 23 250 gamma 8 = (11,11) ∧
    pell 23 250 gamma 12 = (22,0) ∧
    pell 23 250 gamma 24 = (1,0) := by decide

theorem exact_period :
    pell 23 250 gamma 24 = pell 23 250 gamma 0 ∧
    ∀ k : Nat, 0 < k → k < 24 → pell 23 250 gamma k ≠ pell 23 250 gamma 0 := by
  refine ⟨by decide, ?_⟩
  intro k hpos hlt
  exact noEarlierReturn_sound (by decide : noEarlierReturn 23 250 24 gamma = true) hlt hpos

theorem frozen_E_S_mod24 : frozenE % 24 = 0 ∧ frozenS % 24 = 0 := by decide

theorem frozen_reduces (t : Nat) :
    redact 23 (exactPower 250 gamma (frozenE + frozenS*t)) = (1,0) := by
  have hmod : (frozenE + frozenS*t) % 24 = 0 := by
    rw [Nat.add_mod frozenE (frozenS*t) 24, Nat.mul_mod frozenS t 24,
      frozen_E_S_mod24.1, frozen_E_S_mod24.2]
    simp
  obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero hmod
  rw [← pell_reduces, hk]
  exact period_multiple exact_period.1 k

def c23 : Int := (85*19) % 23
def den23 : Int := (2*c23+1+c23*c23) % 23
def s23 : Int := ((2*(1+c23*c23)+4*c23)*16) % 23
def parameterD23 : Int := (1-c23*s23+c23*c23) % 23
def cubicDen23 : Int := (s23*s23*s23-2*s23) % 23
def a23 : Int := ((s23-2*c23)*13*6) % 23
def b23 : Int := (a23*(s23*s23-1)-(1-c23*c23)*13) % 23

theorem specialization :
    (86*19 : Int)%23 = 1 ∧
    (den23*16)%23 = 1 ∧ (parameterD23*13)%23 = 1 ∧
    (cubicDen23*6)%23 = 1 ∧ (a23*15)%23 = 1 ∧
    (c23,den23,s23,parameterD23,cubicDen23,a23,b23) = (5,13,2,16,4,20,4) ∧
    (-4*b23*15)%23 = 13 ∧ (-2*15*15 : Int)%23 = 10 := by decide

theorem quartic_place_residue :
    eval 2 [1,356,49286,356,1] % 23 = 0 ∧
    eval 2 (derivative [1,356,49286,356,1]) % 23 = 2 := by decide

def f : Poly := [10,13,0,1]
def frobenius : Poly := [0,-1] ++ List.replicate 21 0 ++ [1]
def rem23 : Poly := [12,5,12]
def quot23 : Poly := [8,12,20,10,18,16,15,4,7,17,12,9,5,13,19,7,8,13,10,0,1]

theorem remainder_checked : congruent 23 frobenius (add (mul quot23 f) rem23) = true := by decide

theorem bezout_checked :
    congruent 23 (add (mul [-9,-1] f) (mul [-2,-2,2] rem23)) [1] = true := by decide

theorem root_free_certificate : rootFree 23 f = true := by decide

theorem root_free (x : Int) : eval x f % 23 ≠ 0 :=
  rootFree_integer root_free_certificate (by decide) x

theorem frobenius_vanishes_certificate : vanishesEverywhere 23 frobenius = true := by decide

/-- The checked Bezout identity proves the veto for any point with the Fermat residue. -/
theorem bezout_excludes {x : Int} (hf : eval x frobenius % 23 = 0) :
    eval x f % 23 ≠ 0 :=
  bezoutVeto remainder_checked bezout_checked hf (by decide)

theorem bezout_excludes_canonical {x : Nat} (hx : x < 23) :
    eval (Int.ofNat x) f % 23 ≠ 0 :=
  bezout_excludes (vanishesEverywhere_sound frobenius_vanishes_certificate hx)

theorem altered_bezout_rejected :
    congruent 23 (add (mul [-9,-1] [9,13,0,1]) (mul [-2,-2,2] rem23)) [1] = false := by decide

theorem altered_cubic_root : rootWitness 23 [9,13,0,1] 1 = true := by decide
theorem altered_cubic_rejected : rootFree 23 [9,13,0,1] = false := by decide

-- Independent native transfer: #2605's marked upper radicand is 6 mod 11.
def eta2605 : Pair := (19,6)

theorem marked_2605_clock :
    exactPower 10 (3,1) 2 = eta2605 ∧
    pell 11 10 eta2605 12 = (1,0) ∧
    noEarlierReturn 11 10 12 eta2605 = true ∧
    ((List.range 12).filter (fun n => (pell 11 10 eta2605 n).1 == 0)) = [3,9] := by decide

theorem marked_2605_residue : congruent 11 [-16,0,11] [6] = true := by decide

theorem marked_2605_source_readout (a b d u : Int)
    (hd : d = a*a - 250*(b*b)) (ha : a%11 = 0) (hd1 : d%11 = 1) :
    (11*(u*u) + 2*(100*(b*b)+18*d)*u - 16*(d*d))%11 = 6 := by
  have hH : (100*(b*b)+18*d)%11 = 0 := by
    have heq : 100*(b*b)+18*d = 18*(a*a)-4400*(b*b) := by
      rw [hd, Int.mul_sub]
      have hmul : 18 * (250 * (b*b)) = 4500 * (b*b) := by
        rw [← Int.mul_assoc]
        rfl
      rw [hmul]
      omega
    rw [heq, Int.sub_emod, Int.mul_emod 18 (a*a) 11,
      Int.mul_emod a a 11, Int.mul_emod 4400 (b*b) 11, ha]
    simp
  rw [Int.sub_emod, Int.add_emod (11*(u*u)) (2*(100*(b*b)+18*d)*u) 11,
      Int.mul_emod (2*(100*(b*b)+18*d)) u 11,
      Int.mul_emod 2 (100*(b*b)+18*d) 11,
      Int.mul_emod 16 (d*d) 11, Int.mul_emod d d 11, hH, hd1]
  simp

theorem marked_2605_squared_root_gate : rootFree 11 [-6,0,1] = true := by decide

theorem marked_2605_no_root (x : Int) :
    eval x [-6,0,1] % 11 ≠ 0 :=
  rootFree_integer marked_2605_squared_root_gate (by decide) x

theorem marked_2605_mutation_rejected : rootFree 11 [-5,0,1] = false := by decide
theorem marked_2605_mutant_root : rootWitness 11 [-5,0,1] 4 = true := by decide

#eval (pell 23 250 gamma 8, pell 23 250 gamma 12, pell 23 250 gamma 24)
#eval (rootFree 23 f, rootFree 23 [9,13,0,1], rootWitness 23 [9,13,0,1] 1)
#eval (rootFree 11 [-6,0,1], rootFree 11 [-5,0,1], rootWitness 11 [-5,0,1] 4)

#print axioms FiniteResidue.pell_reduces
#print axioms FiniteResidue.congruent_sound
#print axioms FiniteResidue.bezoutVeto
#print axioms FiniteResidue.rootFree_sound
#print axioms FiniteResidue.rootWitness_sound
#print axioms FiniteResidue.rootFree_integer
#print axioms Native3525.exact_period
#print axioms Native3525.frozen_reduces
#print axioms Native3525.specialization
#print axioms Native3525.quartic_place_residue
#print axioms Native3525.remainder_checked
#print axioms Native3525.bezout_checked
#print axioms Native3525.root_free
#print axioms Native3525.bezout_excludes_canonical
#print axioms Native3525.altered_bezout_rejected
#print axioms Native3525.altered_cubic_root
#print axioms Native3525.altered_cubic_rejected
#print axioms Native3525.marked_2605_clock
#print axioms Native3525.marked_2605_residue
#print axioms Native3525.marked_2605_source_readout
#print axioms Native3525.marked_2605_no_root
#print axioms Native3525.marked_2605_mutation_rejected
#print axioms Native3525.marked_2605_mutant_root

end Native3525
