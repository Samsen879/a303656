import Counts
import LiftFive

namespace SplitFive

/-- The residue computed in either chart gives exactly the two prescribed vector norms. -/
theorem physical_class (k : Chart) (m : Matrix F5) (d s j : F5) :
    (m.det=d ∧ m.frob=k.frobAt d s j) ↔
      (decode k m).1.norm=j-s ∧ (decode k m).2.norm=j-(s+k.gap d) := by
  have scalar : ∀ d s j u v f : F5,
      (u-v=Chart.even.gap d → u+v=Chart.even.norms f →
        (f=Chart.even.frobAt d s j ↔
          u=j-s ∧ v=j-(s+Chart.even.gap d))) ∧
      (u-v=Chart.odd.gap d → u+v=Chart.odd.norms f →
        (f=Chart.odd.frobAt d s j ↔
          u=j-s ∧ v=j-(s+Chart.odd.gap d))) := by
    -- Avoid checking six independent digits. The outer proof substitutes the
    -- two displayed relations on each side of the equivalence.
    have e : ∀ u v f : F5, u+v=Chart.even.norms f → f=3*(u+v) := by decide +kernel
    have o : ∀ u v f : F5, u+v=Chart.odd.norms f → f=u+v := by decide +kernel
    have evenSolve : ∀ d w u v : F5, u-v=Chart.even.gap d →
        (3*(u+v)= w-2*d ↔ u=w ∧ v=w-Chart.even.gap d) := by decide +kernel
    have oddSolve : ∀ d w u v : F5, u-v=Chart.odd.gap d →
        (u+v=2*(w-d) ↔ u=w ∧ v=w-Chart.odd.gap d) := by decide +kernel
    have subAssoc : ∀ s j g : F5, j-(s+g)=(j-s)-g := by decide +kernel
    intro d s j u v f
    constructor <;> intro diff sum
    · rw [e u v f sum,subAssoc]
      exact evenSolve d (j-s) u v diff
    · rw [o u v f sum,subAssoc]
      exact oddSolve d (j-s) u v diff
  have injectGap : ∀ a b : F5,
      (Chart.even.gap a=Chart.even.gap b → a=b) ∧
      (Chart.odd.gap a=Chart.odd.gap b → a=b) := by decide +kernel
  have targetDiff : ∀ s j g : F5, (j-s)-(j-(s+g))=g := by decide +kernel
  have chart : (decode k m).1.norm-(decode k m).2.norm=k.gap m.det ∧
      (decode k m).1.norm+(decode k m).2.norm=k.norms m.frob := by
    have spec := decode_specs m.a m.b m.c m.d
    cases k
    · exact spec.1.2
    · exact spec.2.2
  have dk : k.gap m.det=k.gap d → m.det=d := by
    cases k
    · exact (injectGap m.det d).1
    · exact (injectGap m.det d).2
  have atD (eq : m.det=d) : m.frob=k.frobAt d s j ↔
      (decode k m).1.norm=j-s ∧ (decode k m).2.norm=j-(s+k.gap d) := by
    have hd := chart.1.trans (congrArg k.gap eq)
    have h := scalar d s j (decode k m).1.norm (decode k m).2.norm m.frob
    cases k
    · exact h.1 hd chart.2
    · exact h.2 hd chart.2
  constructor
  · rintro ⟨eq,bin⟩
    exact (atD eq).mp bin
  · intro norms
    have diff := chart.1
    rw [norms.1,norms.2,targetDiff] at diff
    exact ⟨dk diff.symm,(atD (dk diff.symm)).mpr norms⟩

theorem unit_liftable (b : Matrix F5) (H : Int) (h : H%5≠0) :
    (∃ m, IsLift b H m) ↔ b.det=residue H := by
  rw [liftable b H (by omega)]
  constructor
  · exact And.left
  · intro eq
    refine ⟨eq,?_⟩
    intro z
    have r : residue H=0 := by
      rw [← eq,z]
      rfl
    have modEq := (residue_eq_iff H 0).mp r
    exact h (by simpa using modEq)

end SplitFive
