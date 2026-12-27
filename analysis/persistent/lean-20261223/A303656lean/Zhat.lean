module

public import A303656lean.P1
public import A303656lean.IntegerCRT
public import Mathlib.Topology.Instances.ZMod
public import Mathlib.MeasureTheory.Measure.Haar.Basic
public import Mathlib.MeasureTheory.Function.LpSeminorm.Basic

/-! The profinite integers as a closed subgroup of the product of
the finite residue rings, indexed by all positive integers. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory TopologicalSpace Grid

abbrev Residues := ∀ q : ℕ+, ZMod q.val

def compatible : AddSubgroup Residues where
  carrier := {x | ∀ (d q : ℕ+) (h : d.val ∣ q.val), red h (x q) = x d}
  zero_mem' := fun _ _ _ => map_zero _
  add_mem' := fun {x y} hx hy d q h => by
    change red h (x q + y q) = x d + y d
    rw [map_add,hx d q h,hy d q h]
  neg_mem' := fun {x} hx d q h => by
    change red h (- x q) = - x d
    rw [map_neg,hx d q h]

abbrev Zhat := ↥compatible

theorem closed : IsClosed (compatible : Set Residues) := by
  have e : (compatible : Set Residues) =
      ⋂ (d : ℕ+) (q : ℕ+) (h : d.val ∣ q.val), {x | red h (x q) = x d} := by
    ext x
    simp only [Set.mem_iInter,Set.mem_ofPred_eq]
    rfl
  rw [e]
  refine isClosed_iInter (fun d => isClosed_iInter (fun q => isClosed_iInter (fun h => ?_)))
  exact isClosed_eq ((continuous_of_discreteTopology (f := red h)).comp
    (continuous_apply q)) (continuous_apply d)

instance : CompactSpace Zhat := isCompact_iff_compactSpace.mp closed.isCompact

def proj (q : ℕ+) : Zhat →+ ZMod q.val where
  toFun x := x.val q
  map_zero' := rfl
  map_add' _ _ := rfl

def embed (n : ℤ) : Zhat :=
  ⟨fun _ => n,fun _ _ h => Local.red_int h n⟩

theorem proj_continuous (q : ℕ+) : Continuous (proj q) :=
  (continuous_apply q).comp continuous_subtypeVal

theorem proj_surjective (q : ℕ+) : Function.Surjective (proj q) := by
  intro a
  refine ⟨embed a.val,?_⟩
  change ((a.val:ℤ):ZMod q.val) = a
  rw [Int.cast_natCast,ZMod.natCast_zmod_val]

def H : Measure Zhat := Measure.addHaarMeasure ⊤

instance : IsProbabilityMeasure H := by
  rw [isProbabilityMeasure_iff,← PositiveCompacts.coe_top]
  exact Measure.addHaarMeasure_self

instance : H.IsAddHaarMeasure := by unfold H; infer_instance

def cylinder (q : ℕ+) (a : ZMod q.val) : Set Zhat := {x | proj q x = a}

theorem cylinder_open (q : ℕ+) (a : ZMod q.val) : IsOpen (cylinder q a) :=
  (isOpen_discrete ({a} : Set (ZMod q.val))).preimage (proj_continuous q)

theorem cylinder_pos (q : ℕ+) (a : ZMod q.val) : 0 < H (cylinder q a) := by
  obtain ⟨x,h⟩ := proj_surjective q a
  exact (cylinder_open q a).measure_pos H ⟨x,h⟩

end AC.Limit
