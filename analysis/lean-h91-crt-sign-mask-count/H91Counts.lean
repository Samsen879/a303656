import H91Menu

open SignMasks H91Menu

namespace H91Counts

set_option maxRecDepth 16000
set_option maxHeartbeats 0

def bag8 : Bag := [(0,24),(3,2),(5,2),(10,2),(12,2)]
def bag9 : Bag := [(0,15),(1,4),(2,6),(3,3),(4,4),(5,3),(8,6),(10,1),(12,3)]
def bag5 : Bag := [(0,6),(1,1),(2,2),(3,1),(4,1),(5,1),(8,2),(12,1)]

theorem cellMasks8 : (cells 8).map (mask rows8) =
    [0,10,0,5,0,0,0,0,12,0,3,0,0,0,0,0,0,5,0,10,0,0,0,0,3,0,12,0,0,0,0,0] := by
  decide +kernel

theorem cellMasks9 : (cells 9).map (mask rows9) =
    [0,0,10,0,5,12,2,1,4,0,0,8,0,3,8,0,5,2,0,4,12,0,1,8,2,3,0,4,2,8,0,5,8,0,1,0,2,0,12,2,3,8,4,1,0] := by
  decide +kernel

theorem cellMasks5 : (cells 5).map (mask rows5) =
    [0,5,0,0,8,2,3,0,4,12,0,1,0,2,8] := by
  decide +kernel

theorem certified8 : Represents bag8 ((cells 8).map (mask rows8)) := by
  rw [cellMasks8]
  exact countsDecode_certifies _ _ (by decide +kernel)

theorem certified9 : Represents bag9 ((cells 9).map (mask rows9)) := by
  rw [cellMasks9]
  exact countsDecode_certifies _ _ (by decide +kernel)

theorem certified5 : Represents bag5 ((cells 5).map (mask rows5)) := by
  rw [cellMasks5]
  exact countsDecode_certifies _ _ (by decide +kernel)

def joined : Bag := convolve bag8 (convolve bag9 bag5)

theorem joined_sound : Represents joined (crtGrid.map (mask tests)) := by
  have h := convolve_represents certified8 (convolve_represents certified9 certified5)
  rw [masks_product (mask rows9) (mask rows5),masks_product] at h
  simpa only [crtGrid,List.map_map,Function.comp_def,crt_mask] using h

def survivors : List Cell := crtGrid.filter (fun c => live (mask tests c))

theorem survivors_unique : survivors.Nodup :=
  (survivors_count_once crtGrid_unique joined_sound).2.1

theorem survivorSpec (c : Cell) :
    c ∈ survivors ↔ c ∈ crtGrid ∧ ∃ i : Fin 4, ∀ t ∈ tests, t.pass (signAt i) c = true := by
  have membership := (survivors_count_once crtGrid_unique joined_sound).2.2 c
  simpa only [survivors, mask_bit, passes, List.all_eq_true] using membership

/-- This CRT address has both first signs and appears in the surviving list once. -/
theorem doubleSignWitness : mask tests (2,60) = (3 : Mask) ∧ survivors.count (2,60) = 1 := by
  let d : Digits := ((2,4),((2,6),(2,0)))
  have hm : d ∈ grid := by
    refine mem_addresses.mpr ⟨?_,mem_addresses.mpr ⟨?_,?_⟩⟩ <;> decide +kernel
  have hd : crtCell d = (2,60) := by decide +kernel
  have hmask : mask tests (2,60) = (3 : Mask) := by decide +kernel
  have hgrid : (2,60) ∈ crtGrid := List.mem_map.mpr ⟨d,hm,hd⟩
  have hs : (2,60) ∈ survivors := by
    apply List.mem_filter.mpr
    exact ⟨hgrid,by rw [hmask]; decide⟩
  exact ⟨hmask,by rw [survivors_unique.count,if_pos hs]⟩

def bin (bag : Bag) (m : Mask) : Nat := weighted (indicator (· == m)) bag

def hist (bag : Bag) : List Nat :=
  (List.range 16).map (fun i => bin bag (BitVec.ofNat 4 i))

theorem bin_exact (m : Mask) :
    bin joined m = (crtGrid.filter (fun c => mask tests c == m)).length := by
  unfold bin
  rw [joined_sound,sumBy_map,← sumBy_indicator]
  rfl

def survivorCount (bag : Bag) : Nat := weighted (indicator live) bag

def multiplicity (m : Mask) : Nat := sumBy (indicator (fun i : Fin 4 => m.getLsbD i)) (List.finRange 4)

def several (m : Mask) : Bool := decide (1 < multiplicity m)

def marginals (bag : Bag) : List Nat :=
  (List.finRange 4).map (fun (i : Fin 4) => weighted (indicator (fun m => m.getLsbD i)) bag)

theorem survivorTotal : survivors.length = 462 := by
  change (crtGrid.filter (fun c => live (mask tests c))).length = 462
  rw [← survivor_count joined_sound]
  decide +kernel

theorem multiTotal : (crtGrid.filter (fun c => several (mask tests c))).length = 18 := by
  rw [←sumBy_indicator]
  have h := joined_sound (indicator several)
  rw [sumBy_map] at h
  rw [show (sumBy (indicator (fun c => several (mask tests c))) crtGrid) =
    sumBy (fun c => indicator several (mask tests c)) crtGrid by rfl, ← h]
  decide +kernel

theorem signIncidences : sumBy (fun c => multiplicity (mask tests c)) crtGrid = 480 := by
  have h := joined_sound multiplicity
  rw [sumBy_map] at h
  rw [← h]
  decide +kernel

theorem gridTotal : crtGrid.length = 21600 := by
  have h := joined_sound (indicator (fun _ => true))
  rw [sumBy_map] at h
  change weighted (indicator (fun _ => true)) joined = sumBy (indicator (fun _ => true)) crtGrid at h
  have same : crtGrid.filter (fun _ => true) = crtGrid := List.filter_eq_self.mpr (by simp)
  rw [sumBy_indicator, same] at h
  rw [← h]
  decide +kernel

def forged8 : Bag := [(0,25),(3,1),(5,2),(10,2),(12,1),(15,1)]
def forgedJoined : Bag := convolve forged8 (convolve bag9 bag5)

theorem marginalCountercontrol :
    weighted (fun _ => 1) forged8 = weighted (fun _ => 1) bag8 ∧
    marginals forged8 = marginals bag8 ∧
    marginals forgedJoined = marginals joined ∧
    marginals joined = [120,120,120,120] ∧
    survivorCount forgedJoined = 459 ∧ survivorCount joined = 462 := by
  decide +kernel

def sourceHead := "e580ca45377122cd71ce026aa8011918609a0724"
def sourceDigest := "bee62bb98f1d72ec54b3df4de62b9d44b049cd2481e1f09b2b9823decfd6f762"

def testText (t : Test) : String := s!"{t.q}:{t.power}:{t.order}"

def rowText (m : Nat) (ts : List Test) : String :=
  String.intercalate " " (toString m :: ts.map testText)

def menuText : String := String.intercalate "\n"
  [s!"head {sourceHead}",s!"upstream-sha256 {sourceDigest}",String.intercalate " " ("signs" :: (List.finRange 4).map (fun i =>
      let s := signAt i
      (if s.1 == 1 then "+" else "-") ++ (if s.2 == 1 then "+" else "-"))),
   s!"intercept {offset}","b-range start 0 step 2",rowText 8 rows8,rowText 9 rows9,rowText 5 rows5,""]

def pinnedMenu : String :=
  "head e580ca45377122cd71ce026aa8011918609a0724\nupstream-sha256 bee62bb98f1d72ec54b3df4de62b9d44b049cd2481e1f09b2b9823decfd6f762\nsigns ++ +- -+ --\nintercept 2\nb-range start 0 step 2\n8 4:1:1 8:1:2\n9 3:1:1 9:1:3\n5 5:3:1\n"

theorem pinnedMenu_exact : menuText.toList = pinnedMenu.toList := by
  decide +kernel

def claimRows : List (List Nat) := [hist bag8,hist bag9,hist bag5,hist joined]

def expectedRows : List (List Nat) := [[24,0,0,2,0,2,0,0,0,0,2,0,2,0,0,0],[15,4,6,3,4,3,0,0,6,0,1,0,3,0,0,0],[6,1,2,1,1,1,0,0,2,0,0,0,1,0,0,0],[21138,108,114,6,108,6,0,0,114,0,0,0,6,0,0,0]]

theorem claimRows_exact : claimRows = expectedRows := by decide +kernel

private def splitFields (sep : Char) :
    List Char → List Char → List (List Char) → List (List Char)
  | [], field, done => (field.reverse :: done).reverse
  | c :: cs, field, done =>
    if c == sep then splitFields sep cs [] (field.reverse :: done)
    else splitFields sep cs (c :: field) done

private def decimal : List Char → Option Nat
  | [] => none
  | c :: cs => (c :: cs).foldlM (fun n ch =>
      let digit := ch.toNat
      if 48 ≤ digit ∧ digit ≤ 57 then some (10*n + (digit-48)) else none) 0

def parse (input : String) : Option (List (List Nat)) :=
  let cs := (input.toList.reverse.dropWhile (· == '\n')).reverse
  (splitFields '\n' cs [] []).mapM (fun line => (splitFields ' ' line [] []).mapM decimal)

def verify (menu cert : String) : Bool :=
  (menu.toList == menuText.toList) && (parse cert == some claimRows)

theorem verify_sound (menu cert : String) (accepted : verify menu cert = true) :
    menu.toList = pinnedMenu.toList ∧
    parse cert = some claimRows ∧
    ∀ m : Mask, bin joined m = (crtGrid.filter (fun c => mask tests c == m)).length := by
  simp only [verify,Bool.and_eq_true,beq_iff_eq] at accepted
  exact ⟨accepted.1.trans pinnedMenu_exact,accepted.2,bin_exact⟩

def validText : String :=
  "24 0 0 2 0 2 0 0 0 0 2 0 2 0 0 0\n15 4 6 3 4 3 0 0 6 0 1 0 3 0 0 0\n6 1 2 1 1 1 0 0 2 0 0 0 1 0 0 0\n21138 108 114 6 108 6 0 0 114 0 0 0 6 0 0 0\n"

def forgedText : String :=
  "25 0 0 1 0 2 0 0 0 0 2 0 1 0 0 1\n15 4 6 3 4 3 0 0 6 0 1 0 3 0 0 0\n6 1 2 1 1 1 0 0 2 0 0 0 1 0 0 0\n21141 105 114 6 105 9 0 0 114 0 0 0 6 0 0 0\n"

def forgedRows : List (List Nat) := [[25,0,0,1,0,2,0,0,0,0,2,0,1,0,0,1],[15,4,6,3,4,3,0,0,6,0,1,0,3,0,0,0],[6,1,2,1,1,1,0,0,2,0,0,0,1,0,0,0],[21141,105,114,6,105,9,0,0,114,0,0,0,6,0,0,0]]

theorem alteredCertificateIsWellFormed : parse forgedText = some forgedRows ∧
    forgedRows = [hist forged8,hist bag9,hist bag5,hist forgedJoined] := by
  decide +kernel

theorem positiveControl : verify pinnedMenu validText = true := by
  unfold verify
  rw [pinnedMenu_exact,claimRows_exact]
  decide +kernel

theorem falseMarginalsControl : verify pinnedMenu forgedText = false := by
  unfold verify
  rw [claimRows_exact,alteredCertificateIsWellFormed.1]
  decide +kernel

end H91Counts
