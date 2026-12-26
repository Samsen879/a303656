module

public import A303656lean.CriterionExample
public import A303656lean.Extension

/-! Exact first-round checks for the targets in D-CRIT §10, L448.
Counts on the lcm torus are connected to the actual adaptive kernels. -/

@[expose] public section

namespace AC

open Grid Finset

def blocked (M : Grid) (U : Panel) (c : Parity) (z : Targets) (x : M.Torus) : Prop :=
  ∃ p ∈ U, value p.val c x.1.val x.2.val = z p

instance (M : Grid) (U : Panel) (c : Parity) (z : Targets) :
    DecidablePred (blocked M U c z) := by
  intro x
  unfold blocked
  infer_instance

def blockedCard (M : Grid) (U : Panel) (c : Parity) (z : Targets) : ℕ :=
  (univ.filter (blocked M U c z)).card

theorem first_fraction {M : Grid} {U : Panel} (h : (ambient U).Fits M)
    (c : Parity) (z : Targets) (k : M.Ix) (hfirst : ∀ j : M.Ix, ¬j < k)
    (htop : ∀ p ∈ U, p.grid.top = k.val) (x : M.States) :
    alpha (rounds M c U z) k x = (blockedCard M U c z : ℝ) / M.size := by
  let B := rounds M c U z
  have he : ∀ y, alpha B k x = alpha B k y := fun _ =>
    alpha_dep (rounds_adapted h c z) k fun j hj => (hfirst j hj).elim
  calc
    _ = avg (alpha B k) := (avg_const (X := M.States) _).symm.trans (avg_congr he)
    _ = avg (fun y => bit (B k y)) := avg_frac k (B k)
    _ = avg (fun t => bit (B k (M.crt t))) := (avg_equiv M.crt.toEquiv _).symm
    _ = avg (fun t => bit (blocked M U c z t)) := by
      apply avg_congr
      intro t
      apply congrArg bit
      apply propext
      constructor
      · rintro ⟨p,hp,hf,hx⟩
        refine ⟨p,(mem_round.mp hp).1,?_⟩
        change p.fibre c (z p) (hf.read (M.crt t)) at hx
        rw [hf.read_crt,proj_value] at hx
        exact hx
      · rintro ⟨p,hp,hz⟩
        have hf := ambient_minimal.mp h p hp
        refine ⟨p,mem_round.mpr ⟨hp,htop p hp⟩,hf,?_⟩
        change p.fibre c (z p) (hf.read (M.crt t))
        rw [hf.read_crt,proj_value]
        exact hz
    _ = _ := by rw [avg_bit,card_torus]; rfl

namespace Small

def old : Panel := {p7}
def fresh : Panel := {p19}

theorem panel_union : old ∪ fresh = both := by simp [old,fresh,both]

theorem one_prime : (ambient both).primes = {3} := by
  rw [ambient_both, ← sq19]
  exact primes19

theorem unique3 (k : (ambient both).Ix) : k.val = 3 := by
  obtain ⟨k,hk⟩ := k
  rw [one_prime] at hk
  exact mem_singleton.mp hk

noncomputable def k3 : (ambient both).Ix := ⟨3, by rw [one_prime]; simp⟩

theorem first3 (j : (ambient both).Ix) : ¬ j < k3 :=
  not_lt_of_ge (le_of_eq (Subtype.ext (unique3 j).symm))

theorem count_old : blockedCard square9 old (0,0) targets = 18 := by decide
theorem count_fresh : blockedCard square9 fresh (0,0) targets = 4 := by decide
theorem count_both : blockedCard square9 both (0,0) targets = 21 := by decide

noncomputable def demo (U : Panel) := rounds (ambient both) (0,0) U targets

theorem fractions (x : (ambient both).States) :
    alpha (demo old) k3 x = 2/9 ∧ alpha (demo fresh) k3 x = 4/81 ∧
      alpha (demo both) k3 x = 7/27 := by
  have e (U : Panel) (hu : U ⊆ both) : alpha (demo U) k3 x =
      (blockedCard square9 U (0,0) targets : ℝ) / square9.size := by
    refine (first_fraction (ambient_mono hu) (0,0) targets k3 first3
      (fun p hp => both_at p (hu hp)) x).trans ?_
    rw [ambient_both]
  rw [e old seven_sub, e fresh nineteen_sub, e both (Subset.refl _),
    count_old,count_fresh,count_both]
  norm_num [square9,size]

noncomputable def δ3 := onGrid (ambient both) schedC

theorem adaptive_values :
    mass (demo old) δ3 (through k3) (demo old k3) = 0 ∧
    mass (demo both) δ3 (through k3) (demo both k3) = 1/81 ∧
    secondBill (demo both) δ3 (alpha (demo fresh)) = 64/19683 ∧
    (64 : ℝ)/19683 < 1/81 := by
  have ho : Adapted (demo old) := rounds_adapted (ambient_mono seven_sub) _ _
  have hb : Adapted (demo both) := rounds_adapted (fits_self _) _ _
  have hd : Schedule δ3 := valid_on validC _
  have he : δ3 k3 = 1/4 := by norm_num [δ3,onGrid,k3,schedC]
  have hu : (univ : Finset (ambient both).Ix) = {k3} := by
    ext j
    exact ⟨fun _ => mem_singleton.mpr (Subtype.ext (unique3 j)),fun _ => mem_univ _⟩
  rw [mass_eq ho hd,mass_eq hb hd,secondBill,hu,sum_singleton]
  simp_rw [fun x => (fractions x).1,fun x => (fractions x).2.1,fun x => (fractions x).2.2,
    E_const ho hd,E_const hb hd,he]
  norm_num [charge]

end Small

end AC
