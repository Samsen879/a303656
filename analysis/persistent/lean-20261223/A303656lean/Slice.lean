module

public import A303656lean.Fibre

/-! The arithmetic progression enumerating a physical slice. -/

@[expose] public section

namespace AC

open Finset Function Grid

namespace Grid

variable {n m s : ℕ} [NeZero m]

def along (n m : ℕ) (u : ZMod m) {s : ℕ} (i : Fin s) : ZMod n :=
  ((u.val + m * i.val : ℕ) : ZMod n)

theorem along_val (e : s * m = n) (u : ZMod m) (i : Fin s) :
    (along n m u i).val = u.val + m * i.val := by
  apply ZMod.val_natCast_of_lt
  calc
    _ < m + m * i.val := Nat.add_lt_add_right u.val_lt _
    _ = i.val.succ * m := by rw [Nat.succ_mul, Nat.mul_comm i.val, Nat.add_comm]
    _ ≤ s * m := Nat.mul_le_mul_right _ i.isLt
    _ = n := e

theorem along_low (d : m ∣ n) (u : ZMod m) (i : Fin s) : red d (along n m u i) = u := by
  rw [along, red_nat, Nat.cast_add, Nat.cast_mul, ZMod.natCast_zmod_val, ZMod.natCast_self,
    zero_mul, add_zero]

theorem along_inj (e : s * m = n) (u : ZMod m) : Injective (along n m u (s := s)) := by
  intro i j hij
  have eq := congrArg ZMod.val hij
  rw [along_val e, along_val e] at eq
  exact Fin.ext (Nat.mul_left_cancel (NeZero.pos _) (Nat.add_left_cancel eq))

theorem along_surj [NeZero n] (d : m ∣ n) (e : s * m = n) {u : ZMod m} {y : ZMod n} (hy : red d y = u) :
    ∃ i : Fin s, along n m u i = y := by
  have hi : y.val / m < s := by
    rw [Nat.div_lt_iff_lt_mul (NeZero.pos _), e]
    exact y.val_lt
  refine ⟨⟨_,hi⟩,?_⟩
  apply ZMod.val_injective
  rw [along_val e, ← hy, red_val, ZMod.val_natCast]
  exact Nat.mod_add_div _ _

abbrev Rectangle (B : Grid) := Fin B.h × Fin B.g

def slicePoint (A d B : Grid) (u : d.Torus) (i : B.Rectangle) : A.Torus :=
  (along A.h d.h u.1 i.1, along A.g d.g u.2 i.2)

def sliceCard (A d B : Grid) (u : d.Torus) (F : A.Torus → Prop) [DecidablePred F] : ℕ :=
  (univ.filter (fun i => F (slicePoint A d B u i))).card

theorem sliceCard_eq {A d B : Grid} (hd : d.Fits A)
    (eh : B.h * d.h = A.h) (eg : B.g * d.g = A.g)
    (u : d.Torus) (F : A.Torus → Prop) [DecidablePred F] :
    sliceCard A d B u F = hits hd.proj F u := by
  change _ = (hitSet hd.proj F u).card
  apply card_bij (fun i _ => slicePoint A d B u i)
  · intro i hi
    exact mem_hitSet.mpr ⟨Prod.ext (along_low hd.1 u.1 i.1) (along_low hd.2 u.2 i.2),
      (mem_filter.mp hi).2⟩
  · intro i _ j _ e
    exact Prod.ext (along_inj eh u.1 (congrArg Prod.fst e))
      (along_inj eg u.2 (congrArg Prod.snd e))
  · intro y hy
    obtain ⟨he,hf⟩ := mem_hitSet.mp hy
    obtain ⟨i,hi⟩ := along_surj hd.1 eh (u := u.1) (y := y.1) (congrArg Prod.fst he)
    obtain ⟨j,hj⟩ := along_surj hd.2 eg (u := u.2) (y := y.2) (congrArg Prod.snd he)
    have ee : slicePoint A d B u (i,j) = y := Prod.ext hi hj
    exact ⟨(i,j),mem_filter.mpr ⟨mem_univ _, ee.symm ▸ hf⟩,ee⟩

theorem sliceCard_primary (A : Grid) (k : ℕ) (u : (A.low k).Torus)
    (F : A.Torus → Prop) [DecidablePred F] :
    sliceCard A (A.low k) (A.primary k) u F = hits (A.low_fits k).proj F u := by
  exact sliceCard_eq (A.low_fits k) (Nat.ordProj_mul_ordCompl_eq_self ..)
    (Nat.ordProj_mul_ordCompl_eq_self ..) u F

theorem sliceCard_bound (A : Grid) (k : ℕ) (u : (A.low k).Torus)
    {F : A.Torus → Prop} [DecidablePred F] (hf : Matching F) :
    sliceCard A (A.low k) (A.primary k) u F ≤ min (A.primary k).h (A.primary k).g := by
  rw [sliceCard_primary]
  have h := grid_hits_le (A.low_fits k) hf u
  simp only [low, primary, Nat.div_div_self (Nat.ordProj_dvd A.h k) A.hpos.ne',
    Nat.div_div_self (Nat.ordProj_dvd A.g k) A.gpos.ne'] at h ⊢
  exact h

end Grid

namespace IP

variable (p : IP) (c : Parity) (z : ZMod p.val)

noncomputable def N (k : ℕ) (u : (p.grid.low k).Torus) : ℕ :=
  sliceCard p.grid (p.grid.low k) (p.grid.primary k) u (p.fibre c z)

theorem count_bound (k : ℕ) (u : (p.grid.low k).Torus) :
    p.N c z k u ≤ min (p.grid.primary k).h (p.grid.primary k).g := by
  exact sliceCard_bound _ k u (p.fibre_matching c z)

theorem trace_one {M : Grid} (h : p.grid.Fits M) (k : M.Ix) :
    (∀ x, h.tau k (p.fibre c z) x =
        (p.N c z k.val ((p.grid.low_fits k.val).proj (h.read x)) : ℝ) /
          (p.grid.primary k.val).size) ∧
    avg (h.tau k (p.fibre c z)) = p.omega c z ∧
    (∀ x, h.tau k (p.fibre c z) x ≤ 1 / ((p.grid.primary k.val).H : ℝ)) := by
  refine ⟨fun x => ?_, h.trace_avg k _, h.trace_le k (p.fibre_matching c z)⟩
  rw [N, sliceCard_primary, h.trace_count]

end IP

end AC
