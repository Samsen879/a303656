module

public import A303656lean.Romanoff

/-! Identification of the lcm period with the order on the prime-to-five part, and the exact collision test. -/

@[expose] public noncomputable section

namespace AC.Romanoff

open Filter Topology
open scoped Classical

open Finset Real

open Local Limit Grid

theorem period_iff (q : ℕ+) (b x y : ℕ) :
    powerAt q b x = powerAt q b y ↔ x ≡ y [MOD axis q.val b] := by
  refine ⟨fun h => ?_,powerAt_congr q b⟩
  suffices ∀ i j, i ≤ j → powerAt q b i = powerAt q b j → i ≡ j [MOD axis q.val b] by
    rcases le_total x y with he|he
    · exact this x y he h
    exact (this y x he h.symm).symm
  intro i j hij he
  rw [Nat.modEq_iff_dvd' hij,axis]
  apply Finset.lcm_dvd
  intro p hp
  have hr := congrArg (red (Nat.ordProj_dvd q.val p)) he
  rw [powerAt_part q b i hp,powerAt_part q b j hp] at hr
  unfold termPeriod
  split
  · exact one_dvd _
  next hn =>
    have hpr := Nat.prime_of_mem_primeFactors hp
    have : NeZero p := ⟨hpr.ne_zero⟩
    have hu := (cast_unit (hpr.coprime_iff_not_dvd.mpr hn).symm (q.val.factorization p)).isOfFinOrder
    simp only [term,ite_eq_right hn] at hr
    exact (Nat.modEq_iff_dvd' hij).mp (hu.pow_eq_pow_iff_modEq.mp hr)

theorem axis_dvd_axis {d q : ℕ+} (hd : d.val ∣ q.val) (b : ℕ) :
    axis d.val b ∣ axis q.val b := by
  have h : powerAt q b (axis q.val b) = powerAt q b 0 :=
    powerAt_congr _ _ (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _))
  have he := congrArg (red hd) h
  rw [powerAt_project hd,powerAt_project hd,period_iff] at he
  exact Nat.modEq_zero_iff_dvd.mp he

theorem axis_order {d : ℕ} (hd : d ≠ 0) :
    axis d 5 = orderOf (5 : ZMod (ordCompl[5] d)) := by
  let m := ordCompl[5] d
  have hu : Nat.Coprime 5 m := Nat.coprime_ordCompl (by decide) hd
  apply Nat.dvd_antisymm
  · rw [axis]
    apply Finset.lcm_dvd
    intro p hp
    unfold termPeriod
    split
    · exact one_dvd _
    next hn =>
      have he : p ≠ 5 := by rintro rfl; exact hn (dvd_refl _)
      have ht : p^d.factorization p ∣ m := by
        have hv := Nat.ordProj_dvd m p
        dsimp only [m] at hv
        rw [Nat.factorization_ordCompl,Finsupp.erase_ne he] at hv
        exact hv
      have hb := congrArg (ZMod.castHom ht (ZMod (p^d.factorization p)))
        (pow_orderOf_eq_one (5 : ZMod m))
      rw [map_pow,map_ofNat,map_one] at hb
      rw [orderOf_dvd_iff_pow_eq_one,Nat.cast_ofNat]
      exact hb
  rw [orderOf_dvd_iff_pow_eq_one]
  have he : m ∣ 5^(axis d 5)-1 :=
    (hu.symm.pow_right d).dvd_of_dvd_mul_left ((Nat.ordCompl_dvd d 5).trans (axis_dvd hd))
  have hh := (ZMod.natCast_eq_natCast_iff ..).mpr
    ((Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by decide : 0 < 5))).mpr he)
  rw [Nat.cast_one,Nat.cast_pow,Nat.cast_ofNat] at hh
  exact hh.symm

theorem T2_summable :
    Summable (fun d : ℕ => 1 / ((d:ℝ) * orderOf (5 : ZMod (ordCompl[5] d)))) := by
  apply summable5.congr
  intro d
  by_cases hd : d = 0
  · simp [hd,term5]
  rw [term5,axis_order hd]

theorem T1_summable :
    Summable (fun d : {m : ℕ // Nat.Coprime 5 m} =>
      1 / ((d.val:ℝ) * orderOf (5 : ZMod d.val))) := by
  apply (T2_summable.subtype (fun d => Nat.Coprime 5 d)).congr
  intro d
  have hn : ¬5 ∣ d.val := (show Nat.Prime 5 by decide).coprime_iff_not_dvd.mp d.property
  have he : ordCompl[5] d.val = d.val := by
    rw [Nat.factorization_eq_zero_of_not_dvd hn,pow_zero,Nat.div_one]
  change 1 / ((d.val:ℝ) * orderOf (5 : ZMod (ordCompl[5] d.val))) = _
  rw [he]

end AC.Romanoff
