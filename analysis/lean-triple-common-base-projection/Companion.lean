import Lattice
import Pivot

namespace CommonProjection

open RankOneLine RankTwoPivot

/-- All these companions give the same projection lattice. -/
def shear (B : Basis) (ell : Int) : Basis := by
  refine ⟨B.w,B.q.add (B.w.scale ell),?_⟩
  have h := B.det_one
  unfold Vec.det at h
  simp only [Vec.det,Vec.add,Vec.scale]
  grind

theorem shear_C (B : Basis) (ell : Int) : (shear B ell).C=B.C+ell*B.A := by
  simp only [shear,Basis.C,Basis.A,Vec.add,Vec.scale,Vec.dot,Vec.norm]
  grind

theorem shear_lattice (B : Basis) (ell : Int) (x : Vec) :
    InLattice (shear B ell) x ↔ InLattice B x := by
  unfold InLattice
  rw [shear_C]
  change (B.A ∣ x.x-(B.C+ell*B.A)*x.y) ↔ B.A ∣ x.x-B.C*x.y
  constructor
  · rintro ⟨k,h⟩
    exact ⟨k+ell*x.y,by grind⟩
  · rintro ⟨k,h⟩
    exact ⟨k-ell*x.y,by grind⟩

theorem shear_rho (B : Basis) (ell u rho : Int) :
    RhoClass (shear B ell) u rho ↔ RhoClass B u rho := by
  rw [← lattice_iff_rho,← lattice_iff_rho,shear_lattice]

theorem shear_unproject (B : Basis) (ell : Int) (p : Vec) (h : InLattice B p) :
    unproject (shear B ell) p=unproject B p := by
  apply project_injective B
  have eq := project_unproject (shear B ell) p ((shear_lattice B ell p).mpr h)
  change project B (unproject (shear B ell) p)=p at eq
  exact eq.trans (project_unproject B p h).symm

theorem shear_coordinates (B : Basis) (ell : Int) (z : Vec) :
    (shear B ell).coordinates z=((B.coordinates z).1-ell*(B.coordinates z).2,(B.coordinates z).2) := by
  apply Prod.ext
  · simp only [Basis.coordinates,shear,Vec.det,Vec.add,Vec.scale]
    grind
  · rfl

theorem shear_vector (B : Basis) (ell a b : Int) :
    (shear B ell).vector (a-ell*b) b=B.vector a b := by
  apply Vec.ext <;> simp only [Basis.vector,shear,Vec.add,Vec.scale] <;> grind

theorem companion_is_shear (B : Basis) (q' : Vec) (h : B.w.det q'=1) :
    ∃ ell : Int, q'=(shear B ell).q := by
  have det0 : B.w.det (q'.sub B.q)=0 := by
    have hq := B.det_one
    simp only [Vec.det,Vec.sub] at h hq ⊢
    grind
  let ell := B.dualW.dot (q'.sub B.q)
  have diff : q'.sub B.q=B.w.scale ell :=
    parallel_multiple B.w B.dualW _ B.dual_dot_w det0
  exact ⟨ell,by change q'=B.q.add (B.w.scale ell); rw [← diff,Vec.add_sub]⟩

theorem numerator_gap (p : Pivot) (a b : Int) :
    p.numerator a b=p.h₂-(p.B.vector a b).norm-2*a*p.u₀ := by
  rw [p.B.vector_norm]
  unfold Pivot.numerator Pivot.L₁
  grind

def shiftCompanion (p : Pivot) (ell : Int) : Pivot :=
  ⟨shear p.B ell,p.g,p.h₁,p.h₂,p.u₀,p.g_pos,p.first⟩

theorem shifted_numerator (p : Pivot) (ell a b : Int) :
    (shiftCompanion p ell).numerator (a-ell*b) b=p.numerator a b+(2*b)*(ell*p.u₀) := by
  rw [numerator_gap,numerator_gap]
  change p.h₂-((shear p.B ell).vector (a-ell*b) b).norm-2*(a-ell*b)*p.u₀=
    p.h₂-(p.B.vector a b).norm-2*a*p.u₀+(2*b)*(ell*p.u₀)
  rw [shear_vector]
  grind

theorem shifted_full (p : Pivot) (ell a b : Int) :
    (shiftCompanion p ell).Full (a-ell*b) b ↔ p.Full a b := by
  unfold Pivot.Full
  rw [full_signed,full_signed]
  apply Int.dvd_iff_dvd_of_dvd_sub
  refine ⟨ell*p.u₀,?_⟩
  rw [shifted_numerator]
  omega

end CommonProjection
