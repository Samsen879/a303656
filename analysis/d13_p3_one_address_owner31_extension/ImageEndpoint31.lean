import StockImage
import NativeEndpoint31Data

namespace ImageEndpoint31

private theorem append_factor (xs : List Nat) (c : Nat) :
    StockImage.listProduct (xs ++ [c]) = StockImage.listProduct xs * c := by
  induction xs with
  | nil => simp [StockImage.listProduct]
  | cons x xs ih =>
    change x * StockImage.listProduct (xs ++ [c]) = (x * StockImage.listProduct xs) * c
    rw [ih, Nat.mul_assoc]

/-- The new index is precisely n when a length-n progression is extended. -/
theorem append_endpoint (a d n : Nat) :
    StockImage.progressionProduct a d (n+1) =
      StockImage.progressionProduct a d n * (a+d*n) := by
  unfold StockImage.progressionProduct
  rw [List.ofFn_succ_last]
  exact append_factor _ _

/-- An authenticated prefix residue is enough to replay the extension. -/
theorem append_residue (a d n stock : Nat) :
    StockImage.progressionProduct a d (n+1) % stock =
      ((StockImage.progressionProduct a d n % stock) * (a+d*n)) % stock := by
  rw [append_endpoint, Nat.mod_mul_mod]

theorem extended_image_reject {a d n stock b oldResidue : Nat}
    (hd : 0 < d) (hb : 1 < b) (hlo : a ≤ b) (hhi : b < a+d*(n+1))
    (hmod : b%d = a%d) (hs : b ∣ stock)
    (hold : StockImage.progressionProduct a d n % stock = oldResidue)
    (hunit : Nat.gcd (oldResidue*(a+d*n)%stock) stock = 1) : False := by
  apply StockImage.image_stock_reject hd hb hlo hhi hmod hs
  rw [append_residue, hold]
  exact hunit

private theorem pair_mod (a c : Nat) (ha : a%2448 = 1) (hc : c%2736 = 1) :
    ((a*c : Nat) : Int)%144 = 1 := by
  have ha' := Nat.mod_mod_of_dvd a (by decide : 144 ∣ 2448)
  have hc' := Nat.mod_mod_of_dvd c (by decide : 144 ∣ 2736)
  rw [ha] at ha'
  rw [hc] at hc'
  have hp : (a*c)%144 = 1 := by rw [Nat.mul_mod, ← ha', ← hc']
  change ((a*c : Nat) : Int)%(↑(144 : Nat) : Int) = ↑(1 : Nat)
  rw [Int.ofNat_mod_ofNat, hp]

set_option maxHeartbeats 2500000 in
/-- Actual native orders, phase and upper cut imply the extended image. -/
theorem native_project {a c b : Nat} (ha : 389539201969 ≤ a) (hc : 296728551649 ≤ c)
    (hoa : a%2448 = 1) (hoc : c%2736 = 1) (hob : b%5168 = 1)
    (hphase : (175637621775120457554337*(((a*c : Nat) : Int)*(b : Int)))%37192366944 =
       7745708849)
    (hu : (a*c)*b ≤ 35200344087427676155627948771870385) :
    b%46512 = 41345 ∧ b ≤ 304534431171 := by
  have hp := StockImage.native_phase_image (pair_mod a c hoa hoc) hphase
  have h144 : b%144 = 17 := by
    apply Int.ofNat_inj.mp
    exact hp
  have hsmall := Nat.mod_mod_of_dvd b (by decide : 144 ∣ 46512)
  have horder := Nat.mod_mod_of_dvd b (by decide : 5168 ∣ 46512)
  have hbound := Nat.mod_lt b (by decide : 0 < 46512)
  have hmul : 115587403210768658996881 ≤ a*c := Nat.mul_le_mul ha hc
  have hcap : b ≤ 35200344087427676155627948771870385 / 115587403210768658996881 := by
    apply (Nat.le_div_iff_mul_le (by decide : 0 < 115587403210768658996881)).mpr
    rw [Nat.mul_comm b]
    exact Nat.le_trans (Nat.mul_le_mul_right b hmul) hu
  have hnum : (35200344087427676155627948771870385 : Nat) / 115587403210768658996881 =
      304534431171 := by decide
  rw [hnum] at hcap
  exact ⟨by omega,hcap⟩

/-- The entire projected progression, including its new last address,
has the relaxed reverse prefix window. -/
theorem native_reverse {b r : Int} (hb : 0 < b) (hB : b ≤ 304534431089) :
    ∃ y : Int, 115587403210768658996881 ≤ y ∧
      34459251112766155524949642419976512 ≤ b*y ∧
      b*y ≤ 35200344087427676155627948771870385 ∧
      y%37192366944 = r%37192366944 :=
  StockImage.reverse_room hb hB (by decide) (by decide) (by decide) (by decide)

open NativeEndpoint31Data

theorem native_fold :
    (oldProduct * (296728554689 + 46512*167825)) % stock = newProduct := by decide

set_option maxRecDepth 16384 in
set_option maxHeartbeats 2000000 in
theorem native_unit :
    Nat.gcd newProduct stock = 1 ∧ Nat.gcd 304534431089 stock = 1 ∧
      Nat.gcd oldProduct stock = 1 := by decide

theorem native_covered {b : Nat}
    (hl : 296728554689 ≤ b) (hu : b ≤ 304534431171)
    (hm : b%46512 = 41345) (hs : b ∣ stock)
    (hold : StockImage.progressionProduct 296728554689 46512 167825 % stock = oldProduct) :
    False :=
  extended_image_reject (by decide) (by omega) hl
    (Nat.lt_of_le_of_lt hu (by decide)) hm hs hold (by rw [native_fold]; exact native_unit.1)

/-- The old unit was one address short. The next address is past the cap. -/
theorem exact_endpoint_controls :
    296728554689 + 46512*(167825-1) < 304534431089 ∧
    (304534431089 : Nat)%46512 = 41345 ∧
    304534431089 ≤ 304534431171 ∧
    304534431171 < 304534431089 + 46512 ∧
    304534431089 = 7*43504918727 := by decide


/-- Scoped contradiction from the original factor orders, signed equation and
upper physical product bound, plus the faithful inherited stock residue. -/
theorem native_row {a c b : Nat} (ha : 389539201969 ≤ a) (hc : 296728551649 ≤ c)
    (hb : 296728554689 ≤ b) (hoa : a%2448 = 1) (hoc : c%2736 = 1) (hob : b%5168 = 1)
    (hphase : (175637621775120457554337*(((a*c : Nat) : Int)*(b : Int)))%37192366944 =
       7745708849)
    (hu : (a*c)*b ≤ 35200344087427676155627948771870385)
    (hs : b ∣ stock)
    (hold : StockImage.progressionProduct 296728554689 46512 167825 % stock = oldProduct) :
    False := by
  obtain ⟨hm,hB⟩ := native_project ha hc hoa hoc hob hphase hu
  exact native_covered hb hB hm hs hold

/-- A real relaxed prefix at the previously unaccounted endpoint. -/
theorem native_last_relaxed :
    let y : Nat := 115587403210769433318721
    let b : Nat := 304534431089
    115587403210768658996881 ≤ y ∧ y%144 = 1 ∧
    34459251112766155524949642419976512 ≤ y*b ∧
    y*b ≤ 35200344087427676155627948771870385 ∧
    (175637621775120457554337*(y*b))%37192366944 = 7745708849 := by decide

end ImageEndpoint31

#print axioms ImageEndpoint31.append_endpoint
#print axioms ImageEndpoint31.append_residue
#print axioms ImageEndpoint31.extended_image_reject
#print axioms ImageEndpoint31.native_project
#print axioms ImageEndpoint31.native_reverse
#print axioms ImageEndpoint31.native_fold
#print axioms ImageEndpoint31.native_unit
#print axioms ImageEndpoint31.native_covered
#print axioms ImageEndpoint31.exact_endpoint_controls

#print axioms ImageEndpoint31.native_row
#print axioms ImageEndpoint31.native_last_relaxed
