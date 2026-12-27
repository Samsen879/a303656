module

public import A303656lean.RatioKernel
public import A303656lean.PairExample
public import A303656lean.PlusExample

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid AC.Ratio

def skew : Shape := ⟨1,5,by decide,by decide⟩

theorem skew_reduced : skew.reduced := by decide

theorem shape31 :
    p31.grid.shape = skew ∧ p31.grid.n = 3 ∧ p31.grid.D = 15 ∧
    p31.grid.top = 5 ∧ p31.grid.exponent 5 = 0 ∧ p31.grid.rest 5 = 3 ∧
    p31.grid.remD 5 = 3 := by
  obtain ⟨hs,hn⟩ := p31.grid.shape_unique (n := 3) skew_reduced.2.2 periods31.1 periods31.2
  have hD : p31.grid.D = 15 := by rw [shape_D,hs,hn]; rfl
  have hf := Nat.factorization_eq_zero_of_not_dvd (by decide : ¬5 ∣ 3)
  refine ⟨hs,hn,hD,?_,by rw [exponent,hn,hf],?_,?_⟩
  · rw [top_largest,hD,show 15 = Lines.M.D by decide,← top_largest,Lines.top15]
  · rw [rest,hn,hf]; rfl
  · rw [remD_eq,hD,Lines.fac15]; rfl

theorem Y1_example :
    p31 ∈ skew.Y1set 3 3 ∧ p31.grid.shape = skew ∧
    p31.grid.n = 3 ∧ flat.C 3 9 = 1 ∧ p7 ∉ flat.Y1set 3 9 := by
  refine ⟨(Shape.Y1_mem _ _ (by decide : 0 < 3)).mpr ⟨by decide,periods31⟩,
    shape31.1,shape31.2.1,?_,?_⟩
  · rw [Shape.Y1 _ _ (by decide : 0 < 9),Shape.entries,dite_eq_left (by decide)]
    exact inversion9.2.2.1
  · rw [Shape.Y1_mem _ _ (by decide : 0 < 9)]
    simp [periods7.1,flat]

theorem layer31 : p31.grid ∈ layer 15 5 skew 3 := by
  obtain ⟨hs,_,hd,ht,_,hr,_⟩ := shape31
  exact mem_layer.mpr ⟨mem_cells.mpr ⟨p31.valid,hd.le⟩,ht,hs,hr⟩

theorem shape7 : p7.grid.shape = flat ∧ p7.grid.n = 3 :=
  p7.grid.shape_unique flat_reduced.2.2 periods7.1 periods7.2

theorem shape19 : p19.grid.shape = flat ∧ p19.grid.n = 9 :=
  p19.grid.shape_unique flat_reduced.2.2 periods19.1 periods19.2

theorem layer719 : ∀ p ∈ both, p.grid ∈ layer 9 3 flat 1 := by
  have r₁ : p7.grid.rest 3 = 1 := by
    rw [rest,shape7.2,(by decide : Nat.Prime 3).factorization_self]
    rfl
  have r₂ : p19.grid.rest 3 = 1 := by rw [rest,shape19.2,fac9]; rfl
  intro p hp
  rcases mem_insert.mp hp with h|h
  · subst p
    exact mem_layer.mpr ⟨mem_cells.mpr ⟨p7.valid,by rw [D7]; decide⟩,top7,shape7.1,r₁⟩
  · obtain rfl := mem_singleton.mp h
    exact mem_layer.mpr ⟨mem_cells.mpr ⟨p19.valid,D19.le⟩,top19,shape19.1,r₂⟩

theorem Y2_example :
    0 ∈ js skew 15 5 3 ∧ W 15 5 (count (multiplicity {p31})) skew 3 = 4/45 ∧
    1 ∈ js flat 9 3 1 ∧ 2 ∈ js flat 9 3 1 ∧
    W 9 3 (count (multiplicity both)) flat 1 = 4/9 := by
  have h5 : 5 ∈ heads 15 := mem_heads.mpr (by decide)
  have h3 : 3 ∈ heads 9 := mem_heads.mpr (by decide)
  have e1 := exponent_mem (by decide : Nat.Prime 3) (layer719 p7 (by simp [both]))
  have e2 := exponent_mem (by decide : Nat.Prime 3) (layer719 p19 (by simp [both]))
  have e0 := exponent_mem (by decide : Nat.Prime 5) layer31
  rw [exponent,shape7.2,(by decide : Nat.Prime 3).factorization_self] at e1
  rw [exponent,shape19.2,fac9] at e2
  rw [shape31.2.2.2.2.1] at e0
  refine ⟨e0,?_,e1,e2,?_⟩
  · rw [W_whole skew_reduced h5 (mem_lows.mpr (by decide : Odd 3 ∧ 3 ≤ 15 ∧ ¬5 ∣ 3))
      (by simpa using layer31),sum_singleton,shape31.2.2.2.2.2.2,threeI]
    have he : p31.grid.H = 15 := by rw [shape_H,shape31.1,shape31.2.1]; rfl
    rw [he]
    norm_num
  · rw [W_whole flat_reduced h3 (mem_lows.mpr (by decide)) layer719,both,
      sum_insert (by simp [ne719]),sum_singleton,remD,remD,low7,low19,square7,sq19]
    norm_num [D,H,square3,square9]

end AC.Small
