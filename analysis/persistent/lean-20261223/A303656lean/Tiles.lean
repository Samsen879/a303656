module

public import A303656lean.VMoments
public import Mathlib.MeasureTheory.Measure.Lebesgue.Complex
public import Mathlib.MeasureTheory.Measure.Lebesgue.VolumeOfBalls

/-! A closed disk intersected with a fixed residue class of the square
lattice. Each lattice point owns a half-open q by q square. The origin
is counted, and the finite union compares with disks of radii R ± 2q. -/

@[expose] public noncomputable section

namespace AC.Disk

open MeasureTheory Real Finset Limit
open scoped Classical ENNReal

abbrev Lattice := ℤ × ℤ
abbrev Residues (q : ℕ+) := ZMod q.val × ZMod q.val

def reduce (q : ℕ+) (u : Lattice) : Residues q := (u.1,u.2)

def points (Y : ℕ) := (range (Y+1)).biUnion pairs

def coset (q : ℕ+) (a : Residues q) (Y : ℕ) := (points Y).filter fun u => reduce q u = a

def pt (u : Lattice) : ℂ := ⟨u.1,u.2⟩

def tile (q : ℕ+) (u : Lattice) : Set ℂ :=
  Complex.measurableEquivRealProd ⁻¹'
    (Set.Ico (u.1:ℝ) (u.1+q.val) ×ˢ Set.Ico (u.2:ℝ) (u.2+q.val))

def tiles (q : ℕ+) (a : Residues q) (Y : ℕ) := ⋃ u ∈ coset q a Y, tile q u

variable {q : ℕ+} {Y : ℕ} {u v : Lattice} {z : ℂ} {a : Residues q}

theorem mem_points : u ∈ points Y ↔ u.1^2+u.2^2 ≤ (Y:ℤ) := by
  simp only [points,mem_biUnion,mem_range,mem_pairs]
  constructor
  · rintro ⟨m,hm,he⟩
    omega
  intro h
  have hp : 0 ≤ u.1^2 + u.2^2 := by positivity
  exact ⟨(u.1^2+u.2^2).toNat,by omega,by omega⟩

theorem in_disk : u ∈ points Y ↔ ‖pt u‖ ≤ √(Y:ℝ) := by
  rw [mem_points,Complex.norm_eq_sqrt_sq_add_sq,Real.sqrt_le_sqrt_iff (Nat.cast_nonneg _)]
  change _ ↔ (u.1:ℝ)^2+(u.2:ℝ)^2 ≤ Y
  exact_mod_cast Iff.rfl

theorem mem_tile : z ∈ tile q u ↔
    ((u.1:ℝ) ≤ z.re ∧ z.re < u.1+q.val) ∧ ((u.2:ℝ) ≤ z.im ∧ z.im < u.2+q.val) := Iff.rfl

theorem tile_distance (h : z ∈ tile q u) : ‖z - pt u‖ ≤ 2*q.val := by
  obtain ⟨⟨hr,hr'⟩,hi,hi'⟩ := mem_tile.mp h
  refine (Complex.norm_le_abs_re_add_abs_im _).trans ?_
  change |z.re-u.1| + |z.im-u.2| ≤ 2*q.val
  rw [abs_of_nonneg (sub_nonneg.mpr hr),abs_of_nonneg (sub_nonneg.mpr hi)]
  linarith

theorem tile_unique {i j : ℤ} (he : (i : ZMod q.val) = j)
    {x : ℝ} (hi : (i:ℝ) ≤ x ∧ x < i+q.val) (hj : (j:ℝ) ≤ x ∧ x < j+q.val) : i = j := by
  have h (i j : ℤ) (hij : i < j) (e : (i:ZMod q.val) = j) : (i:ℝ)+q.val ≤ j := by
    have hdiv := (ZMod.intCast_eq_intCast_iff_dvd_sub ..).mp e
    have hf := Int.le_of_dvd (sub_pos.mpr hij) hdiv
    exact_mod_cast (show i+(q.val:ℤ) ≤ j by omega)
  rcases lt_trichotomy i j with hlt|heq|hgt
  · linarith [h i j hlt he]
  · exact heq
  linarith [h j i hgt he.symm]

theorem disjoint_tiles (q : ℕ+) (a : Residues q) (Y : ℕ) :
    Set.PairwiseDisjoint (↑(coset q a Y)) (tile q) := by
  intro u hu v hv hne
  apply Set.disjoint_left.mpr
  intro z hz hz'
  have he := (mem_filter.mp hu).2.trans (mem_filter.mp hv).2.symm
  apply hne
  exact Prod.ext
    (tile_unique (q := q) (congrArg Prod.fst he) (mem_tile.mp hz).1 (mem_tile.mp hz').1)
    (tile_unique (q := q) (congrArg Prod.snd he) (mem_tile.mp hz).2 (mem_tile.mp hz').2)

theorem corner (q : ℕ+) (a : ZMod q.val) (x : ℝ) :
    ∃ i : ℤ, (i:ZMod q.val) = a ∧ (i:ℝ) ≤ x ∧ x < i+q.val := by
  have hq : (0:ℝ) < q.val := Nat.cast_pos.mpr q.property
  let y := (x-a.val)/q.val
  refine ⟨a.val + (q.val:ℤ)*⌊y⌋,?_,?_⟩
  · simp
  have h₁ : (⌊y⌋:ℝ) * q.val ≤ x-a.val := (le_div_iff₀ hq).mp (Int.floor_le y)
  have h₂ : x-a.val < ((⌊y⌋:ℝ)+1)*q.val := (div_lt_iff₀ hq).mp (Int.lt_floor_add_one y)
  push_cast
  constructor <;> linarith

theorem cover (q : ℕ+) (a : Residues q) (z : ℂ) :
    ∃ u : Lattice, reduce q u = a ∧ z ∈ tile q u := by
  obtain ⟨i,hi,hx⟩ := corner q a.1 z.re
  obtain ⟨j,hj,hy⟩ := corner q a.2 z.im
  exact ⟨(i,j),Prod.ext hi hj,mem_tile.mpr ⟨hx,hy⟩⟩

theorem inner (q : ℕ+) (a : Residues q) (Y : ℕ) :
    Metric.ball (0:ℂ) (max 0 (√(Y:ℝ) - 2*q.val)) ⊆ tiles q a Y := by
  intro z hz
  rw [Metric.mem_ball,dist_zero_right,lt_max_iff] at hz
  have hz' := hz.resolve_left (not_lt.mpr (norm_nonneg _))
  obtain ⟨u,he,hu⟩ := cover q a z
  have hn := norm_sub_le z (z-pt u)
  rw [sub_sub_cancel] at hn
  have hp : u ∈ points Y := in_disk.mpr (by linarith [tile_distance hu])
  exact Set.mem_iUnion.mpr ⟨u,Set.mem_iUnion.mpr ⟨mem_filter.mpr ⟨hp,he⟩,hu⟩⟩

theorem outer (q : ℕ+) (a : Residues q) (Y : ℕ) :
    tiles q a Y ⊆ Metric.closedBall (0:ℂ) (√(Y:ℝ)+2*q.val) := by
  intro z hz
  obtain ⟨u,hz⟩ := Set.mem_iUnion.mp hz
  obtain ⟨hu,hz⟩ := Set.mem_iUnion.mp hz
  have hn := norm_add_le (z-pt u) (pt u)
  rw [sub_add_cancel] at hn
  rw [Metric.mem_closedBall,dist_zero_right]
  linarith [tile_distance hz,in_disk.mp (mem_filter.mp hu).1]

theorem tile_measurable (q : ℕ+) (u : Lattice) : MeasurableSet (tile q u) :=
  Complex.measurableEquivRealProd.measurable (measurableSet_Ico.prod measurableSet_Ico)

theorem tile_volume (q : ℕ+) (u : Lattice) : volume (tile q u) = (q.val:ℝ≥0∞)^2 := by
  rw [tile,Complex.volume_preserving_equiv_real_prod.measure_preimage
    (measurableSet_Ico.prod measurableSet_Ico).nullMeasurableSet,
    Measure.volume_eq_prod,Measure.prod_prod,Real.volume_Ico,Real.volume_Ico,
    add_sub_cancel_left,add_sub_cancel_left,ENNReal.ofReal_natCast,sq]

theorem tiles_volume (q : ℕ+) (a : Residues q) (Y : ℕ) :
    volume (tiles q a Y) = ((coset q a Y).card:ℝ≥0∞)*q.val^2 := by
  rw [tiles,measure_biUnion_finset (disjoint_tiles q a Y) (fun u _ => tile_measurable q u)]
  simp only [tile_volume,sum_const,nsmul_eq_mul]

end AC.Disk
