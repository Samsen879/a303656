import Native3660

namespace ImprovedPanel3665

open OrderBox Native3660

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

def six23 : List Clock :=
  [⟨23,4,[⟨4,[]⟩,⟨3,[⟨3,0⟩]⟩]⟩,
   ⟨23,7,[⟨4,[⟨2,0⟩]⟩,⟨3,[⟨3,0⟩]⟩]⟩]

def six107 : List Clock :=
  [⟨107,18,[⟨27,[⟨3,2⟩]⟩]⟩,
   ⟨107,8,[⟨27,[⟨3,0⟩]⟩]⟩]

def sixMenu (both : Bool) : List Clock :=
  (shift6++six23) ++ (if both then six107 else [])

theorem added_address_lock :
    native_addresses six23=[(23,12,4),(23,12,7)] ∧
    native_addresses six107=[(107,27,18),(107,27,8)] := ⟨rfl,rfl⟩

def candidateRoutes (both : Bool) : List Route :=
  shift2.flatMap fun a => (sixMenu both).flatMap fun b => shift10.map fun c => (a,b,c)

def distinctPrimes (r : Route) : Bool :=
  decide (r.1.p ≠ r.2.1.p ∧ r.1.p ≠ r.2.2.p ∧ r.2.1.p ≠ r.2.2.p)

def keptRoutes (both : Bool) : List Route :=
  (candidateRoutes both).filter fun r => distinctPrimes r && r.compatible

def boxes (both : Bool) : List Box := (keptRoutes both).map Native3660.Route.box

theorem no_same_prime {both : Bool} {r : Route} (h : r∈keptRoutes both) :
    r.2.1.p≠r.2.2.p := by
  have hd := (List.mem_filter.mp h).2
  simp only [Bool.and_eq_true,distinctPrimes,decide_eq_true_eq] at hd
  exact hd.1.2.2

/-- A common prime for shifts 6 and 10 would have to divide their
    literal residual difference. -/
theorem same_prime_impossible {p x : Int} (hp : ¬ p∣4) :
    ¬ (p∣x-6) ∨ ¬ (p∣x-10) := by
  by_cases h : p∣x-6
  · right
    intro h'
    have hd := Int.dvd_sub h h'
    have he : (x-6)-(x-10)=4 := by omega
    exact hp (he ▸ hd)
  · exact Or.inl h

theorem collision_control :
    let r : Route := (⟨211,56,[⟨106,[]⟩]⟩,⟨107,18,[⟨27,[]⟩]⟩,⟨107,1,[⟨27,[]⟩]⟩)
    distinctPrimes r=false ∧ ∀ x : Int, ¬ ((107:Int)∣x-6) ∨ ¬ ((107:Int)∣x-10) :=
  ⟨rfl,fun _ => same_prime_impossible (by decide)⟩

def basis23 : List Nat := [423,1551,2127,4717]
def basisBoth : List Nat := [423,1551,4717,19143,99969]

theorem all_calibrated (both : Bool) :
    ((shift2++sixMenu both)++shift10).all (fun c => check c.phase c.parts)=true := by
  cases both <;> decide

private theorem allows_append (a b : Box) (k : Nat) :
    Allows (a++b) k ↔ Allows a k ∧ Allows b k := by
  unfold Allows
  constructor
  · intro h
    exact ⟨fun c hc => h c (List.mem_append.mpr (Or.inl hc)),
      fun c hc => h c (List.mem_append.mpr (Or.inr hc))⟩
  · rintro ⟨h1,h2⟩ c hc
    exact (List.mem_append.mp hc).elim (h1 c) (h2 c)

theorem exact_box {both : Bool} {r : Route} (hr : r∈keptRoutes both) (k : Nat) :
    Allows (Native3660.Route.box r) k ↔ ScalarAllowed r k := by
  obtain ⟨a,b,c⟩ := r
  have h := (List.mem_filter.mp hr).1
  obtain ⟨_,hx,hxy⟩ := List.mem_flatMap.mp h
  obtain ⟨_,hy,hyz⟩ := List.mem_flatMap.mp hxy
  obtain ⟨_,hz,he⟩ := List.mem_map.mp hyz
  cases he
  have hc := List.all_eq_true.mp (all_calibrated both)
  have h1 := hc a (List.mem_append.mpr (Or.inl (List.mem_append.mpr (Or.inl hx))))
  have h2 := hc b (List.mem_append.mpr (Or.inl (List.mem_append.mpr (Or.inr hy))))
  have h3 := hc c (List.mem_append.mpr (Or.inr hz))
  simp only [Native3660.Route.box,ScalarAllowed,Clock.h,allows_append,
    caps_exact h1,caps_exact h2,caps_exact h3,and_assoc]

def Admits (both : Bool) (k : Nat) : Prop := ∃ r∈keptRoutes both, ScalarAllowed r k

theorem compiler_correct (both : Bool) (k : Nat) :
    Hits (compile (boxes both)) k ↔ ¬ Admits both k := by
  have h : Admitted (boxes both) k ↔ Admits both k := by
    constructor
    · rintro ⟨b,hb,ha⟩
      obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hb
      exact ⟨r,hr,(exact_box hr k).mp ha⟩
    · rintro ⟨r,hr,ha⟩
      exact ⟨_,List.mem_map_of_mem hr,(exact_box hr k).mpr ha⟩
  rw [← h]
  exact compile_correct _ _

theorem reduced23 : compile (boxes false)=[4717,2127,423,1551] := rfl
theorem reducedBoth : compile (boxes true)=[4717,99969,19143,423,1551] := rfl

theorem basis23_correct (k : Nat) : Hits basis23 k ↔ ¬ Admits false k := by
  rw [← compiler_correct,reduced23]
  simp only [basis23,Hits,List.mem_cons,List.not_mem_nil,or_comm,or_left_comm,or_assoc]

theorem basisBoth_correct (k : Nat) : Hits basisBoth k ↔ ¬ Admits true k := by
  rw [← compiler_correct,reducedBoth]
  simp only [basisBoth,Hits,List.mem_cons,List.not_mem_nil,or_comm,or_left_comm,or_assoc]

theorem admit23_extends {k : Nat} (h : Admits false k) : Admits true k := by
  obtain ⟨r,hr,hk⟩ := h
  obtain ⟨hm,hcheck⟩ := List.mem_filter.mp hr
  obtain ⟨a,ha,hmore⟩ := List.mem_flatMap.mp hm
  obtain ⟨b,hb,hab⟩ := List.mem_flatMap.mp hmore
  have hb' : b∈sixMenu true := by
    simp only [sixMenu,Bool.false_eq_true,if_false,List.append_nil] at hb
    exact List.mem_append.mpr (Or.inl hb)
  have hm' : r∈candidateRoutes true :=
    List.mem_flatMap.mpr ⟨a,ha,List.mem_flatMap.mpr ⟨b,hb',hab⟩⟩
  exact ⟨r,List.mem_filter.mpr ⟨hm',hcheck⟩,hk⟩

theorem repair23 (k : Nat) (h3 : ¬ 3∣k) (h2 : ¬ 4717∣k) : Admits false k := by
  apply Classical.byContradiction
  intro hf
  obtain ⟨d,hd,hdk⟩ := (basis23_correct k).mpr hf
  simp only [basis23,List.mem_cons,List.not_mem_nil,or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl
  · exact h3 (Nat.dvd_trans (by decide : 3∣423) hdk)
  · exact h3 (Nat.dvd_trans (by decide : 3∣1551) hdk)
  · exact h3 (Nat.dvd_trans (by decide : 3∣2127) hdk)
  · exact h2 hdk

theorem repair107 (k : Nat) (h27 : ¬ 27∣k) (h47 : ¬ 47∣k) (h2 : ¬ 4717∣k) :
    Admits true k := by
  apply Classical.byContradiction
  intro hf
  obtain ⟨d,hd,hdk⟩ := (basisBoth_correct k).mpr hf
  simp only [basisBoth,List.mem_cons,List.not_mem_nil,or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl
  · exact h47 (Nat.dvd_trans (by decide : 47∣423) hdk)
  · exact h47 (Nat.dvd_trans (by decide : 47∣1551) hdk)
  · exact h2 hdk
  · exact h27 (Nat.dvd_trans (by decide : 27∣19143) hdk)
  · exact h47 (Nat.dvd_trans (by decide : 47∣99969) hdk)

theorem missing_three_of_isolated {k : Nat} (hd : 11891∣k) (h1551 : ¬ 1551∣k) :
    ¬ 3∣k := by
  intro h3
  exact h1551 (Nat.dvd_trans (show 1551∣Nat.lcm 3 11891 by decide) (Nat.lcm_dvd h3 hd))

/-- Uniform removal of the isolated old cylinder. The proof needs just
    the 1551 and 4717 exclusions among the four other old obstructions. -/
theorem isolated_cylinder (k : Nat) (hd : 11891∣k)
    (hother : ¬ Hits [423,709,1551,4717] k) :
    (¬ Native3660.ScalarAdmitted k) ∧ Admits false k ∧ Admits true k := by
  have h1551 : ¬ 1551∣k := fun h => hother ⟨1551,by decide,h⟩
  have h4717 : ¬ 4717∣k := fun h => hother ⟨4717,by decide,h⟩
  have h23 := repair23 k (missing_three_of_isolated hd h1551) h4717
  exact ⟨(Native3660.native_correct k).mp ⟨11891,by decide,hd⟩,h23,admit23_extends h23⟩

theorem route_counts :
    (candidateRoutes false).length=96 ∧ (keptRoutes false).length=28 ∧
    (candidateRoutes true).length=144 ∧ (keptRoutes true).length=36 := by decide

#reduce compile (boxes false)
#reduce compile (boxes true)
#reduce ((keptRoutes false).length,(keptRoutes true).length)

end ImprovedPanel3665

#print axioms ImprovedPanel3665.no_same_prime
#print axioms ImprovedPanel3665.same_prime_impossible
#print axioms ImprovedPanel3665.compiler_correct
#print axioms ImprovedPanel3665.basis23_correct
#print axioms ImprovedPanel3665.basisBoth_correct
#print axioms ImprovedPanel3665.repair107
#print axioms ImprovedPanel3665.isolated_cylinder
