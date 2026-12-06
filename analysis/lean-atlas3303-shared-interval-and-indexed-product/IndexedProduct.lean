import PartnerWindow

namespace IndexedProduct

open PartnerWindow

/-- Disjointness concerns addresses. Factor values attached to distinct
addresses may coincide. -/
def Disjoint (a b : List Int) : Prop :=
  ∀ x ∈ a, x ∉ b

theorem flattened_nodup {xs : List (List Int)}
    (hn : ∀ s ∈ xs, s.Nodup) (hd : xs.Pairwise Disjoint) :
    xs.flatten.Nodup := by
  rw [List.nodup_iff_pairwise_ne,List.pairwise_flatten]
  refine ⟨hn,?_⟩
  apply List.Pairwise.imp ?_ hd
  intro a b hab x hx y hy hxy
  exact hab x hx (hxy ▸ hy)

theorem unit_of_dvd {a b m : Int} (hab : a ∣ b) (hunit : Int.gcd (b%m) m = 1) :
    Int.gcd (a%m) m = 1 := by
  apply Int.gcd_eq_one_iff.2
  intro c ha hm
  have haf := Int.dvd_add (Int.dvd_trans hm (Int.dvd_self_sub_emod (x := a) (m := m))) ha
  rw [show a-a%m+a%m = a by omega] at haf
  have hbf := Int.dvd_trans haf hab
  have hbr := Int.dvd_add (Int.dvd_trans hm (Int.dvd_emod_sub_self (x := b) (m := m))) hbf
  rw [show b%m-b+b = b%m by omega] at hbr
  exact Int.gcd_eq_one_iff.1 hunit c hbr hm

theorem disjoint_unit {parent : List Int} {tiles : List (List Int)}
    (hn : ∀ s ∈ tiles, s.Nodup) (hd : tiles.Pairwise Disjoint)
    (hs : ∀ s ∈ tiles, ∀ x ∈ s, x ∈ parent)
    (f : Int → Int) (m : Int)
    (hu : Int.gcd (ClippedCRT.productOn f parent % m) m = 1) :
    Int.gcd (ClippedCRT.productOn f tiles.flatten % m) m = 1 := by
  have hsub : ∀ x ∈ tiles.flatten, x ∈ parent := by
    intro x hx
    obtain ⟨tile,ht,hx⟩ := List.mem_flatten.1 hx
    exact hs tile ht x hx
  exact unit_of_dvd
    (ClippedCRT.product_dvd_of_subset (flattened_nodup hn hd) hsub) hu

theorem clipped_unit (parent : Bounds) (clips : List Bounds) (r D : Int) (hD : 0 < D)
    (inside : ∀ w ∈ clips, parent.lo ≤ w.lo ∧ w.hi ≤ parent.hi)
    (separate : clips.Pairwise (fun a b => a.hi < b.lo))
    (f : Int → Int) (m : Int)
    (hu : Int.gcd (ClippedCRT.productOn f (parent.points r D) % m) m = 1) :
    Int.gcd (ClippedCRT.productOn f (clips.map (fun w => w.points r D)).flatten % m) m = 1 := by
  apply disjoint_unit _ _ _ f m hu
  · intro s hs
    obtain ⟨w,_,rfl⟩ := List.mem_map.1 hs
    exact points_nodup w r D hD
  · apply separate.map
    intro a b gap x ha hb
    have h1 := (ClippedCRT.mem_clip_iff hD).1 ha
    have h2 := (ClippedCRT.mem_clip_iff hD).1 hb
    omega
  · intro s hs x hx
    obtain ⟨w,hw,rfl⟩ := List.mem_map.1 hs
    have h := (ClippedCRT.mem_clip_iff hD).1 hx
    have hp := inside w hw
    exact (ClippedCRT.mem_clip_iff hD).2 ⟨by omega,by omega,h.2.2⟩

theorem common_factor_excluded {xs : List Int} {f : Int → Int} {m x g : Int}
    (hx : x ∈ xs) (hg : 1 < g) (hm : g ∣ m) (hf : g ∣ f x)
    (hu : Int.gcd (ClippedCRT.productOn f xs % m) m = 1) : False := by
  have hd := ClippedCRT.product_dvd_of_subset (f := f) (xs := [x]) (ys := xs)
    (by simp) (by intro y hy; simpa using List.mem_singleton.1 hy ▸ hx)
  have he : f x ∣ ClippedCRT.productOn f xs := by
    simpa [ClippedCRT.productOn] using hd
  have hh := Int.dvd_add (Int.dvd_trans hm (Int.dvd_emod_sub_self (x := ClippedCRT.productOn f xs)
    (m := m))) (Int.dvd_trans hf he)
  rw [show ClippedCRT.productOn f xs % m-ClippedCRT.productOn f xs+
    ClippedCRT.productOn f xs = ClippedCRT.productOn f xs % m by omega] at hh
  have h1 := Int.gcd_eq_one_iff.1 hu g hh hm
  have h2 := Int.le_of_dvd (by decide : 0 < (1 : Int)) h1
  omega

/-- This is the transfer rule for a factor in one of a family's clipped
subranges. The parent unit is a premise of the theorem. -/
theorem clipped_exclusion (parent : Bounds) (clips : List Bounds) (r D : Int) (hD : 0 < D)
    (inside : ∀ w ∈ clips, parent.lo ≤ w.lo ∧ w.hi ≤ parent.hi)
    (separate : clips.Pairwise (fun a b => a.hi < b.lo))
    (f : Int → Int) (m : Int)
    (hu : Int.gcd (ClippedCRT.productOn f (parent.points r D) % m) m = 1)
    {w : Bounds} (hw : w ∈ clips) {x g : Int} (hx : x ∈ w.points r D)
    (hg : 1 < g) (hm : g ∣ m) (hf : g ∣ f x) : False := by
  have hmem : x ∈ (clips.map (fun t => t.points r D)).flatten :=
    List.mem_flatten.2 ⟨w.points r D,List.mem_map.2 ⟨w,hw,rfl⟩,hx⟩
  exact common_factor_excluded hmem hg hm hf
    (clipped_unit parent clips r D hD inside separate f m hu)

theorem repeated_values_control :
    ClippedCRT.productOn (fun _ => 2) ([([0] : List Int),[1]].flatten) % 5 = 4 ∧
    ¬ Disjoint [0] [0] ∧ Disjoint [0] [1] := by
  refine ⟨by decide,?_,?_⟩
  · exact fun h => h 0 (by simp) (by simp)
  · simp [Disjoint]

end IndexedProduct

#print axioms IndexedProduct.flattened_nodup
#print axioms IndexedProduct.unit_of_dvd
#print axioms IndexedProduct.disjoint_unit
#print axioms IndexedProduct.clipped_unit
#print axioms IndexedProduct.common_factor_excluded
#print axioms IndexedProduct.clipped_exclusion
#print axioms IndexedProduct.repeated_values_control
