import Std

namespace TwoRadicand

def lower (sigma trace : Int) : Int := sigma-trace*trace
def upper (A sigma trace : Int) : Int := lower sigma trace+52*A

def ModularSquare (m : Nat) (r : Int) : Prop :=
  ∃ x : Int, (x*x)%(m:Int) = r%(m:Int)

def squareResidue (m : Nat) (r : Int) : Bool :=
  decide (∃ x : Fin m, ((x.val:Int)*(x.val:Int))%(m:Int) = r%(m:Int))

/-- The finite loop is exact for the modular square question. -/
theorem squareResidue_spec {m : Nat} (hm : 0 < m) (r : Int) :
    squareResidue m r = true ↔ ModularSquare m r := by
  unfold squareResidue ModularSquare
  rw [decide_eq_true_eq]
  constructor
  · rintro ⟨x,hx⟩
    exact ⟨x.val,hx⟩
  · rintro ⟨x,hx⟩
    have hm' : 0 < (m:Int) := Int.natCast_pos.mpr hm
    have hlo : 0 ≤ x%(m:Int) := Int.emod_nonneg _ (Int.ne_of_gt hm')
    have hhi : x%(m:Int) < (m:Int) := Int.emod_lt_of_pos _ hm'
    let v : Fin m := ⟨(x%(m:Int)).toNat,by omega⟩
    have hv : (v.val:Int) = x%(m:Int) := by
      change ((x%(m:Int)).toNat:Int) = x%(m:Int)
      omega
    refine ⟨v,?_⟩
    rw [hv,← Int.mul_emod]
    exact hx

/-- Reduce the three inputs before forming the radicands. -/
def reducedResidues (m : Nat) (A sigma trace : Int) : Int × Int :=
  let q : Int := m
  let r0 := (sigma%q-(trace%q)*(trace%q))%q
  (r0,(r0+52*(A%q))%q)

theorem reducedResidues_exact (m : Nat) (A sigma trace : Int) :
    reducedResidues m A sigma trace =
      (lower sigma trace%(m:Int),upper A sigma trace%(m:Int)) := by
  let q : Int := m
  have h0 : (sigma%q-(trace%q)*(trace%q))%q = lower sigma trace%q := by
    calc
      (sigma%q-(trace%q)*(trace%q))%q =
          (sigma%q-((trace%q)*(trace%q))%q)%q := by
        simpa only [Int.emod_emod] using
          Int.sub_emod (sigma%q) ((trace%q)*(trace%q)) q
      _ = lower sigma trace%q := by rw [← Int.mul_emod,← Int.sub_emod,lower]
  have hA : (52*(A%q))%q = (52*A)%q := by
    rw [Int.mul_emod 52 (A%q) q,Int.emod_emod,← Int.mul_emod]
  change ((sigma%q-(trace%q)*(trace%q))%q,
      ((sigma%q-(trace%q)*(trace%q))%q+52*(A%q))%q) =
    (lower sigma trace%q,upper A sigma trace%q)
  rw [h0,upper]
  congr 1
  calc
    (lower sigma trace%q+52*(A%q))%q =
        (lower sigma trace%q+(52*(A%q))%q)%q := by
      simpa only [Int.emod_emod] using Int.add_emod (lower sigma trace%q) (52*(A%q)) q
    _ = (lower sigma trace+52*A)%q := by rw [hA,← Int.add_emod]

structure Report where
  lowerResidue : Int
  upperResidue : Int
  lowerPossible : Bool
  upperPossible : Bool
  deriving DecidableEq, Repr

def report (m : Nat) (A sigma trace : Int) : Option Report :=
  if m = 0 then none else
    let r := reducedResidues m A sigma trace
    some ⟨r.1,r.2,squareResidue m r.1,squareResidue m r.2⟩

/-- Each bit is independently exact, and the reported residues are bound
to the actual A, sigma and trace supplied to the checker. -/
theorem report_spec {m : Nat} {A sigma trace : Int} {out : Report}
    (h : report m A sigma trace = some out) :
    0 < m ∧ out.lowerResidue = lower sigma trace%(m:Int) ∧
    out.upperResidue = upper A sigma trace%(m:Int) ∧
    (out.lowerPossible = true ↔ ModularSquare m (lower sigma trace)) ∧
    (out.upperPossible = true ↔ ModularSquare m (upper A sigma trace)) := by
  by_cases hz : m = 0
  · simp [report,hz] at h
  · have hp : 0 < m := Nat.pos_of_ne_zero hz
    simp only [report,hz,if_false,reducedResidues_exact,Option.some.injEq] at h
    subst out
    refine ⟨hp,rfl,rfl,?_,?_⟩
    · simpa only [ModularSquare,Int.emod_emod] using
        squareResidue_spec hp (lower sigma trace%(m:Int))
    · simpa only [ModularSquare,Int.emod_emod] using
        squareResidue_spec hp (upper A sigma trace%(m:Int))

theorem report_rejects_iff {m : Nat} {A sigma trace : Int} {out : Report}
    (h : report m A sigma trace = some out) :
    (out.lowerPossible = false ∨ out.upperPossible = false) ↔
      ((¬ModularSquare m (lower sigma trace)) ∨ (¬ModularSquare m (upper A sigma trace))) := by
  obtain ⟨_,_,_,hl,hu⟩ := report_spec h
  rw [Bool.eq_false_iff,Bool.eq_false_iff]
  change ((¬out.lowerPossible = true) ∨ (¬out.upperPossible = true)) ↔ _
  rw [hl,hu]

theorem report_passes_iff {m : Nat} {A sigma trace : Int} {out : Report}
    (h : report m A sigma trace = some out) :
    (out.lowerPossible = true ∧ out.upperPossible = true) ↔
      ∃ L M : Int,
        (L*L)%(m:Int) = lower sigma trace%(m:Int) ∧
        (M*M)%(m:Int) = upper A sigma trace%(m:Int) := by
  obtain ⟨_,_,_,hl,hu⟩ := report_spec h
  rw [hl,hu]
  constructor
  · rintro ⟨⟨L,hL⟩,⟨M,hM⟩⟩
    exact ⟨L,M,hL,hM⟩
  · rintro ⟨L,M,hL,hM⟩
    exact ⟨⟨L,hL⟩,⟨M,hM⟩⟩

/-- Original A-side witness at a fixed, already reconstructed trace. -/
def ASide (A sigma trace lo hi : Int) : Prop :=
  0 < trace ∧ ∃ a b : Int, 0 < a ∧ 0 < b ∧ a*b = A ∧
    lo ≤ b-13*a ∧ b-13*a ≤ hi ∧ b-13*a < 0 ∧
    (b-13*a)*(b-13*a)+trace*trace = sigma

/-- The oriented integer inverse, retaining the window and both exact divisions. -/
def SignedInverse (A sigma trace lo hi : Int) : Prop :=
  0 < trace ∧ ∃ L M : Int, lo ≤ L ∧ L ≤ hi ∧ L < 0 ∧ 0 < M ∧ 0 < M+L ∧
    L*L = lower sigma trace ∧ M*M = upper A sigma trace ∧ 26 ∣ M-L ∧ 2 ∣ M+L

theorem aSide_iff_signedInverse (A sigma trace lo hi : Int) :
    ASide A sigma trace lo hi ↔ SignedInverse A sigma trace lo hi := by
  constructor
  · rintro ⟨hT,a,b,ha,hb,hprod,hlo,hhi,hsg,hcircle⟩
    refine ⟨hT,b-13*a,b+13*a,hlo,hhi,hsg,by omega,by omega,?_,?_,
      ⟨a,by omega⟩,⟨b,by omega⟩⟩
    · unfold lower
      omega
    · unfold upper lower
      grind
  · rintro ⟨hT,L,M,hlo,hhi,hsg,_,hMp,hL,hM,h26,h2⟩
    obtain ⟨a,ha⟩ := h26
    obtain ⟨b,hb⟩ := h2
    have htrace : b-13*a = L := by omega
    have hdiff : M*M-L*L = 52*A := by rw [hL,hM]; unfold upper; omega
    have hp : a*b = A := by
      apply Int.eq_of_mul_eq_mul_left (by decide : (52:Int) ≠ 0)
      calc
        52*(a*b) = (26*a)*(2*b) := by grind
        _ = (M-L)*(M+L) := by rw [ha,hb]
        _ = M*M-L*L := by grind
        _ = 52*A := hdiff
    refine ⟨hT,a,b,by omega,by omega,hp,?_,?_,?_,?_⟩
    · rwa [htrace]
    · rwa [htrace]
    · rwa [htrace]
    · rw [htrace]
      unfold lower at hL
      omega

theorem no_integer_square_of_local_obstruction {m : Nat} {r : Int}
    (h : ¬ModularSquare m r) : ¬ ∃ x : Int, x*x = r := by
  rintro ⟨x,hx⟩
  exact h ⟨x,congrArg (fun n : Int => n%(m:Int)) hx⟩

theorem report_integer_obstructions {m : Nat} {A sigma trace : Int} {out : Report}
    (h : report m A sigma trace = some out) :
    (out.lowerPossible = false → ¬ ∃ L : Int, L*L = lower sigma trace) ∧
    (out.upperPossible = false → ¬ ∃ M : Int, M*M = upper A sigma trace) := by
  obtain ⟨_,_,_,hl,hu⟩ := report_spec h
  exact ⟨fun hf => no_integer_square_of_local_obstruction
      (fun hs => Bool.eq_false_iff.mp hf (hl.mpr hs)),
    fun hf => no_integer_square_of_local_obstruction
      (fun hs => Bool.eq_false_iff.mp hf (hu.mpr hs))⟩

theorem report_rules_out_ASide {m : Nat} {A sigma trace lo hi : Int} {out : Report}
    (h : report m A sigma trace = some out)
    (hbad : out.lowerPossible = false ∨ out.upperPossible = false) :
    ¬ASide A sigma trace lo hi := by
  intro hw
  obtain ⟨_,L,M,_,_,_,_,_,hL,hM,_,_⟩ := (aSide_iff_signedInverse ..).mp hw
  obtain ⟨hl,hu⟩ := report_integer_obstructions h
  rcases hbad with hb | hb
  · exact hl hb ⟨L,hL⟩
  · exact hu hb ⟨M,hM⟩

end TwoRadicand

#print axioms TwoRadicand.squareResidue_spec
#print axioms TwoRadicand.reducedResidues_exact
#print axioms TwoRadicand.report_spec
#print axioms TwoRadicand.report_rejects_iff
#print axioms TwoRadicand.report_passes_iff
#print axioms TwoRadicand.aSide_iff_signedInverse
#print axioms TwoRadicand.no_integer_square_of_local_obstruction
#print axioms TwoRadicand.report_rules_out_ASide
#print axioms TwoRadicand.report_integer_obstructions
