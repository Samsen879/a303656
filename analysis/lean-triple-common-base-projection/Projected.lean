import Transfer

namespace CommonProjection

open RankOneLine RankTwoPivot

structure ProjectedData where
  rho : Int
  upper : Vec
  deriving DecidableEq, Repr

def restore (p : Pivot) (d : ProjectedData) : Triple :=
  let v := baseOfRho p.B p.u₀ d.rho
  ⟨v,v.add p.D₁,unproject p.B d.upper⟩

def collect (p : Pivot) (t : Triple) : ProjectedData :=
  ⟨p.B.w.det t.base,project p.B t.lower⟩

structure IsAdmitted (p : Pivot) (c : Window) (b : Int) (d : ProjectedData) : Prop where
  rho : RhoClass p.B p.u₀ d.rho
  band : rhoInCut p c d.rho
  circle : OnCircle p (restore p d).base d.upper
  det : d.upper.y-d.rho=b
  canonical : (restore p d).Canonical

abbrev Admission (p : Pivot) (c : Window) (b : Int) := {d // IsAdmitted p c b d}

theorem collect_restore (p : Pivot) (c : Window) (b : Int) (d : ProjectedData)
    (h : IsAdmitted p c b d) : collect p (restore p d)=d := by
  have r := congrArg Vec.y (base_projects p.B p.u₀ d.rho h.rho)
  change p.B.w.det (baseOfRho p.B p.u₀ d.rho)=d.rho at r
  have v := project_unproject p.B d.upper h.circle.1
  cases d
  simp only [collect,restore] at *
  rw [r,v]

private theorem witness_dot (p : Pivot) (c : Window) (b : Int) (t : Triple)
    (h : Witness p c b t) : t.base.dot p.B.w=p.u₀ := by
  have gap := h.gap₁
  rw [h.middle] at gap
  exact (p.first_iff_dot t.base).mp gap

theorem restore_collect (p : Pivot) (c : Window) (b : Int) (t : Triple)
    (h : Witness p c b t) : restore p (collect p t)=t := by
  have v := recover_base p.B t.base p.u₀ (witness_dot p c b t h)
  unfold restore collect
  rw [v,unproject_project]
  exact Triple.ext rfl h.middle.symm rfl

def toOld {p : Pivot} {c : Window} {b : Int}
    (pos : 0<c.D) (d : Admission p c b) : Witnesses p c b := by
  have basePr := base_projects p.B p.u₀ d.val.rho d.property.rho
  have upperPr := project_unproject p.B d.val.upper d.property.circle.1
  have baseDot : (restore p d.val).base.dot p.B.w=p.u₀ := congrArg Vec.x basePr
  have diff : project p.B ((restore p d.val).lower.sub (restore p d.val).base)=
      d.val.upper.sub ⟨p.u₀,d.val.rho⟩ := by
    change project p.B ((unproject p.B d.val.upper).sub (baseOfRho p.B p.u₀ d.val.rho))=_
    rw [project_sub,upperPr,basePr]
  have det : p.B.w.det ((restore p d.val).lower.sub (restore p d.val).base)=
      d.val.upper.y-d.val.rho := congrArg Vec.y diff
  have gaps := circle_realizes p (restore p d.val).base d.val.upper baseDot d.property.circle
  have gap₂ := gaps.2
  unfold parameters at gap₂
  rw [p.B.vector_coordinates,Vec.add_sub] at gap₂
  exact ⟨restore p d.val,rfl,det.trans d.property.det,gaps.1,gap₂,d.property.canonical,
    (cut_rho_iff p c _ pos d.property.rho).mpr d.property.band⟩

def fromOld {p : Pivot} {c : Window} {b : Int}
    (pos : 0<c.D) (t : Witnesses p c b) : Admission p c b := by
  have dot := witness_dot p c b t.val t.property
  have vproj : project p.B t.val.base=⟨p.u₀,(collect p t.val).rho⟩ := Vec.ext dot rfl
  have lattice := project_lattice p.B t.val.base
  rw [vproj] at lattice
  have rho := (lattice_iff_rho p.B _ _).mp lattice
  have rebuilt := restore_collect p c b t.val t.property
  have det : p.B.w.det (t.val.lower.sub t.val.base)=
      (collect p t.val).upper.y-(collect p t.val).rho := by
    have h := project_sub p.B t.val.lower t.val.base
    exact congrArg Vec.y h
  refine ⟨collect p t.val,rho,?_,?_,det.symm.trans t.property.det,?_⟩
  · apply (cut_rho_iff p c _ pos rho).mp
    change c.Contains (restore p (collect p t.val)).base
    rw [rebuilt]
    exact t.property.inside
  · rw [rebuilt]
    refine ⟨project_lattice _ _,?_⟩
    change (project p.B t.val.lower).norm=p.B.A*(t.val.base.norm+p.h₂)
    rw [projection_norm]
    congr 1
    have eg := t.property.gap₂
    omega
  · rw [rebuilt]
    exact t.property.canonical

theorem from_to_old {p : Pivot} {c : Window} {b : Int} (pos : 0<c.D) (d : Admission p c b) :
    fromOld pos (toOld pos d)=d :=
  Subtype.ext (collect_restore p c b d.val d.property)

theorem to_from_old {p : Pivot} {c : Window} {b : Int} (pos : 0<c.D) (t : Witnesses p c b) :
    toOld pos (fromOld pos t)=t :=
  Subtype.ext (restore_collect p c b t.val t.property)

theorem toOld_full_parity {p : Pivot} {c : Window} {b : Int} (pos : 0<c.D)
    (nz : b≠0) (d : Admission p c b) : p.Full (p.readA (toOld pos d).val) b := by
  let t := toOld pos d
  exact (rebuild_witness p c b t.val nz t.property).2

end CommonProjection
