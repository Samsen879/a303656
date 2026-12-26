module

public import A303656lean.Trace

/-! D-CRIT (9) with labels in ℕ. The price of a subfamily is intrinsic: it
does not refer to the ambient periods or to the chosen targets. -/

@[expose] public noncomputable section

namespace AC

open Function Finset Grid
open scoped Classical

variable {I : Type*} [DecidableEq I]

def onGrid (M : Grid) (δ : ℕ → ℝ) (j : M.Ix) := δ j.val

def roundAt (A : I → Grid) (V : Finset I) (k : ℕ) : Finset I :=
  V.filter (fun p => (A p).top = k)

def Psi (A : I → Grid) (V : Finset I) (δ : ℕ → ℝ) (W : I → ℝ) (k : ℕ) : ℝ :=
  psi δ (roundAt A V k) (fun p => (A p).lower k) W
    (fun p => ((A p).primary k).H) (fun p q => (A p).C (A q) k (W p) (W q))

/-- A label outside the finite panel has no effect. For all labels inside it
the fit is proved before the reduction is used. -/
def pulled (M : Grid) (A : I → Grid) (F : ∀ p, (A p).Torus → Prop)
    (p : I) (x : M.States) : Prop :=
  ∃ h : (A p).Fits M, h.event (F p) x

def badSets (M : Grid) (A : I → Grid) (V : Finset I) (F : ∀ p, (A p).Torus → Prop)
    (k : M.Ix) : M.States → Prop :=
  hitUnion (roundAt A V k.val) (pulled M A F)

variable {A : I → Grid} {V : Finset I} {M : Grid} {δ : ℕ → ℝ}
  {F : ∀ p, (A p).Torus → Prop} {W : I → ℝ}

omit [DecidableEq I] in
theorem mem_round {p : I} {k : ℕ} :
    p ∈ roundAt A V k ↔ p ∈ V ∧ (A p).top = k := mem_filter

omit [DecidableEq I] in
theorem pulled_eq {p : I} (h : (A p).Fits M) :
    pulled M A F p = h.event (F p) := by
  funext x
  exact propext ⟨fun ⟨_, he⟩ => he, fun he => ⟨h, he⟩⟩

omit [DecidableEq I] in
theorem bad_adapted (hfit : ∀ p ∈ V, (A p).Fits M) (F : ∀ p, (A p).Torus → Prop) :
    Adapted (badSets M A V F) := by
  intro k x y he
  apply propext
  have eq (p) (hp : p ∈ roundAt A V k.val) : pulled M A F p x = pulled M A F p y := by
    obtain ⟨hv, ht⟩ := mem_round.mp hp
    rw [pulled_eq (hfit p hv)]
    exact (hfit p hv).event_dep k ht (F p) he
  constructor
  · rintro ⟨p, hp, hx⟩
    exact ⟨p, hp, (eq p hp).mp hx⟩
  · rintro ⟨p, hp, hy⟩
    exact ⟨p, hp, (eq p hp).mpr hy⟩

theorem coords_image {a : Grid} (ha : a.Fits M) (k : M.Ix) :
    (M.coords a k).image Subtype.val = a.lower k.val := by
  ext j
  rw [mem_image]
  constructor
  · rintro ⟨i, hi, rfl⟩
    exact mem_filter.mpr (mem_coords.mp hi)
  · intro hj
    have h := mem_filter.mp hj
    exact ⟨⟨j, ha.primes_subset h.1⟩, mem_coords.mpr h, rfl⟩

theorem infl_image (M : Grid) (δ : ℕ → ℝ) (J : Finset M.Ix) :
    infl (onGrid M δ) J = infl δ (J.image Subtype.val) := by
  rw [infl, infl, prod_image Subtype.val_injective.injOn]
  rfl

theorem psi_onGrid (hfit : ∀ p ∈ V, (A p).Fits M) (δ : ℕ → ℝ) (W : I → ℝ)
    (k : M.Ix) :
    psi (onGrid M δ) (roundAt A V k.val) (fun p => M.coords (A p) k) W
      (fun p => ((A p).primary k.val).H)
      (fun p q => (A p).C (A q) k.val (W p) (W q)) = Psi A V δ W k.val := by
  unfold Psi psi
  congr 1
  · apply sum_congr rfl
    intro p hp
    rw [infl_image, coords_image (hfit p (mem_round.mp hp).1)]
  · apply sum_congr rfl
    intro p hp
    apply sum_congr rfl
    intro q hq
    rw [infl_image, image_union, coords_image (hfit p (mem_round.mp hp).1),
      coords_image (hfit q (mem_round.mp (mem_erase.mp hq).2).1)]

/-- D-CRIT (9) for a subfamily under the full adaptive law. -/
theorem subfamily_second {B : M.Ix → M.States → Prop} (hb : Adapted B)
    (hd : Schedule (onGrid M δ)) (hfit : ∀ p ∈ V, (A p).Fits M)
    (hf : ∀ p ∈ V, Matching (F p))
    (hw : ∀ p ∈ V, avg (fun x => bit (F p x)) ≤ W p) (k : M.Ix) :
    E B (onGrid M δ) (past k) (fun x => fracAt k (badSets M A V F k) x ^ 2) ≤
      Psi A V δ W k.val := by
  rw [← psi_onGrid hfit]
  refine union_second hb hd k (roundAt A V k.val) (fun p => M.coords (A p) k)
    (pulled M A F) W _ _ (fun _ _ => coords_subset ..) ?_ ?_ ?_ ?_
  · intro p hp
    obtain ⟨hv, ht⟩ := mem_round.mp hp
    rw [pulled_eq (hfit p hv)]
    exact (hfit p hv).trace_dep k ht (F p)
  · intro p hp
    have hv := (mem_round.mp hp).1
    rw [pulled_eq (hfit p hv), Fits.event_avg]
    exact hw p hv
  · intro p hp x
    have hv := (mem_round.mp hp).1
    rw [pulled_eq (hfit p hv)]
    exact (hfit p hv).trace_le k (hf p hv) x
  · intro p hp q hq _
    have hv := (mem_round.mp hp).1
    have hv' := (mem_round.mp hq).1
    rw [pulled_eq (hfit p hv), pulled_eq (hfit q hv')]
    exact pair_le (hfit p hv) (hfit q hv') k (hf p hv) (hf q hv') (hw p hv) (hw q hv')

/-- Round second moment for arbitrary finite families of partial matchings. -/
theorem second_le_psi (hd : Schedule (onGrid M δ)) (hfit : ∀ p ∈ V, (A p).Fits M)
    (hf : ∀ p ∈ V, Matching (F p))
    (hw : ∀ p ∈ V, avg (fun x => bit (F p x)) ≤ W p) (k : M.Ix) :
    E (badSets M A V F) (onGrid M δ) (past k)
      (fun x => alpha (badSets M A V F) k x ^ 2) ≤ Psi A V δ W k.val := by
  exact subfamily_second (bad_adapted hfit F) hd hfit hf hw k

end AC
