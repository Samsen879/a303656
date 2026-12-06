import TwoForbidden
import PellPair

namespace NativeClocks

open TwoForbidden PellPair

def coords (j : Nat) : Pair :=
  let x := power step j
  (x.1 + 3*x.2, x.1 + 5*x.2)

theorem coords_zero : coords 0 = (1, 1) := by decide

theorem coords_step (j : Nat) :
    coords (j+1) =
      (4*(coords j).1+3*(coords j).2, 5*(coords j).1+4*(coords j).2) := by
  apply Prod.ext <;> simp only [coords, power, step, mul] <;> grind

theorem native_height (j : Nat) :
    70*(coords j).1^2+4 = 42*(coords j).2^2+32 := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [coords_step]
    change 70 * (4*(coords j).1+3*(coords j).2)^2 + 4 =
      42 * (5*(coords j).1+4*(coords j).2)^2 + 32
    grind

theorem native_readout (s : Int) (j : Nat) :
    nativeResidual s j = 70*(coords j).1^2+4-s := rfl

private theorem byBinary {p d r f : Nat} {s b sign c cInv : Int} {x : Pair}
    (hp : 1 < p) (hf : f < p) (hInv : (cInv*c) % (p : Int) = 1)
    (hs : sign * sign = 1)
    (hstep : binary ((p : Int)*p) step 32 d =
      some (reduce ((p : Int)*p) (scale sign (affine p b 1))))
    (hseed : binary ((p : Int)*p) step 32 r = some (reduce ((p : Int)*p) x))
    (hconstant : residue s x % ((p : Int)*p) =
      ((p : Int)*c*((r : Int)-f)) % ((p : Int)*p))
    (hslope : ((p : Int)*(140*b*(x.1+3*x.2)*(15*x.2+3*x.1))) % ((p : Int)*p) =
      ((p : Int)*c*(d : Int)) % ((p : Int)*p))
    (j : Nat) (hj : j % d = r) :
    nativeResidual s j % (p : Int) = 0 ∧
      (nativeResidual s j % ((p : Int)*p) = 0 ↔ j % p = f) :=
  classify hp hf hInv hs
    (binary_sound _ step 32 d _ hstep) (binary_sound _ step 32 r _ hseed)
    hconstant hslope j hj

theorem root59_11 (j : Nat) (hj : j % 29 = 11) :
    nativeResidual 10 j % 59 = 0 ∧ (nativeResidual 10 j % (59*59) = 0 ↔ j % 59 = 40) :=
  byBinary (p := 59) (d := 29) (r := 11) (f := 40) (s := 10)
    (b := -8) (sign := -1) (c := 29) (cInv := 57) (x := (1182,2323))
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) j hj

theorem root59_17 (j : Nat) (hj : j % 29 = 17) :
    nativeResidual 10 j % 59 = 0 ∧ (nativeResidual 10 j % (59*59) = 0 ↔ j % 59 = 18) :=
  byBinary (p := 59) (d := 29) (r := 17) (f := 18) (s := 10)
    (b := -8) (sign := -1) (c := 30) (cInv := 2) (x := (2022,2922))
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) j hj

theorem root479_10 (j : Nat) (hj : j % 239 = 10) :
    nativeResidual 6 j % 479 = 0 ∧ (nativeResidual 6 j % (479*479) = 0 ↔ j % 479 = 328) :=
  byBinary (p := 479) (d := 239) (r := 10) (f := 328) (s := 6)
    (b := 226) (sign := 1) (c := 214) (cInv := 432) (x := (194838,185766))
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) j hj

theorem root479_228 (j : Nat) (hj : j % 239 = 228) :
    nativeResidual 6 j % 479 = 0 ∧ (nativeResidual 6 j % (479*479) = 0 ↔ j % 479 = 150) :=
  byBinary (p := 479) (d := 239) (r := 228) (f := 150) (s := 6)
    (b := 226) (sign := 1) (c := 265) (cInv := 47) (x := (228649,53628))
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) j hj

theorem bound59 (e k : Nat) (hg : Nat.gcd k 29 = 1) :
    ∃ t, t ≤ 57 ∧ e + k*t ≤ e + 57*k ∧
      ∀ h, 29 ∣ h → 59 ∣ h → nativeGood 59 10 (e+k*t+h) :=
  boundedTwoRetained (p := 59) (d := 29) (r₁ := 11) (r₂ := 17) (b₁ := 40) (b₂ := 18)
    (by decide) hg (by decide) (by decide) (by decide) (by decide)
    (fun j hj hd => ⟨(root59_11 j hj).1, fun hz => hd ((root59_11 j hj).2.mp hz)⟩)
    (fun j hj hd => ⟨(root59_17 j hj).1, fun hz => hd ((root59_17 j hj).2.mp hz)⟩)

theorem bound479 (e k : Nat) (hg : Nat.gcd k 239 = 1) :
    ∃ t, t ≤ 477 ∧ e + k*t ≤ e + 477*k ∧
      ∀ h, 239 ∣ h → 479 ∣ h → nativeGood 479 6 (e+k*t+h) :=
  boundedTwoRetained (p := 479) (d := 239) (r₁ := 10) (r₂ := 228) (b₁ := 328) (b₂ := 150)
    (by decide) hg (by decide) (by decide) (by decide) (by decide)
    (fun j hj hd => ⟨(root479_10 j hj).1, fun hz => hd ((root479_10 j hj).2.mp hz)⟩)
    (fun j hj hd => ⟨(root479_228 j hj).1, fun hz => hd ((root479_228 j hj).2.mp hz)⟩)

theorem stride59 :
    394 = 40 + 59*6 ∧ 40 % 29 = 11 ∧ 394 % 29 = 17 ∧
    nativeResidual 10 40 % (59*59) = 0 ∧
    nativeResidual 10 394 % (59*59) = 59*11 ∧ nativeGood 59 10 394 := by
  exact ⟨by decide, by decide, by decide, (root59_11 40 (by decide)).2.mpr (by decide),
    residue_cert (59*59) 10 394 32 (279,1267) (59*11) (by decide) (by decide),
    (root59_17 394 (by decide)).1, fun hz => (by decide : 394 % 59 ≠ 18) ((root59_17 394 (by decide)).2.mp hz)⟩

theorem stride479 :
    181390 = 76968 + 479*218 ∧ 76968 % 239 = 10 ∧ 181390 % 239 = 228 ∧
    nativeResidual 6 76968 % (479*479) = 0 ∧
    nativeResidual 6 181390 % (479*479) = 479*228 ∧ nativeGood 479 6 181390 := by
  exact ⟨by decide, by decide, by decide, (root479_10 76968 (by decide)).2.mpr (by decide),
    residue_cert (479*479) 6 181390 32 (223380,214093) (479*228) (by decide) (by decide),
    (root479_228 181390 (by decide)).1,
    fun hz => (by decide : 181390 % 479 ≠ 150) ((root479_228 181390 (by decide)).2.mp hz)⟩

/-- Nonconstant digit case with both first candidates bad and a successful retry. -/
theorem retry59 :
    Nat.gcd 1630 29 = 1 ∧ 1630 % 59 ≠ 0 ∧
    1670 = 40+1630 ∧ 47310 = 40+1630*29 ∧
    nativeResidual 10 40 % (59*59) = 0 ∧
    nativeResidual 10 1670 % (59*59) = 0 ∧
    nativeResidual 10 47310 % (59*59) = 59*24 ∧ nativeGood 59 10 47310 := by
  exact ⟨by decide, by decide, by decide, by decide,
    (root59_11 40 (by decide)).2.mpr (by decide),
    (root59_17 1670 (by decide)).2.mpr (by decide),
    residue_cert (59*59) 10 47310 32 (3479,2220) (59*24) (by decide) (by decide),
    (root59_11 47310 (by decide)).1,
    fun hz => (by decide : 47310 % 59 ≠ 40) ((root59_11 47310 (by decide)).2.mp hz)⟩

set_option maxRecDepth 4096 in
/-- The actual two #3544 endpoints and the second bad endpoint of #3541. -/
theorem publishedControls :
    nativeResidual 10 94111329273420 % (59*59) = 59*11 ∧
    nativeResidual 10 143963914709040 % (59*59*59) = 59*59*50 ∧
    nativeResidual 6 37512 % (479*479*479) = 479*479*294 ∧
    nativeResidual 6 2400 % (479*479) = 479*333 := by
  exact ⟨residue_cert (59*59) 10 94111329273420 64 (279,1267) (59*11) (by decide) (by decide),
    residue_cert (59*59*59) 10 143963914709040 64 (22300,9064) (59*59*50) (by decide) (by decide),
    residue_cert (479*479*479) 6 37512 64 (109671527,50566094) (479*479*294) (by decide) (by decide),
    residue_cert (479*479) 6 2400 64 (96164,50688) (479*333) (by decide) (by decide)⟩

/-- Mutating the root seed by one unit fails the literal certificate check. -/
theorem wrongSeed :
    binary (59*59) step 32 11 ≠ some (1183,2323) := by decide

#print axioms coords_zero
#print axioms coords_step
#print axioms native_readout
#print axioms native_height
#print axioms root59_11
#print axioms root59_17
#print axioms root479_10
#print axioms root479_228
#print axioms bound59
#print axioms bound479
#print axioms stride59
#print axioms stride479
#print axioms retry59
#print axioms publishedControls
#print axioms wrongSeed

end NativeClocks
