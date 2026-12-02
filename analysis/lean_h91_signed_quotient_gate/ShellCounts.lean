import SignedGate

namespace SignedGate

open AffineCycle

/-- Same gate, and the child's generating progression refines the parent's. -/
theorem accepts_refinement {parent child : Gate} {L U x : Int}
    (hPeriod : (parent.stride : Int) ∣ (child.stride : Int))
    (hAlign : Congr parent.stride child.origin parent.origin)
    (hMod : child.modulus = parent.modulus) (hTarget : child.target = parent.target)
    (hx : child.accepts L U x) : parent.accepts L U x := by
  obtain ⟨hL,hU,hxC,hg⟩ := hx
  have hg' : Congr parent.modulus x parent.target := by rwa [hMod,hTarget] at hg
  have hd := Int.dvd_add (Int.dvd_trans hPeriod (congr_iff_dvd.mp hxC)) (congr_iff_dvd.mp hAlign)
  have hP : Congr parent.stride x parent.origin := congr_iff_dvd.mpr (by
    rwa [show x-parent.origin=(x-child.origin)+(child.origin-parent.origin) by omega])
  exact ⟨hL,hU,hP,hg'⟩

theorem difference_length {parent child : List Int} (hp : parent.Nodup) (hc : child.Nodup)
    (hSub : child ⊆ parent) :
    (parent.filter (fun x => !child.contains x)).length = parent.length-child.length := by
  let inside := parent.filter child.contains
  have hi : inside.Nodup := hp.sublist List.filter_sublist
  have hm (x : Int) : x ∈ inside ↔ x ∈ child := by
    simp only [inside,List.mem_filter,List.contains_iff_mem]
    exact ⟨And.right,fun h => ⟨hSub h,h⟩⟩
  have hPerm : inside.Perm child := List.perm_iff_count.mpr (fun x => by
    by_cases hx : x ∈ inside
    · rw [hi.count,hc.count,if_pos hx,if_pos ((hm x).mp hx)]
    · rw [hi.count,hc.count,if_neg hx,if_neg (fun h => hx ((hm x).mpr h))])
  have hLen := hPerm.length_eq
  have hPart := List.length_eq_countP_add_countP (l := parent) child.contains
  rw [List.countP_eq_length_filter, List.countP_eq_length_filter] at hPart
  have hBool : (fun x : Int => decide (¬ child.contains x = true)) = fun x => !child.contains x := by
    funext x
    cases child.contains x <;> decide
  rw [hBool] at hPart
  change parent.length = inside.length+(parent.filter (fun x => !child.contains x)).length at hPart
  omega

/-- Computing the parent and child gate counts suffices to count the shell. -/
theorem shell_count {parent child : Gate} {i j L U : Int} {P C : Nat}
    (hP : checkedCount parent i L U = some P) (hC : checkedCount child j L U = some C)
    (hSub : ∀ x, child.accepts L U x → parent.accepts L U x) :
    ((parent.hits i L U).filter (fun x => !(child.hits j L U).contains x)).length = P-C := by
  obtain ⟨hnP,hLenP,hmP⟩ := checked_count_sound hP
  obtain ⟨hnC,hLenC,hmC⟩ := checked_count_sound hC
  have hs : child.hits j L U ⊆ parent.hits i L U := fun {x} hx =>
    (hmP x).mpr (hSub x ((hmC x).mp hx))
  rw [difference_length hnP hnC hs,hLenP,hLenC]

/-- Cross-shell overlap is computed from the four parent/child intersections. -/
theorem cross_shell_counts {domain : List Int} {P C Q D : Int → Bool}
    (hC : ∀ x ∈ domain, C x = true → P x = true)
    (hD : ∀ x ∈ domain, D x = true → Q x = true) :
    (domain.filter (fun x => (P x && !C x) && (Q x && !D x))).length +
        (domain.filter (fun x => C x && Q x)).length +
        (domain.filter (fun x => P x && D x)).length =
      (domain.filter (fun x => P x && Q x)).length +
        (domain.filter (fun x => C x && D x)).length := by
  induction domain with
  | nil => rfl
  | cons x xs ih =>
    have hc := hC x List.mem_cons_self
    have hd := hD x List.mem_cons_self
    have hRest := ih (fun y hy => hC y (List.mem_cons_of_mem _ hy))
      (fun y hy => hD y (List.mem_cons_of_mem _ hy))
    cases hc' : C x <;> cases hp' : P x <;> cases hd' : D x <;> cases hq' : Q x <;>
      simp [hc',hp',hd',hq'] at hc hd ⊢ <;> omega

end SignedGate
