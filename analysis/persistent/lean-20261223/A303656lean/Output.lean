module

public import A303656lean.Eventual
public import A303656lean.Cylinder
public import Mathlib.MeasureTheory.Integral.Prod

/-! The actual output law is the image of four independent Haar inputs, with the two shared exponents first. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Local Grid TopologicalSpace

instance : SecondCountableTopology Zhat :=
  secondCountableTopology_induced Zhat Residues Subtype.val

def square (x : Zhat) : Zhat :=
  ⟨fun q => (proj q x)^2,by
    intro d q h
    dsimp only
    rw [red_pow]
    exact congrArg (· ^ (2:ℕ)) (x.property d q h)⟩

theorem continuous_square : Continuous square := by
  rw [continuous_induced_rng]
  change Continuous (fun x : Zhat => fun q => (proj q x)^2)
  exact continuous_pi_iff.mpr fun q =>
    (continuous_of_discreteTopology (f := fun u : ZMod q.val => u^2)).comp (proj_continuous q)

abbrev Duo := Zhat × Zhat
abbrev Inputs := Duo × Duo

def output (z : Inputs) : Zhat :=
  square z.2.1 + square z.2.2 + eventualPower 5 z.1.2 + eventualPower 3 z.1.1

theorem continuous_output : Continuous output :=
  (((continuous_square.comp (continuous_fst.comp continuous_snd)).add
    (continuous_square.comp (continuous_snd.comp continuous_snd))).add
    ((continuous_eventualPower 5).comp (continuous_snd.comp continuous_fst))).add
    ((continuous_eventualPower 3).comp (continuous_fst.comp continuous_fst))

abbrev inputs := (H.prod H).prod (H.prod H)

def rho : Measure Zhat := inputs.map output

instance : IsProbabilityMeasure rho := by
  refine isProbabilityMeasure_iff.mpr ?_
  rw [rho,Measure.map_apply continuous_output.measurable MeasurableSet.univ,
    Set.preimage_univ,measure_univ]

theorem integral_pair (m n : ℕ+) (g : ZMod m.val → ZMod n.val → ℝ) :
    (∫ x : Duo, g (proj m x.1) (proj n x.2) ∂(H.prod H)) =
      avg (fun i => avg (fun j => g i j)) := by
  have hc : Continuous (fun x : Duo => g (proj m x.1) (proj n x.2)) :=
    (continuous_of_discreteTopology (f := Function.uncurry g)).comp
      (((proj_continuous m).comp continuous_fst).prodMk
       ((proj_continuous n).comp continuous_snd))
  rw [integral_prod _ (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  simp_rw [proj_integral n (g (proj m _))]
  exact proj_integral m (fun i => avg (g i))

theorem integral_four (m n q : ℕ+)
    (g : ZMod m.val → ZMod n.val → ZMod q.val → ZMod q.val → ℝ) :
    (∫ z : Inputs, g (proj m z.1.1) (proj n z.1.2) (proj q z.2.1) (proj q z.2.2) ∂inputs) =
      avg (fun i => avg (fun j => avg (fun u => avg (fun v => g i j u v)))) := by
  let G (z : (ZMod m.val × ZMod n.val) × ZMod q.val × ZMod q.val) := g z.1.1 z.1.2 z.2.1 z.2.2
  have hc : Continuous (fun z : Inputs =>
      g (proj m z.1.1) (proj n z.1.2) (proj q z.2.1) (proj q z.2.2)) :=
    (continuous_of_discreteTopology (f := G)).comp
      ((((proj_continuous m).comp (continuous_fst.comp continuous_fst)).prodMk
        ((proj_continuous n).comp (continuous_snd.comp continuous_fst))).prodMk
       (((proj_continuous q).comp (continuous_fst.comp continuous_snd)).prodMk
        ((proj_continuous q).comp (continuous_snd.comp continuous_snd))))
  rw [inputs,integral_prod _ (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  simp_rw [integral_pair q q (g (proj m _) (proj n _))]
  exact integral_pair m n (fun i j => avg (fun u => avg (g i j u)))

def valueAt (q : ℕ+) (i : ZMod (axis q.val 3)) (j : ZMod (axis q.val 5))
    (u v : ZMod q.val) := u^2 + v^2 + powerAt q 5 j.val + powerAt q 3 i.val

theorem output_at (q : ℕ+) (z : Inputs) :
    proj q (output z) = valueAt q (proj (period q 3) z.1.1) (proj (period q 5) z.1.2)
      (proj q z.2.1) (proj q z.2.2) := by
  rw [output,map_add,map_add,map_add]
  rfl

theorem output_integral (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂rho) =
      avg (fun i => avg (fun j => avg (fun u => avg (fun v => g (valueAt q i j u v))))) := by
  have hc : Continuous (fun x => g (proj q x)) :=
    (continuous_of_discreteTopology (f := g)).comp (proj_continuous q)
  rw [rho,integral_map continuous_output.measurable.aemeasurable hc.aestronglyMeasurable]
  simp_rw [output_at]
  exact integral_four (period q 3) (period q 5) q (fun i j u v => g (valueAt q i j u v))

end AC.Limit
