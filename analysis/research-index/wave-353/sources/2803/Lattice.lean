import Basis

namespace CommonProjection

open RankOneLine RankTwoPivot

def project (B : Basis) (z : Vec) : Vec := ⟨z.dot B.w,B.w.det z⟩

def InLattice (B : Basis) (p : Vec) : Prop := B.A ∣ p.x-B.C*p.y

instance (B : Basis) (p : Vec) : Decidable (InLattice B p) := by
  unfold InLattice
  infer_instance

theorem lattice_mod (B : Basis) (p : Vec) :
    InLattice B p ↔ p.x%B.A=(B.C*p.y)%B.A := by
  rw [InLattice,Int.dvd_iff_emod_eq_zero,Int.emod_eq_emod_iff_emod_sub_eq_zero]

def unproject (B : Basis) (p : Vec) : Vec := B.vector ((p.x-B.C*p.y)/B.A) p.y

theorem project_vector (B : Basis) (a b : Int) :
    project B (B.vector a b)=⟨B.eta a b,b⟩ :=
  Vec.ext (B.eta_dot a b) (congrArg Prod.snd (B.coordinates_vector a b))

theorem project_lattice (B : Basis) (z : Vec) : InLattice B (project B z) := by
  have h := congrArg (project B) (B.vector_coordinates z)
  rw [project_vector] at h
  rw [← h]
  refine ⟨(B.coordinates z).1,?_⟩
  change B.eta _ _-B.C*(B.coordinates z).2=B.A*(B.coordinates z).1
  unfold Basis.eta
  grind

private theorem exact_a (B : Basis) (p : Vec) (h : InLattice B p) :
    B.A*((p.x-B.C*p.y)/B.A)=p.x-B.C*p.y := by
  obtain ⟨k,hk⟩ := h
  rw [hk,Int.mul_ediv_cancel_left _ (by have := B.A_pos; omega)]

theorem project_unproject (B : Basis) (p : Vec) (h : InLattice B p) :
    project B (unproject B p)=p := by
  rw [unproject,project_vector]
  refine Vec.ext ?_ rfl
  have eq := exact_a B p h
  change B.eta _ _=p.x
  unfold Basis.eta
  rw [eq]
  grind

theorem unproject_vector (B : Basis) (a b : Int) :
    unproject B (project B (B.vector a b))=B.vector a b := by
  rw [project_vector,unproject]
  have t : B.eta a b-B.C*b=B.A*a := by unfold Basis.eta; grind
  change B.vector ((B.eta a b-B.C*b)/B.A) b=B.vector a b
  rw [t,Int.mul_ediv_cancel_left _ (by have := B.A_pos; omega)]

theorem unproject_project (B : Basis) (z : Vec) : unproject B (project B z)=z := by
  have h := B.vector_coordinates z
  calc
    _ = unproject B (project B (B.vector (B.coordinates z).1 (B.coordinates z).2)) :=
      congrArg (fun v => unproject B (project B v)) h.symm
    _ = B.vector (B.coordinates z).1 (B.coordinates z).2 := unproject_vector _ _ _
    _ = z := h

theorem project_injective (B : Basis) {z v : Vec} (h : project B z=project B v) : z=v := by
  have h' := congrArg (unproject B) h
  simpa only [unproject_project] using h'

theorem project_image_iff (B : Basis) (p : Vec) :
    InLattice B p ↔ ∃ z : Vec, project B z=p ∧ ∀ v : Vec, project B v=p → v=z := by
  constructor
  · intro h
    refine ⟨unproject B p,project_unproject B p h,?_⟩
    intro z eq
    exact project_injective B (eq.trans (project_unproject B p h).symm)
  · rintro ⟨z,rfl,_⟩
    exact project_lattice B z

theorem project_add (B : Basis) (z v : Vec) :
    project B (z.add v)=(project B z).add (project B v) := by
  apply Vec.ext <;> simp only [project,Vec.add,Vec.dot,Vec.det] <;> grind

theorem project_sub (B : Basis) (z v : Vec) :
    project B (z.sub v)=(project B z).sub (project B v) := by
  apply Vec.ext <;> simp only [project,Vec.sub,Vec.dot,Vec.det] <;> grind

theorem project_scale (B : Basis) (z : Vec) (m : Int) :
    project B (z.scale m)=(project B z).scale m := by
  apply Vec.ext <;> simp only [project,Vec.scale,Vec.dot,Vec.det] <;> grind

theorem image_add (B : Basis) (x y : Vec) (hx : InLattice B x) (hy : InLattice B y) :
    InLattice B (x.add y) := by
  have h := project_lattice B ((unproject B x).add (unproject B y))
  rw [project_add,project_unproject B x hx,project_unproject B y hy] at h
  exact h

theorem image_scale (B : Basis) (x : Vec) (hx : InLattice B x) (m : Int) :
    InLattice B (x.scale m) := by
  have h := project_lattice B ((unproject B x).scale m)
  rw [project_scale,project_unproject B x hx] at h
  exact h

theorem projection_norm (B : Basis) (z : Vec) :
    (project B z).norm=B.A*z.norm := by
  rw [Basis.A,norm_dot_det]
  simp only [Vec.norm,Vec.dot,project,Int.pow_succ,Int.pow_zero,Int.one_mul]

theorem inverse_norm (B : Basis) (p : Vec) (h : InLattice B p) :
    B.A*(unproject B p).norm=p.norm :=
  (projection_norm B _).symm.trans (congrArg Vec.norm (project_unproject B p h))

/-- Lattice points on the vertical line X = u obey one congruence in Y. -/
def RhoClass (B : Basis) (u rho : Int) : Prop := B.A ∣ rho+B.C*u

instance (B : Basis) (u rho : Int) : Decidable (RhoClass B u rho) := by
  unfold RhoClass
  infer_instance

theorem rho_class_mod (B : Basis) (u rho : Int) :
    RhoClass B u rho ↔ rho%B.A=(-B.C*u)%B.A := by
  rw [RhoClass,Int.emod_eq_emod_iff_emod_sub_eq_zero]
  rw [← Int.dvd_iff_emod_eq_zero]
  congr 1
  grind

theorem lattice_iff_rho (B : Basis) (u rho : Int) :
    InLattice B ⟨u,rho⟩ ↔ RhoClass B u rho := by
  change (B.A ∣ u-B.C*rho) ↔ (B.A ∣ rho+B.C*u)
  have gram := B.gram
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul] at gram
  constructor
  · rintro ⟨k,h⟩
    refine ⟨B.C*k+B.D*rho,?_⟩
    grind
  · rintro ⟨k,h⟩
    refine ⟨B.D*u-B.C*k,?_⟩
    grind

def baseOfRho (B : Basis) (u rho : Int) : Vec := unproject B ⟨u,rho⟩

theorem base_projects (B : Basis) (u rho : Int) (h : RhoClass B u rho) :
    project B (baseOfRho B u rho)=⟨u,rho⟩ :=
  project_unproject B _ ((lattice_iff_rho B u rho).mpr h)

theorem base_norm (B : Basis) (u rho : Int) (h : RhoClass B u rho) :
    B.A*(baseOfRho B u rho).norm=u^2+rho^2 := by
  have v := inverse_norm B ⟨u,rho⟩ ((lattice_iff_rho B u rho).mpr h)
  simpa only [Vec.norm,Vec.dot,Int.pow_succ,Int.pow_zero,Int.one_mul] using v

theorem recover_base (B : Basis) (v : Vec) (u : Int) (dot : v.dot B.w=u) :
    baseOfRho B u (B.w.det v)=v := by
  have h : project B v=⟨u,B.w.det v⟩ := Vec.ext dot rfl
  unfold baseOfRho
  rw [← h,unproject_project]

abbrev LatticePoint (B : Basis) := {p : Vec // InLattice B p}

def toLattice (B : Basis) (z : Vec) : LatticePoint B := ⟨project B z,project_lattice B z⟩
def fromLattice (B : Basis) (p : LatticePoint B) : Vec := unproject B p.val

theorem from_to_lattice (B : Basis) (z : Vec) : fromLattice B (toLattice B z)=z :=
  unproject_project B z

theorem to_from_lattice (B : Basis) (p : LatticePoint B) : toLattice B (fromLattice B p)=p :=
  Subtype.ext (project_unproject B p.val p.property)

end CommonProjection
