import Pivot
import Filtered

namespace RankTwoPivot

open RankOneLine

private theorem subtract_base (v d : Vec) : (v.add d).sub v=d := by
  apply Vec.ext <;> simp only [Vec.add,Vec.sub] <;> omega

def Pivot.triple (p : Pivot) (a b : Int) : Triple :=
  let v := p.recover a b
  ⟨v,v.add p.D₁,v.add (p.B.vector a b)⟩

def Pivot.readA (p : Pivot) (t : Triple) : Int := (p.B.coordinates (t.lower.sub t.base)).1

theorem Pivot.read_triple (p : Pivot) (a b : Int) : p.readA (p.triple a b)=a := by
  unfold Pivot.readA Pivot.triple
  rw [subtract_base,p.B.coordinates_vector]

theorem Pivot.triple_det (p : Pivot) (a b : Int) :
    ((p.triple a b).middle.sub (p.triple a b).base).det
      ((p.triple a b).lower.sub (p.triple a b).base)=p.g*b := by
  change (((p.recover a b).add p.D₁).sub (p.recover a b)).det
    (((p.recover a b).add (p.B.vector a b)).sub (p.recover a b))=p.g*b
  rw [subtract_base,subtract_base]
  have d := congrArg Prod.snd (p.B.coordinates_vector a b)
  change p.B.w.det (p.B.vector a b)=b at d
  calc
    p.D₁.det (p.B.vector a b)=p.g*(p.B.w.det (p.B.vector a b)) := by
      simp only [Pivot.D₁,Vec.det,Vec.scale]
      grind
    _ = p.g*b := by rw [d]

theorem Basis.in_disk (B : Basis) (a b cap : Int) :
    (B.vector a b).norm≤cap ↔ (B.eta a b)^2+b^2≤B.A*cap := by
  rw [← B.eta_norm,Int.mul_le_mul_left B.A_pos]

def Pivot.InBand (p : Pivot) (c : Window) (a b : Int) : Prop :=
  p.B.A*c.low≤p.u₀^2+(p.dV a b)^2 ∧ p.u₀^2+(p.dV a b)^2≤p.B.A*c.high

theorem Pivot.cut_iff_band (p : Pivot) (c : Window) (a b : Int) (pos : 0<c.D) :
    c.Contains (p.recover a b) ↔ p.InBand c a b := by
  rw [floor_cut _ _ pos]
  unfold Pivot.InBand
  rw [← p.recovered_norm,Int.mul_le_mul_left p.B.A_pos,Int.mul_le_mul_left p.B.A_pos]

/-- This finite cut comparison uses the recovered integer determinant coordinate. -/
theorem Pivot.cut_coordinates (p : Pivot) (c : Window) (a b : Int) (nz : b≠0)
    (full : p.Full a b) (pos : 0<c.D) :
    (c.Contains (p.triple a b).base ↔ p.InBand c a b) ∧
      2*b*(p.dV a b)=p.B.A*p.h₂+p.u₀^2-b^2-(p.B.eta a b+p.u₀)^2 :=
  ⟨p.cut_iff_band c a b pos,p.dV_equation a b nz full⟩

structure Candidate (p : Pivot) (c : Window) (a b : Int) : Prop where
  full : p.Full a b
  canonical : (p.triple a b).Canonical
  band : p.InBand c a b

structure Witness (p : Pivot) (c : Window) (b : Int) (t : Triple) : Prop where
  middle : t.middle=t.base.add p.D₁
  det : p.B.w.det (t.lower.sub t.base)=b
  gap₁ : t.middle.norm-t.base.norm=p.h₁
  gap₂ : t.lower.norm-t.base.norm=p.h₂
  canonical : t.Canonical
  inside : c.Contains t.base

abbrev Candidates (p : Pivot) (c : Window) (b : Int) := {a // Candidate p c a b}
abbrev Witnesses (p : Pivot) (c : Window) (b : Int) := {t // Witness p c b t}

def toWitness {p : Pivot} {c : Window} {b : Int} (nz : b≠0) (pos : 0<c.D)
    (a : Candidates p c b) : Witnesses p c b := by
  have realized := p.recover_realizes a.val b nz a.property.full
  refine ⟨p.triple a.val b,rfl,?_,realized.1,realized.2,a.property.canonical,
    (p.cut_iff_band c a.val b pos).mpr a.property.band⟩
  change p.B.w.det (((p.recover a.val b).add (p.B.vector a.val b)).sub (p.recover a.val b))=b
  rw [subtract_base]
  exact congrArg Prod.snd (p.B.coordinates_vector a.val b)

theorem rebuild_witness (p : Pivot) (c : Window) (b : Int) (t : Triple) (nz : b≠0)
    (hw : Witness p c b t) : p.triple (p.readA t) b=t ∧ p.Full (p.readA t) b := by
  have diff := p.B.vector_coordinates (t.lower.sub t.base)
  have det : (p.B.coordinates (t.lower.sub t.base)).2=b := hw.det
  rw [det] at diff
  have lower : t.lower=t.base.add (p.B.vector (p.readA t) b) := by
    change t.lower=t.base.add (p.B.vector (p.B.coordinates (t.lower.sub t.base)).1 b)
    rw [diff,Vec.add_sub]
  have h : p.Realizes (p.readA t) b t.base := by
    unfold Pivot.Realizes
    rw [← hw.middle,← lower]
    exact ⟨hw.gap₁,hw.gap₂⟩
  have base := p.recover_unique (p.readA t) b t.base nz h
  refine ⟨?_,p.full_of_realizes (p.readA t) b t.base h⟩
  unfold Pivot.triple
  rw [base]
  exact Triple.ext rfl hw.middle.symm lower.symm

def fromWitness {p : Pivot} {c : Window} {b : Int} (nz : b≠0) (pos : 0<c.D)
    (t : Witnesses p c b) : Candidates p c b := by
  have h := rebuild_witness p c b t.val nz t.property
  refine ⟨p.readA t.val,h.2,?_,(p.cut_iff_band c _ b pos).mp ?_⟩
  · rw [h.1]
    exact t.property.canonical
  · change c.Contains (p.triple (p.readA t.val) b).base
    rw [h.1]
    exact t.property.inside

theorem from_to_witness {p : Pivot} {c : Window} {b : Int} (nz : b≠0) (pos : 0<c.D)
    (a : Candidates p c b) : fromWitness nz pos (toWitness nz pos a)=a :=
  Subtype.ext (p.read_triple a.val b)

theorem to_from_witness {p : Pivot} {c : Window} {b : Int} (nz : b≠0) (pos : 0<c.D)
    (t : Witnesses p c b) : toWitness nz pos (fromWitness nz pos t)=t :=
  Subtype.ext (rebuild_witness p c b t.val nz t.property).1

end RankTwoPivot
