module

public import A303656lean.BetaCRT

/-! The eventual power map on the profinite integers. At a prime dividing the base, the corresponding component is always zero even at an embedded small exponent. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Local Grid

abbrev period (q : ℕ+) (b : ℕ) : ℕ+ := ⟨axis q.val b, NeZero.pos _⟩

def powerAt (q : ℕ+) (b j : ℕ) : ZMod q.val :=
  (splitResidue q).symm (fun p => term p.val (q.val.factorization p.val) b j)

theorem powerAt_part (q : ℕ+) (b j : ℕ) {p : ℕ} (hp : p ∈ q.val.primeFactors) :
    red (Nat.ordProj_dvd q.val p) (powerAt q b j) = term p (q.val.factorization p) b j :=
  congrFun ((splitResidue q).apply_symm_apply _) (⟨p,hp⟩ : Factors q)

theorem powerAt_congr (q : ℕ+) (b : ℕ) {i j : ℕ} (he : i ≡ j [MOD axis q.val b]) :
    powerAt q b i = powerAt q b j := by
  apply primary_ext (m := q.val) q.property.ne'
  intro p hp
  rw [powerAt_part q b i hp,powerAt_part q b j hp]
  exact term_congr hp he

theorem powerAt_project {d q : ℕ+} (h : d.val ∣ q.val) (b j : ℕ) :
    red h (powerAt q b j) = powerAt d b j := by
  apply primary_ext (m := d.val) d.property.ne'
  intro p hp
  have hk := (Nat.factorization_le_iff_dvd d.property.ne' q.property.ne').mpr h p
  have hd : p^d.val.factorization p ∣ p^q.val.factorization p := Nat.pow_dvd_pow p hk
  rw [red_comp,← red_comp hd (Nat.ordProj_dvd q.val p),
    powerAt_part q b j (Nat.primeFactors_mono h q.property.ne' hp),powerAt_part d b j hp]
  unfold term
  split
  · exact map_zero _
  rw [red_pow,red_nat]

theorem powerAt_eventual (q : ℕ+) (b j : ℕ) (hj : q.val ≤ j) :
    powerAt q b j = (b : ZMod q.val)^j := by
  apply primary_ext (m := q.val) q.property.ne'
  intro p hp
  rw [powerAt_part q b j hp,red_pow,red_nat,term]
  split
  next h =>
    rw [← Nat.cast_pow,eq_comm,ZMod.natCast_eq_zero_iff]
    exact (Nat.pow_dvd_pow p ((Nat.factorization_lt p q.property.ne').le.trans hj)).trans
      (pow_dvd_pow_of_dvd h _)
  rfl

def indexAt (q : ℕ+) (b : ℕ) (x : Zhat) : ℕ := (proj (period q b) x).val

theorem common_index {q M : ℕ+} {b : ℕ} (h : axis q.val b ∣ M.val) (x : Zhat) :
    powerAt q b (proj M x).val = powerAt q b (indexAt q b x) := by
  apply powerAt_congr
  apply (ZMod.natCast_eq_natCast_iff ..).mp
  change (((proj M x).val):ZMod (period q b).val) = (((proj (period q b) x).val):ZMod (period q b).val)
  rw [← red_val (m := (period q b).val) h (proj M x),ZMod.natCast_zmod_val]
  exact x.property (period q b) M h

def eventualPower (b : ℕ) (x : Zhat) : Zhat :=
  ⟨fun q => powerAt q b (indexAt q b x),by
    intro d q h
    let M := period d b * period q b
    have hd : axis d.val b ∣ M.val := dvd_mul_right _ _
    have hq : axis q.val b ∣ M.val := dvd_mul_left _ _
    dsimp only
    rw [← common_index (q := d) (M := M) (b := b) hd,
        ← common_index (q := q) (M := M) (b := b) hq,powerAt_project h]⟩

theorem continuous_eventualPower (b : ℕ) : Continuous (eventualPower b) := by
  rw [continuous_induced_rng]
  change Continuous (fun x : Zhat => fun q => powerAt q b (indexAt q b x))
  refine continuous_pi_iff.mpr fun q => ?_
  exact (continuous_of_discreteTopology (f := fun i : ZMod (period q b).val =>
    powerAt q b i.val)).comp (proj_continuous (period q b))

theorem power_embed (q : ℕ+) (b j : ℕ) :
    proj q (eventualPower b (embed j)) = powerAt q b j := by
  apply powerAt_congr
  change ((j:ℤ) : ZMod (period q b).val).val ≡ j [MOD axis q.val b]
  rw [Int.cast_natCast,ZMod.val_natCast]
  exact Nat.mod_modEq j _

theorem proj_power_large (q : ℕ+) (b j : ℕ) (hj : q.val ≤ j) :
    proj q (eventualPower b (embed j)) = (b:ZMod q.val)^j := by
  rw [power_embed,powerAt_eventual q b j hj]

end AC.Limit
