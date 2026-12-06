import Geometry

namespace RankOneLine

structure Gaps where
  m₁ : Int
  m₂ : Int
  h₁ : Int
  h₂ : Int
  deriving Repr

def Gaps.Nontrivial (g : Gaps) : Prop := g.m₁≠0 ∧ g.m₂≠0 ∧ g.m₁≠g.m₂

def Gaps.Realizes (g : Gaps) (w v : Vec) : Prop :=
  (v.add (w.scale g.m₁)).norm-v.norm=g.h₁ ∧
    (v.add (w.scale g.m₂)).norm-v.norm=g.h₂

def Gaps.Cross (g : Gaps) (A : Int) : Prop :=
  g.m₁*g.h₂-g.m₂*g.h₁=(g.m₁*g.m₂)*(g.m₂-g.m₁)*A

/-- The line dot coordinate is q, so the paper's b is exactly 2*q. -/
def Gaps.Certificate (g : Gaps) (A q : Int) : Prop :=
  g.h₁=g.m₁*(2*q+g.m₁*A) ∧ g.Cross A

theorem Gaps.factorizations (g : Gaps) (w v : Vec) (valid : g.Realizes w v) :
    g.h₁=g.m₁*(2*(v.dot w)+g.m₁*w.norm) ∧ g.h₂=g.m₂*(2*(v.dot w)+g.m₂*w.norm) := by
  exact ⟨valid.1.symm.trans (multiple_gap v w _),valid.2.symm.trans (multiple_gap v w _)⟩

theorem Gaps.cross_of_factors (g : Gaps) (A q : Int)
    (p : g.h₁=g.m₁*(2*q+g.m₁*A)) (r : g.h₂=g.m₂*(2*q+g.m₂*A)) :
    g.Cross A := by
  unfold Gaps.Cross
  rw [p,r]
  grind

theorem Gaps.divisor_and_cross (g : Gaps) (w v : Vec) (valid : g.Realizes w v) :
    g.m₁ ∣ g.h₁ ∧ g.m₂ ∣ g.h₂ ∧ g.Certificate w.norm (v.dot w) := by
  obtain ⟨p,r⟩ := g.factorizations w v valid
  exact ⟨⟨_,p⟩,⟨_,r⟩,p,g.cross_of_factors _ _ p r⟩

theorem Gaps.second_of_certificate (g : Gaps) (A q : Int) (nonzero : g.m₁≠0)
    (cert : g.Certificate A q) : g.h₂=g.m₂*(2*q+g.m₂*A) := by
  have h : g.m₁*g.h₂=g.m₁*(g.m₂*(2*q+g.m₂*A)) := by
    have hc := cert.2
    unfold Gaps.Cross at hc
    rw [cert.1] at hc
    grind
  exact Int.eq_of_mul_eq_mul_left nonzero h

theorem Gaps.signed_quotients (g : Gaps) (w v : Vec) (valid : g.Realizes w v)
    (nonzero : g.Nontrivial) :
    g.h₁/g.m₁=2*(v.dot w)+g.m₁*w.norm ∧ g.h₂/g.m₂=2*(v.dot w)+g.m₂*w.norm := by
  obtain ⟨p,r⟩ := g.factorizations w v valid
  exact ⟨by rw [p,Int.mul_ediv_cancel_left _ nonzero.1],
    by rw [r,Int.mul_ediv_cancel_left _ nonzero.2.1]⟩

theorem Gaps.certificate_unique (g : Gaps) (nz : g.Nontrivial) {A q A' q' : Int}
    (a : g.Certificate A q) (b : g.Certificate A' q') : A=A' ∧ q=q' := by
  have m : (g.m₁*g.m₂)*(g.m₂-g.m₁)≠0 :=
    Int.mul_ne_zero (Int.mul_ne_zero nz.1 nz.2.1) (by have h := nz.2.2; omega)
  have hc : ((g.m₁*g.m₂)*(g.m₂-g.m₁))*A=((g.m₁*g.m₂)*(g.m₂-g.m₁))*A' :=
    a.2.symm.trans b.2
  have e := Int.eq_of_mul_eq_mul_left m hc
  have f := Int.eq_of_mul_eq_mul_left nz.1 (a.1.symm.trans b.1)
  rw [e] at f
  exact ⟨e,by omega⟩

theorem Gaps.realizes_iff_dot (g : Gaps) (w v : Vec) (q : Int) (nz : g.m₁≠0)
    (cert : g.Certificate w.norm q) : g.Realizes w v ↔ v.dot w=q := by
  constructor
  · intro valid
    have h := Int.eq_of_mul_eq_mul_left nz ((g.factorizations w v valid).1.symm.trans cert.1)
    omega
  · intro h
    unfold Gaps.Realizes
    rw [multiple_gap,multiple_gap,h,← cert.1,← g.second_of_certificate _ _ nz cert]
    exact ⟨rfl,rfl⟩

theorem Gaps.realizes_on_line (g : Gaps) (w u : Vec) (q z : Int) (one : u.dot w=1)
    (nz : g.m₁≠0) (cert : g.Certificate w.norm q) : g.Realizes w (line w u q z) :=
  (g.realizes_iff_dot w _ q nz cert).mpr (line_dot w u q z one)

theorem Gaps.unique_line_parameter (g : Gaps) (w u v : Vec) (q : Int)
    (one : u.dot w=1) (nz : g.m₁≠0) (cert : g.Certificate w.norm q)
    (valid : g.Realizes w v) :
    ∃ z : Int, line w u q z=v ∧ ∀ z' : Int, line w u q z'=v → z'=z := by
  refine ⟨u.det v,line_parameter w u v q one ((g.realizes_iff_dot w v q nz cert).mp valid),?_⟩
  intro z hz
  rw [← hz,parameter_line w u q z one]

theorem Gaps.nontrivial_of_distinct_gaps (g : Gaps) (w v : Vec) (valid : g.Realizes w v)
    (h₁ : g.h₁≠0) (h₂ : g.h₂≠0) (distinct : g.h₁≠g.h₂) : g.Nontrivial := by
  obtain ⟨p,r⟩ := g.factorizations w v valid
  refine ⟨?_,?_,?_⟩
  · intro m
    exact h₁ (by simpa [m] using p)
  · intro m
    exact h₂ (by simpa [m] using r)
  · intro eq
    apply distinct
    rw [p,r,eq]

end RankOneLine
