import NativeDepth

namespace D13AllDepth

open D13Eligibility

def signed_trace (a : Int) : Int := (markTwoBias : Int)-(markTwoCoeff : Int)*a*a

def signed_lower (a : Int) : Int := (sigma : Int)*a*a-signed_trace a*signed_trace a

def secant_coefficient (a b : Int) : Int :=
  (a+b)*((sigma : Int)+2*(markTwoBias : Int)*(markTwoCoeff : Int)-
    (markTwoCoeff : Int)*(markTwoCoeff : Int)*(a*a+b*b))

/-- The native lower polynomial has a unit secant factor on each
singular residue disc. This identity supplies the root-distance rule. -/
theorem lower_secant_identity (a b : Int) :
    signed_lower a-signed_lower b=(a-b)*secant_coefficient a b := by
  unfold signed_lower signed_trace secant_coefficient
  grind

private theorem cast_complement {q : Nat} (u v : Nat) (hq : 0<q) :
    (complement q u v : Int)=((u : Int)-(v : Int))%(q : Int) := by
  have hv : v%q≤u%q+q := by have h := Nat.mod_lt v hq; omega
  unfold complement
  rw [Int.natCast_emod,Int.natCast_sub hv,Int.natCast_add,Int.natCast_emod,Int.natCast_emod]
  have he : (u : Int)%(q : Int)+(q : Int)-(v : Int)%(q : Int)=
      ((u : Int)%(q : Int)-(v : Int)%(q : Int))+(q : Int) := by omega
  rw [he,Int.add_emod_right,←Int.sub_emod]

/-- The one-variable signed polynomial is the same lower read used by
the all-depth local system. -/
theorem signed_lower_read {q : Nat} (hq : 0<q) (a : Nat) :
    (lowerRead q a : Int)=signed_lower (a : Int)%(q : Int) := by
  have hw : (traceRead q a : Int)=signed_trace (a : Int)%(q : Int) := by
    unfold traceRead
    rw [cast_complement _ _ hq]
    simp only [signed_trace,Int.natCast_mul]
  unfold lowerRead
  rw [cast_complement _ _ hq]
  simp only [Int.natCast_mul,hw,signed_lower]
  have hS := Int.mul_emod (signed_trace (a : Int)) (signed_trace (a : Int)) q
  rw [Int.sub_emod _ (((signed_trace (a : Int))%q)*((signed_trace (a : Int))%q)) q,
    ←hS,←Int.sub_emod]

/-- At the two singular first residues the secant coefficient is the
base residue itself, a nonzero unit modulo 17. -/
theorem singular_secant_residue {a b r : Int}
    (ha : a%17=r) (hb : b%17=r) (branch : r=3 ∨ r=14) :
    ((a+b)*((sigma : Int)+2*(markTwoBias : Int)*(markTwoCoeff : Int)-
      (markTwoCoeff : Int)*(markTwoCoeff : Int)*(a*a+b*b)))%17=r := by
  let K := (markTwoBias : Int)
  let B := (markTwoCoeff : Int)
  have hB : B%17=0 := by decide +kernel
  have hS : (sigma : Int)%17=9 := by decide +kernel
  have hKB : (2*K*B)%17=0 := by rw [Int.mul_emod _ B 17,hB,Int.mul_zero]; decide
  have hBB : (B*B*(a*a+b*b))%17=0 := by
    rw [Int.mul_emod (B*B) _ 17,Int.mul_emod B B 17,hB,Int.zero_mul,Int.zero_emod,Int.zero_mul]
    decide
  have inner : ((sigma : Int)+2*K*B-B*B*(a*a+b*b))%17=9 := by
    rw [Int.sub_emod,Int.add_emod,hS,hKB,hBB]
    decide
  change ((a+b)*((sigma : Int)+2*K*B-B*B*(a*a+b*b)))%17=r
  rw [Int.mul_emod _ _ 17,Int.add_emod a b 17,ha,hb,inner]
  rcases branch with rfl | rfl <;> decide

/-- One root digit of the native lower polynomial. This is a one-variable
Hensel step and does not choose an exact complementary divisor. -/
theorem singular_root_step {q b : Int} {r : Nat}
    (q17 : (17:Int)∣q) (base : b%17=(r:Int)) (branch : r=3 ∨ r=14)
    (root : signed_lower b % q=0) :
    ∃ j : Nat, j<17 ∧ (b+q*(j:Int))%17=(r:Int) ∧
      signed_lower (b+q*(j:Int))%(q*17)=0 := by
  obtain ⟨w,hw⟩ := Int.dvd_iff_emod_eq_zero.mpr root
  let digit := ((-w)%17).toNat
  have hdCast : (digit:Int)=(-w)%17 :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by decide))
  have hdLt : digit<17 := by
    have h := Int.emod_lt_of_pos (-w) (by decide : 0<(17:Int))
    omega
  have hu : r%17≠0 := by rcases branch with rfl | rfl <;> decide
  have hB : (r:Int)=3 ∨ (r:Int)=14 := by rcases branch with rfl | rfl <;> decide
  have hr : (r:Int)%17=(r:Int) := by rcases branch with rfl | rfl <;> decide
  obtain ⟨j,hj,hR⟩ := unit_digit hu hdLt
  let a := b+q*(j:Int)
  have hq : q%17=0 := Int.emod_eq_zero_of_dvd q17
  have ha : a%17=(r:Int) := by
    change (b+q*(j:Int))%17=(r:Int)
    rw [Int.add_emod,Int.mul_emod q (j:Int) 17,hq,Int.zero_mul,Int.zero_emod,
      Int.add_zero,Int.emod_emod,base]
  have hs : (secant_coefficient a b)%17=(r:Int) := singular_secant_residue ha base hB
  have hDigit : ((r:Int)*(j:Int))%17=(-w)%17 := by
    have h := congrArg Int.ofNat hR
    change ((r*j%17:Nat):Int)=(digit:Int) at h
    simpa only [Int.natCast_emod,Int.natCast_mul,hdCast] using h
  have hM : ((j:Int)*secant_coefficient a b)%17=(-w)%17 := by
    have hh := Int.mul_emod (j:Int) (r:Int) 17
    rw [hr,Int.mul_comm (j:Int) (r:Int),hDigit] at hh
    rw [Int.mul_emod,hs]
    exact hh.symm
  have h0 : (w+(j:Int)*secant_coefficient a b)%17=0 := by
    have h := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hM
    simpa only [Int.sub_neg,Int.add_comm] using h
  obtain ⟨z,hz⟩ := Int.dvd_iff_emod_eq_zero.mpr h0
  have hSec := lower_secant_identity a b
  have hDiff : a-b=q*(j:Int) := by dsimp [a]; omega
  rw [hDiff] at hSec
  have hP : signed_lower a=q*(w+(j:Int)*secant_coefficient a b) := by
    rw [Int.mul_add,←Int.mul_assoc q (j:Int),←hw]
    omega
  exact ⟨j,hj,ha,Int.emod_eq_zero_of_dvd ⟨z,by rw [hP,hz,Int.mul_assoc]⟩⟩

theorem singular_roots_every_depth {r : Nat} (branch : r=3 ∨ r=14) (d : Nat) :
    ∃ b : Int, b%17=(r:Int) ∧ signed_lower b % (17:Int)^(d+1)=0 := by
  induction d with
  | zero =>
    rcases branch with rfl | rfl
    · exact ⟨3,by decide +kernel,by decide +kernel⟩
    · exact ⟨14,by decide +kernel,by decide +kernel⟩
  | succ d ih =>
    obtain ⟨b,hb,hr⟩ := ih
    have hq : (17:Int) ∣ (17:Int)^(d+1) :=
      ⟨(17:Int)^d,by rw [Int.pow_succ,Int.mul_comm]⟩
    obtain ⟨j,_,ha,hroot⟩ := singular_root_step hq hb branch hr
    exact ⟨b+(17:Int)^(d+1)*(j:Int),ha,hroot⟩

/-- On either singular disc the polynomial preserves exact congruence
depth. In particular a root class at any positive depth is unique
within that disc. -/
theorem same_branch_congruence_iff {a b r : Int} (ha : a%17=r) (hb : b%17=r)
    (branch : r=3 ∨ r=14) {d : Nat} (depth : 0<d) :
    signed_lower a%(17:Int)^d=signed_lower b%(17:Int)^d ↔
      a%(17:Int)^d=b%(17:Int)^d := by
  let q := 17^d
  let c := secant_coefficient a b
  let s := (c%(q:Int)).toNat
  have hq : (q:Int)≠0 := by have h : 0<q := Nat.pow_pos (by decide); omega
  have hs : (s:Int)=c%(q:Int) := Int.toNat_of_nonneg (Int.emod_nonneg _ hq)
  have h17q : (17:Int)∣(q:Int) :=
    Int.natCast_dvd_natCast.mpr (Nat.pow_dvd_pow 17 (m:=1) (n:=d) depth)
  have hC : c%17=r := singular_secant_residue ha hb branch
  have hsUnit : s%17≠0 := by
    intro hz
    have h := congrArg Int.ofNat hz
    change ((s%17:Nat):Int)=0 at h
    rw [Int.natCast_emod,hs] at h
    change (c%(q:Int))%(17:Int)=0 at h
    rw [Int.emod_emod_of_dvd c h17q,hC] at h
    rcases branch with h3 | h14 <;> omega
  obtain ⟨inv,hInvNat⟩ := unit_inverse_every_depth hsUnit d
  have hInvCast := congrArg Int.ofNat hInvNat
  change (((s*inv)%q:Nat):Int)=((1%q:Nat):Int) at hInvCast
  simp only [Int.natCast_emod,Int.natCast_mul] at hInvCast
  have hInv : (c*(inv:Int))%(q:Int)=1%(q:Int) := by
    calc
      (c*(inv:Int))%(q:Int)=((c%(q:Int))*((inv:Int)%(q:Int)))%(q:Int) := Int.mul_emod _ _ _
      _ = (((s:Int)%(q:Int))*((inv:Int)%(q:Int)))%(q:Int) := by rw [hs,Int.emod_emod]
      _ = ((s:Int)*(inv:Int))%(q:Int) := (Int.mul_emod _ _ _).symm
      _ = 1%(q:Int) := hInvCast
  change signed_lower a%(q:Int)=signed_lower b%(q:Int) ↔ a%(q:Int)=b%(q:Int)
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero,Int.emod_eq_emod_iff_emod_sub_eq_zero,
    lower_secant_identity]
  constructor
  · intro h
    have h1 : ((a-b)*(c*(inv:Int)))%(q:Int)=0 := by
      rw [←Int.mul_assoc,Int.mul_emod,h,Int.zero_mul,Int.zero_emod]
    rw [Int.mul_emod,hInv,←Int.mul_emod,Int.mul_one] at h1
    exact h1
  · intro h
    rw [Int.mul_emod,h,Int.zero_mul,Int.zero_emod]

/-- Both native secant units are nonsquares. Their action on the
sixteen unit residues reverses the square test. -/
theorem singular_slope_switches_square {r u : Nat}
    (branch : r=3 ∨ r=14) (unit : u%17≠0) :
    square17 ((r*u)%17)= !(square17 (u%17)) := by
  have hTable : (List.range 17).all (fun x => decide (x≠0 →
      square17 ((3*x)%17)=(!square17 x) ∧
      square17 ((14*x)%17)=(!square17 x))) = true := by decide +kernel
  have h := of_decide_eq_true (List.all_eq_true.mp hTable _
    (List.mem_range.mpr (Nat.mod_lt u (by decide)))) unit
  rw [←Nat.mul_mod_mod r u 17]
  rcases branch with rfl | rfl
  · exact h.1
  · exact h.2

theorem lower_read_reduce {m q : Nat} (hm : 0<m) (hq : 0<q) (divisor : m∣q) (a : Nat) :
    (lowerRead q a)%m=lowerRead m a := by
  apply Int.natCast_inj.mp
  rw [Int.natCast_emod,signed_lower_read hq a,
    Int.emod_emod_of_dvd _ (Int.natCast_dvd_natCast.mpr divisor),signed_lower_read hm a]

/-- A visible even valuation and a square leading unit suffice at
every depth for the fixed exponent. All tests here remain local. -/
theorem every_local_depth_of_leading_read {a v u : Nat}
    (unit : a%17≠0) (small : u<17) (nz : u≠0) (even : v%2=0)
    (sq : square17 u=true) (seed : lowerRead (17^(v+1)) a=17^v*u)
    {d : Nat} (depth : 0<d) :
    LocalMarkTwo d a := by
  apply (native_mark_two_every_depth depth unit).mpr
  apply (square_gate_iff d _).mp
  by_cases hv : d≤v
  · have hm : 0<(17:Nat)^d := Nat.pow_pos (by decide)
    have hq : 0<(17:Nat)^(v+1) := Nat.pow_pos (by decide)
    have div : (17:Nat)^d∣17^(v+1) := Nat.pow_dvd_pow 17 (by omega)
    have h := lower_read_reduce hm hq div a
    rw [seed,Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (Nat.pow_dvd_pow 17 hv)
      (Nat.dvd_mul_right (17^v) u))] at h
    exact ⟨0,by rw [←h]⟩
  · let x := lowerRead (17^d) a
    let z := x/(17^(v+1))
    have hm : 0<(17:Nat)^(v+1) := Nat.pow_pos (by decide)
    have hq : 0<(17:Nat)^d := Nat.pow_pos (by decide)
    have div : (17:Nat)^(v+1)∣17^d := Nat.pow_dvd_pow 17 (by omega)
    have hx : x%17^(v+1)=17^v*u := (lower_read_reduce hm hq div a).trans seed
    have hf : x=17^v*(u+17*z) := by
      have h := (Nat.mod_add_div x (17^(v+1))).symm
      rw [hx,Nat.pow_succ] at h
      change x=17^v*u+(17^v*17)*z at h
      rw [Nat.mul_add,←Nat.mul_assoc]
      exact h
    have hUnit : (u+17*z)%17=u := by rw [Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt small]
    change SquareAt d x
    rw [hf,square_at_visible_valuation (by rwa [hUnit]) (by omega),hUnit]
    exact ⟨even,sq⟩

end D13AllDepth
