import Std

namespace Joint

/-- Every bit refers to one occurrence in a fixed, ordered menu of whole alternatives. -/
def mask (menu : List α) (test : α → Bool) : BitVec menu.length :=
  (BitVec.ofBoolListLE (menu.map test)).cast (by simp)

theorem mask_bit (menu : List α) (test : α → Bool) (i : Fin menu.length) :
    (mask menu test).getLsbD i = test menu[i.val] := by
  simp only [mask,BitVec.getLsbD_cast,BitVec.getLsbD_ofBoolListLE,List.getD_eq_getElem?_getD,
    List.getElem?_map,List.getElem?_eq_getElem i.isLt,Option.map_some,Option.getD_some]

def meet (n : Nat) (ms : List (BitVec n)) : BitVec n :=
  ms.foldr (· &&& ·) (BitVec.allOnes n)

theorem meet_bit {n : Nat} (ms : List (BitVec n)) (i : Fin n) :
    (meet n ms).getLsbD i = ms.all (fun m => m.getLsbD i) := by
  induction ms with
  | nil => simp [meet,i.isLt]
  | cons m tail ih =>
    change (m &&& meet n tail).getLsbD i = (m.getLsbD i && tail.all (fun b => b.getLsbD i))
    rw [BitVec.getLsbD_and,ih]

def jointMask (menu : List α) (tests : List (α → Bool)) : BitVec menu.length :=
  meet menu.length (tests.map (mask menu))

theorem commonAlternative (menu : List α) (tests : List (α → Bool)) (i : Fin menu.length) :
    (jointMask menu tests).getLsbD i = true ↔ ∀ test ∈ tests, test menu[i.val] = true := by
  simp only [jointMask,meet_bit,List.all_map,Function.comp_def,mask_bit,List.all_eq_true]

def live {n : Nat} (m : BitVec n) : Bool := m != 0

theorem live_iff {n : Nat} (m : BitVec n) :
    live m = true ↔ ∃ i : Fin n, m.getLsbD i = true := by
  constructor
  · intro h
    by_cases has : ∃ i : Fin n, m.getLsbD i = true
    · exact has
    · have hz : m = 0 := BitVec.eq_of_getLsbD_eq (fun j hj => by
        have h := fun hc => has ⟨⟨j,hj⟩,hc⟩
        change ¬ m.getLsbD j = true at h
        simp [Bool.eq_false_iff.mpr h])
      simp [live,hz] at h
  · rintro ⟨i,hi⟩
    have hn : m ≠ 0 := by
      intro h
      simp [h] at hi
    simpa [live] using hn

/-- The existential witness is one menu index shared across all coordinates. -/
theorem accepts_iff (menu : List α) (tests : List (α → Bool)) :
    live (jointMask menu tests) = true ↔ ∃ key ∈ menu, ∀ test ∈ tests, test key = true := by
  rw [live_iff]
  constructor
  · rintro ⟨i,hi⟩
    exact ⟨menu[i.val],List.getElem_mem _,(commonAlternative menu tests i).mp hi⟩
  · rintro ⟨key,hk,passes⟩
    obtain ⟨i,hi,eq⟩ := List.mem_iff_getElem.mp hk
    refine ⟨⟨i,hi⟩,(commonAlternative menu tests ⟨i,hi⟩).mpr ?_⟩
    rw [eq]
    exact passes

def accepted (menu : List α) (tests : δ → List (α → Bool)) (addresses : List δ) : List δ :=
  addresses.filter (fun a => live (jointMask menu (tests a)))

theorem mem_accepted (menu : List α) (tests : δ → List (α → Bool))
    (addresses : List δ) (a : δ) :
    a ∈ accepted menu tests addresses ↔ a ∈ addresses ∧
      ∃ key ∈ menu, ∀ test ∈ tests a, test key = true := by
  simp only [accepted,List.mem_filter,accepts_iff]

theorem accepted_nodup (menu : List α) (tests : δ → List (α → Bool))
    {addresses : List δ} (unique : addresses.Nodup) :
    (accepted menu tests addresses).Nodup :=
  List.filter_sublist.nodup unique

/-- Even if several full alternatives certify an address, its contribution is one. -/
theorem counted_once [BEq δ] [LawfulBEq δ] (menu : List α) (tests : δ → List (α → Bool))
    {addresses : List δ} (unique : addresses.Nodup) (a : δ) :
    (accepted menu tests addresses).count a =
      if a ∈ addresses ∧ ∃ key ∈ menu, ∀ test ∈ tests a, test key = true then 1 else 0 := by
  classical
  rw [(accepted_nodup menu tests unique).count]
  simp only [mem_accepted]

end Joint
