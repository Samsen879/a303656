import StockImage

namespace ImageTransfer

/-- A projected factor makes its reverse residue compatible with the
    common order, provided the full inverse is supplied. -/
theorem reverse_compatible {u theta M d inv : Int}
    (hd : d ∣ M) (hi : M ∣ inv*u-1) (h : theta%d = u%d) :
    (theta*inv)%d = 1%d := by
  have hdiff := Int.dvd_iff_emod_eq_zero.mpr
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h)
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  apply Int.dvd_iff_emod_eq_zero.mp
  rw [show theta*inv-1 = (theta-u)*inv+(inv*u-1) by grind]
  exact Int.dvd_add (Int.dvd_mul_of_dvd_left hdiff) (Int.dvd_trans hd hi)

/-- Containment of two finite progressions, from alignment and the actual
    inclusive endpoint. The new step can be a multiple of the old step. -/
theorem subprogression {a d n A D N : Nat}
    (hD : 0 < D) (hl : A ≤ a) (hm : a%D = A%D)
    (hstep : D ∣ d) (hhi : a+d*(n-1) < A+D*N) :
    ∀ i, i < n → ∃ j, j < N ∧ a+d*i = A+D*j := by
  intro i hi
  have hmul := Nat.mul_le_mul_left d (by omega : i ≤ n-1)
  have hu : a+d*i < A+D*N := by omega
  have hz := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hstep (Nat.dvd_mul_right d i))
  have hr : (a+d*i)%D = A%D := by
    rw [Nat.add_mod,hm,hz,Nat.add_zero,Nat.mod_mod]
  exact StockImage.progression_index hD (by omega) hu hr

/-- Reuse the verified old product for the new bounded image without
    evaluating the new image product. -/
theorem transfer_stock_reject {a d n A D N b stock : Nat}
    (hd : 0 < d) (hD : 0 < D) (hl : A ≤ a) (hm : a%D = A%D)
    (hstep : D ∣ d) (hhi : a+d*(n-1) < A+D*N)
    (hb : 1 < b) (hbl : a ≤ b) (hbu : b < a+d*n) (hbr : b%d = a%d)
    (hs : b ∣ stock)
    (hg : Nat.gcd (StockImage.progressionProduct A D N % stock) stock = 1) :
    False := by
  obtain ⟨i,hi,he⟩ := StockImage.progression_index hd hbl hbu hbr
  obtain ⟨j,hj,hjdef⟩ := subprogression hD hl hm hstep hhi i hi
  have h := he.trans hjdef
  apply StockImage.image_stock_reject hD hb _ _ _ hs hg
  · rw [h]
    exact Nat.le_add_right _ _
  · rw [h]
    exact Nat.add_lt_add_left ((Nat.mul_lt_mul_left hD).mpr hj) _
  · rw [h,Nat.add_mod,Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_right D j),
           Nat.add_zero,Nat.mod_mod]

/-- Reverse room for the tag-17 row with the owner-29/32 prefix. -/
theorem native_29_32 {b r : Int} (hb : 0 < b) (hB : b ≤ 304534384577) :
    ∃ y : Int, 115587404500922495918209 ≤ y ∧
      34459251112766155524949642419976512 ≤ b*y ∧
      b*y ≤ 35200344087427676155627725617668721 ∧
      y%632270238048 = r%632270238048 :=
  StockImage.reverse_room hb hB (by decide) (by decide) (by decide) (by decide)

/-- Reverse room for the tag-17 row with the owner-32/35 prefix. -/
theorem native_32_35 {b r : Int} (hb : 0 < b) (hB : b ≤ 304534384577) :
    ∃ y : Int, 115587406680097003551793 ≤ y ∧
      34459251112766155524949642419976512 ≤ b*y ∧
      b*y ≤ 35200344087427676155627725617668721 ∧
      y%632270238048 = r%632270238048 :=
  StockImage.reverse_room hb hB (by decide) (by decide) (by decide) (by decide)

/-- All integers beyond the room limit and within either raw cap miss the
    actual residue progression. -/
theorem empty_conductor_tails :
    (∀ i : Fin 1, (304534427772+i.val)%46512 ≠ 41345) ∧
    (∀ i : Fin 2, (304534422030+i.val)%46512 ≠ 41345) := by decide

example : ¬ 304534384577 < 296728554689+46512*(167825-1) := by decide
example : (296728559857 : Nat)%5168 = 1 ∧ (296728559857 : Nat)%144 ≠ 17 := by decide

/-- The larger of the two new caps still lies below the old image's
    next progression address. Both new rows can use the same stock gcd. -/
theorem native_reuse {b stock : Nat}
    (hl : 296728554689 ≤ b) (hu : b ≤ 304534427772)
    (hr : b%46512 = 41345) (hs : b ∣ stock)
    (hg : Nat.gcd (StockImage.progressionProduct 296728554689 46512 167825 % stock) stock = 1) :
    False := by
  apply transfer_stock_reject (a := 296728554689) (d := 46512) (n := 167825)
    (A := 296728554689) (D := 46512) (N := 167825)
    (by decide) (by decide) (by decide) rfl (by decide) (by decide)
    (by omega) hl (Nat.lt_of_le_of_lt hu (by decide)) hr hs hg

end ImageTransfer

#print axioms ImageTransfer.reverse_compatible
#print axioms ImageTransfer.subprogression
#print axioms ImageTransfer.transfer_stock_reject
#print axioms ImageTransfer.native_29_32
#print axioms ImageTransfer.native_32_35
#print axioms ImageTransfer.empty_conductor_tails

#print axioms ImageTransfer.native_reuse
