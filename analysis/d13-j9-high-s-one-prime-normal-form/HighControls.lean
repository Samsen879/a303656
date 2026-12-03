import HighOnePrime
import ScopeData

namespace HighOnePrime.Checks

open ScopeEntry.Native (base floor low high cap)

theorem native_bounds :
    high/(base*(floor*floor)) = cap ∧ cap = 1588372 ∧
    high/(base*floor) = 471315330545295571 := by
  decide +kernel

private def a : Block := ⟨29, 11, 5⟩
private def b : Block := ⟨31, 19, 9⟩

private theorem prime11 : Prime 11 := by
  refine ⟨by decide, ?_⟩
  intro d hd
  have hb : d < 12 := Nat.lt_succ_of_le (Nat.le_of_dvd (by decide) hd)
  have h : (List.range 12).all (fun d => decide (d ∣ 11 → d = 1 ∨ d = 11)) = true := by
    decide +kernel
  exact (of_decide_eq_true (List.all_eq_true.mp h d (List.mem_range.mpr hb))) hd

private theorem prime19 : Prime 19 := by
  refine ⟨by decide, ?_⟩
  intro d hd
  have hb : d < 20 := Nat.lt_succ_of_le (Nat.le_of_dvd (by decide) hd)
  have h : (List.range 20).all (fun d => decide (d ∣ 19 → d = 1 ∨ d = 19)) = true := by
    decide +kernel
  exact (of_decide_eq_true (List.all_eq_true.mp h d (List.mem_range.mpr hb))) hd

private def synthetic : Source where
  F := 5
  P := 7
  C := 13
  B := 11
  blocks := [a,b]
  lowE := 380
  highE := 390
  lowK := 240
  highK := 250
  H := 1
  g := 3^19
  sigma := (3^19*247-13*385)^2 + 3^18
  A := 12*3^18

private theorem owner_cases {p : Nat} {x : Block} (hx : x ∈ synthetic.blocks)
    (hp : Prime p) (hm : p ∣ x.value) : (x = a ∧ p = 11) ∨ (x = b ∧ p = 19) := by
  have hx' : x = a ∨ x = b := by simpa [synthetic] using hx
  rcases hx' with rfl | rfl
  · rcases prime11.2 p hm with he | he
    · have := hp.1
      omega
    · exact Or.inl ⟨rfl,he⟩
  · rcases prime19.2 p hm with he | he
    · have := hp.1
      omega
    · exact Or.inr ⟨rfl,he⟩

private theorem stock : StockFacts synthetic where
  F_pos := by decide
  B_pos := by decide
  known_mark := by decide
  known_residual := by decide
  excluded_stock := by decide
  owners_separate := by
    intro x hx y hy hne
    have hx' : x = a ∨ x = b := by simpa [synthetic] using hx
    have hy' : y = a ∨ y = b := by simpa [synthetic] using hy
    rcases hx' with rfl | rfl <;> rcases hy' with rfl | rfl
    · exact False.elim (hne rfl)
    · decide
    · decide
    · exact False.elim (hne rfl)
  floor := by
    intro p hp hd
    obtain ⟨x,hx,hpx⟩ := prime_owner hp hd
    rcases owner_cases hx hp hpx with ⟨_,rfl⟩ | ⟨_,rfl⟩ <;> decide
  order := by
    intro x hx p hp hd
    rcases owner_cases hx hp hd with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> decide

private theorem reads : ExactReads synthetic 385 247 (-19683) 492075 := by
  constructor <;> decide +kernel

theorem synthetic_original :
    Original synthetic (fun e => e % 96 = 1) (fun _ _ _ _ => True) 385 247 (-19683) 492075 ∧
    (385 : Nat) ≠ synthetic.F*((385 : Nat).gcd synthetic.P) := by
  exact reconstruct (c := synthetic) (phase := fun e => e % 96 = 1)
    (extra := fun _ _ _ _ => True) (s := 7) (p := 11) (b := a) stock
    (by decide) (by decide) prime11 (by simp [synthetic]) (by decide)
    (by decide) (by decide) reads (by decide) trivial

theorem synthetic_normalized :
    ∃ owner ∈ synthetic.blocks, owner = a ∧ (11 : Nat) ∣ owner.value := by
  obtain ⟨p,owner,_,_,he,hp,_,_,_,_,_,hOwner,hDiv,_⟩ :=
    normalize stock synthetic_original.1 synthetic_original.2
  have h : 385 = 35*p := he
  have hp11 : p = 11 := by omega
  subst p
  rcases owner_cases hOwner hp hDiv with ⟨yes,_⟩ | ⟨_,no⟩
  · exact ⟨owner,hOwner,yes,hDiv⟩
  · omega

theorem square_floor_sharp : ¬ Prime 121 := by
  intro hp
  have h := hp.2 11 (by decide)
  omega

theorem changed_upper_constant_rejected :
    ¬ ExactReads {synthetic with A := synthetic.A+1} 385 247 (-19683) 492075 := by
  intro h
  exact (by decide +kernel : ¬ ((492075 : Int)*492075 = (-19683 : Int)*(-19683)
      + 52*(synthetic.A+1))) h.upper_square

end HighOnePrime.Checks

#print axioms HighOnePrime.Checks.native_bounds
#print axioms HighOnePrime.Checks.synthetic_original
#print axioms HighOnePrime.Checks.synthetic_normalized
#print axioms HighOnePrime.Checks.square_floor_sharp
#print axioms HighOnePrime.Checks.changed_upper_constant_rejected
