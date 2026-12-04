import SplitNoTwoSquares3557

namespace FiniteSplit3557

open NestedSplit3557 SplitReflection3557 FreshnessLock3557
open SplitNoTwoSquares3557
open SplitLabels3563 (label)

/-- One certified occurrence of a shift, with its exact square root. -/
structure CertifiedSplit where
  shift : Int
  root : Int
  above32 : 32<shift
  square : root*root=15*(shift-4)*(shift-32)

private theorem index_lt_height (j : Nat) : (j:Int)<height (orbit j) := by
  induction j with
  | zero => decide
  | succ j ih =>
    have h := height_succ j
    omega

private theorem height_on_tail {e k : Nat} (hk : 0<k) (c : CertifiedSplit) :
    c.shift<height (orbit (e+k*c.shift.toNat)) := by
  have ha := Int.toNat_of_nonneg (a:=c.shift) (Int.le_trans (by decide) (Int.le_of_lt c.above32))
  have hb : c.shift.toNat≤k*c.shift.toNat := by
    simpa only [Nat.one_mul] using Nat.mul_le_mul_right c.shift.toNat hk
  have hc := index_lt_height (e+k*c.shift.toNat)
  omega

/-- The returned list follows the input occurrence-for-occurrence. Every row
    has a fixed prime and exact odd depth on the same nonempty subprogression.
    Its primes are pairwise distinct and avoid the original forbidden list. -/
theorem finite_lift (shifts : List CertifiedSplit) {e k : Nat} (hk : 0<k)
    (forbidden : List Nat) (P : Nat → Prop) (hP : ∀ r, P (e+k*r)) :
    ∃ (i h : Nat) (rows : List (CertifiedSplit × InertMark)), 0<h ∧
      rows.map Prod.fst=shifts ∧
      rows.Pairwise (fun a b => a.2.prime≠b.2.prime) ∧
      (∀ row ∈ rows, row.2.prime∉forbidden) ∧
      ∀ r, P (e+k*(i+h*r)) ∧
        ∀ row ∈ rows, row.2.Holds row.1.shift (e+k*(i+h*r)) := by
  induction shifts generalizing e k forbidden P with
  | nil =>
    refine ⟨0,1,[],by decide,rfl,by simp,by simp,?_⟩
    intro r
    exact ⟨by simpa using hP r,by simp⟩
  | cons c cs ih =>
    let tail := c.shift.toNat
    let E := e+k*tail
    have hE : c.shift<height (orbit E) := height_on_tail hk c
    have hPE (r : Nat) : P (E+k*r) := by
      change P ((e+k*tail)+k*r)
      simpa only [Nat.mul_add,Nat.add_assoc] using hP (tail+r)
    obtain ⟨i₁,h₁,w,hh₁,hfresh,hmarks⟩ :=
      add_lock (e:=E) (k:=k) forbidden P c.above32 c.square hE hk hPE
    let E₁ := E+k*i₁
    let K₁ := k*h₁
    have hk₁ : 0<K₁ := Nat.mul_pos hk hh₁
    have hQ (r : Nat) : P (E₁+K₁*r) ∧ w.Holds c.shift (E₁+K₁*r) := by
      change P ((E+k*i₁)+(k*h₁)*r) ∧ w.Holds c.shift ((E+k*i₁)+(k*h₁)*r)
      rw [flatten]
      exact hmarks r
    obtain ⟨i₂,h₂,rows,hh₂,hmap,hpair,houtside,hholds⟩ :=
      ih hk₁ (w.prime::forbidden) (fun j => P j ∧ w.Holds c.shift j) hQ
    let I := tail+(i₁+h₁*i₂)
    let H := h₁*h₂
    have address (r : Nat) : E₁+K₁*(i₂+h₂*r)=e+k*(I+H*r) := by
      simp only [E₁,K₁,E,I,H,Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]
    refine ⟨I,H,(c,w)::rows,Nat.mul_pos hh₁ hh₂,?_,?_,?_,?_⟩
    · simp only [List.map_cons,hmap]
    · apply List.pairwise_cons.mpr
      exact ⟨fun row hr => (List.ne_of_not_mem_cons (houtside row hr)).symm,hpair⟩
    · intro row hr
      rcases List.mem_cons.mp hr with rfl | hr
      · exact hfresh
      · exact List.not_mem_of_not_mem_cons (houtside row hr)
    · intro r
      obtain ⟨⟨hp,hw⟩,htail⟩ := hholds r
      rw [address] at hp hw htail
      refine ⟨hp,?_⟩
      intro row hr
      rcases List.mem_cons.mp hr with rfl | hr
      · exact hw
      · exact htail row hr

def originalThree : List CertifiedSplit :=
  [⟨label 2 2,30,by decide,by decide⟩,
   ⟨label 3 2,120,by decide,by decide⟩,
   ⟨label 6 2,2850,by decide,by decide⟩]

theorem original_three_values :
    originalThree.map CertifiedSplit.shift=([34,52,754] : List Int) := by decide

/-- An exact specialization to the three classified labels, using the list
    construction and the integer-square obstruction on each row. -/
theorem original_three_lift {e k : Nat} (hk : 0<k)
    (forbidden : List Nat) (P : Nat → Prop) (hP : ∀ r, P (e+k*r)) :
    ∃ (i h : Nat) (rows : List (CertifiedSplit × InertMark)), 0<h ∧
      rows.map (fun row => row.1.shift)=([34,52,754] : List Int) ∧
      rows.Pairwise (fun a b => a.2.prime≠b.2.prime) ∧
      (∀ row ∈ rows, row.2.prime∉forbidden) ∧
      ∀ r, P (e+k*(i+h*r)) ∧
        Excluded 34 (e+k*(i+h*r)) ∧ Excluded 52 (e+k*(i+h*r)) ∧
        Excluded 754 (e+k*(i+h*r)) := by
  obtain ⟨i,h,rows,hh,hmap,hpair,houtside,hrows⟩ := finite_lift originalThree hk forbidden P hP
  have hvalues : rows.map (fun row => row.1.shift)=([34,52,754] : List Int) := by
    rw [← original_three_values,← hmap,List.map_map]
    rfl
  refine ⟨i,h,rows,hh,hvalues,hpair,houtside,?_⟩
  intro r
  obtain ⟨hr,hw⟩ := hrows r
  have he (s : Int) (hs : s ∈ ([34,52,754] : List Int)) : Excluded s (e+k*(i+h*r)) := by
    rw [← hvalues] at hs
    obtain ⟨row,hmem,hshift⟩ := List.mem_map.mp hs
    exact hshift ▸ mark_excludes (hw row hmem)
  exact ⟨hr,he 34 (by decide),he 52 (by decide),he 754 (by decide)⟩

end FiniteSplit3557

#print axioms FiniteSplit3557.finite_lift
#print axioms FiniteSplit3557.original_three_values
#print axioms FiniteSplit3557.original_three_lift
